#!/usr/bin/env python3
"""Kaggle account ledger, kept OUTSIDE the repo (it holds account names).

Historical helper: ReImple pool accounts are admitted only by the coordinator, never by this file.

File: $KAGGLE_LEDGER (default /root/.kaggle_ledger.tsv), chmod 600.
Columns: push_utc  account  kernel  kind(cpu|t4|rtx)  est_h  state(running|done)  real_h

  ledger.py add  ACC KERNEL KIND EST_H     # BEFORE the push: reserves the slot, exit 2 if the account is full
  ledger.py done [ACC/]KERNEL REAL_H       # when the kernel stops (REAL_H from progress.log / Kaggle)
  ledger.py status                         # per account: running CPU/GPU sessions, GPU hours this week
  ledger.py pick KIND EST_H [ACC ...]      # account with a free slot and the most GPU hours left

Limits (user rule, 21/12/2026): per account at most 3 CPU + 1 GPU session at once.
GPU quota ~30 h/week/account (T4, observed); the week starts Saturday 00:00 UTC (refreshAt returned by `kaggle quota` on
22/12/2026). RTX grant quota: not measured. The lock covers one container only; it does not see the provider's real state.
"""
import contextlib, fcntl, math, os, sys, datetime as dt

PATH = os.environ.get("KAGGLE_LEDGER", "/root/.kaggle_ledger.tsv")
MAX = {"cpu": 3, "gpu": 1}
QUOTA_H = float(os.environ.get("KAGGLE_GPU_QUOTA_H", "30"))


def rows():
    if not os.path.exists(PATH):
        return []
    with open(PATH) as f:
        return [l.rstrip("\n").split("\t") for l in f if l.strip()]


@contextlib.contextmanager
def lock():
    """Serialize read-check-write between processes."""
    fd = os.open(PATH + ".lock", os.O_CREAT | os.O_RDWR, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def save(rs):
    tmp = PATH + ".tmp"
    with open(os.open(tmp, os.O_CREAT | os.O_WRONLY | os.O_TRUNC, 0o600), "w") as f:
        f.writelines("\t".join(r) + "\n" for r in rs)
    os.replace(tmp, PATH)   # a crash never leaves a half-written ledger


def hours(x):
    h = float(x)
    if not (math.isfinite(h) and h >= 0):
        raise ValueError(f"invalid hours: {x}")
    return x


def week_start(now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    return (now - dt.timedelta(days=(now.weekday() - 5) % 7)).replace(hour=0, minute=0, second=0, microsecond=0)


def summary(accs=None):
    ws, out = week_start(), {}
    for t, acc, k, kind, est, st, real in rows():
        s = out.setdefault(acc, {"cpu": 0, "gpu": 0, "gpu_h": 0.0})
        g = "cpu" if kind == "cpu" else "gpu"
        if st == "running":
            s[g] += 1
        if g == "gpu":
            h = float(real) if real else float(est)  # running kernels count in full, at their estimate
            if st != "running":  # a finished kernel pushed last week keeps the hours that fall inside this week
                h = max(0.0, h - max(0.0, (ws - dt.datetime.fromisoformat(t)).total_seconds() / 3600))
            s["gpu_h"] += h
    for a in accs or []:
        out.setdefault(a, {"cpu": 0, "gpu": 0, "gpu_h": 0.0})
    return out


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd = a[0]
    if cmd == "add":
        acc, k, kind, est = a[1:5]
        if any(c in acc + k for c in "\t\n/"):
            raise SystemExit("account and kernel are plain names")
        if kind not in ("cpu", "t4", "rtx"):
            raise SystemExit(f"invalid kind: {kind}")
        hours(est)
        g = "cpu" if kind == "cpu" else "gpu"
        with lock():
            rs = rows()
            if any(r[1:3] == [acc, k] and r[5] == "running" for r in rs):
                print(f"DUPLICATE: {acc}/{k} is already reserved; reconcile before another push"); return 2
            if summary([acc])[acc][g] >= MAX[g]:
                print(f"FULL: {acc} already has {MAX[g]} running {g} kernel(s); do not push"); return 2
            save(rs + [[dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), acc, k, kind, est, "running", ""]])
    elif cmd == "done":
        k, real = a[1:3]
        acc, _, name = k.rpartition("/")
        with lock():
            rs = rows()
            hit = [r for r in rs if r[2] == name and r[5] == "running" and acc in ("", r[1])]
            if len(hit) != 1:
                print(f"{len(hit)} running kernels match {k}" + ("; use ACC/KERNEL" if len(hit) > 1 else "")); return 1
            hit[0][5:7] = ["done", hours(real)]
            save(rs)
    elif cmd == "status":
        for acc, s in sorted(summary().items()):
            print(f"{acc}\tcpu {s['cpu']}/{MAX['cpu']}\tgpu {s['gpu']}/{MAX['gpu']}\tgpu_h_week {s['gpu_h']:.1f}/{QUOTA_H:g}")
    elif cmd == "pick":
        kind, est = a[1], float(hours(a[2]))
        if kind not in ("cpu", "t4", "rtx"):
            raise SystemExit(f"invalid kind: {kind}")
        g = "cpu" if kind == "cpu" else "gpu"
        allowed = set(a[3:])
        cand = [(acc, s) for acc, s in summary(a[3:]).items() if (not allowed or acc in allowed) and s[g] < MAX[g]
                and (g == "cpu" or s["gpu_h"] + est <= QUOTA_H or kind == "rtx")]
        if not cand:
            print("NONE (no listed account has a free slot; this ledger does not admit pool jobs)"); return 2
        key = (lambda x: (x[1]["cpu"], x[1]["gpu_h"])) if g == "cpu" else (lambda x: x[1]["gpu_h"])
        print(min(cand, key=key)[0])
    else:
        print(__doc__); return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
