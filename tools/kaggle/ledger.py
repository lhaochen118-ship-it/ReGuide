#!/usr/bin/env python3
"""Kaggle account ledger, kept OUTSIDE the repo (it holds account names).

File: $KAGGLE_LEDGER (default /root/.kaggle_ledger.tsv), chmod 600.
Columns: push_utc  account  kernel  kind(cpu|t4|rtx)  est_h  state(running|done)  real_h

  ledger.py add  ACC KERNEL KIND EST_H     # at push time
  ledger.py done KERNEL REAL_H             # when the kernel stops (REAL_H from progress.log / Kaggle)
  ledger.py status                         # per account: running CPU/GPU sessions, GPU hours this week
  ledger.py pick KIND EST_H [ACC ...]      # account with a free slot and the most GPU hours left

Limits (user rule, 21/12/2026): per account at most 3 CPU + 1 GPU session at once.
GPU quota ~30 h/week/account (T4, observed); the week starts Monday 00:00 UTC. RTX grant quota: not measured.
"""
import os, sys, datetime as dt

PATH = os.environ.get("KAGGLE_LEDGER", "/root/.kaggle_ledger.tsv")
MAX = {"cpu": 3, "gpu": 1}
QUOTA_H = float(os.environ.get("KAGGLE_GPU_QUOTA_H", "30"))


def rows():
    if not os.path.exists(PATH):
        return []
    with open(PATH) as f:
        return [l.rstrip("\n").split("\t") for l in f if l.strip()]


def save(rs):
    old = os.umask(0o077)
    with open(PATH, "w") as f:
        f.writelines("\t".join(r) + "\n" for r in rs)
    os.umask(old)
    os.chmod(PATH, 0o600)


def week_start():
    now = dt.datetime.now(dt.timezone.utc)
    return (now - dt.timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)


def summary(accs=None):
    ws, out = week_start(), {}
    for t, acc, k, kind, est, st, real in rows():
        s = out.setdefault(acc, {"cpu": 0, "gpu": 0, "gpu_h": 0.0})
        g = "cpu" if kind == "cpu" else "gpu"
        if st == "running":
            s[g] += 1
        if g == "gpu" and dt.datetime.fromisoformat(t) >= ws:
            s["gpu_h"] += float(real) if real else float(est)  # running kernels count at their estimate
    for a in accs or []:
        out.setdefault(a, {"cpu": 0, "gpu": 0, "gpu_h": 0.0})
    return out


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd = a[0]
    if cmd == "add":
        acc, k, kind, est = a[1:5]
        assert kind in ("cpu", "t4", "rtx"), kind
        rs = rows()
        rs.append([dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), acc, k, kind, est, "running", ""])
        save(rs)
    elif cmd == "done":
        k, real = a[1:3]
        rs = rows(); hit = 0
        for r in rs:
            if r[2] == k and r[5] == "running":
                r[5], r[6], hit = "done", real, 1
        save(rs)
        if not hit:
            print("no running kernel named", k); return 1
    elif cmd == "status":
        for acc, s in sorted(summary().items()):
            print(f"{acc}\tcpu {s['cpu']}/{MAX['cpu']}\tgpu {s['gpu']}/{MAX['gpu']}\tgpu_h_week {s['gpu_h']:.1f}/{QUOTA_H:g}")
    elif cmd == "pick":
        kind, est = a[1], float(a[2])
        g = "cpu" if kind == "cpu" else "gpu"
        cand = [(acc, s) for acc, s in summary(a[3:]).items() if s[g] < MAX[g]
                and (g == "cpu" or s["gpu_h"] + est <= QUOTA_H or kind == "rtx")]
        if not cand:
            print("NONE (all accounts full: wait, or ask the user for another account)"); return 2
        key = (lambda x: (x[1]["cpu"], x[1]["gpu_h"])) if g == "cpu" else (lambda x: x[1]["gpu_h"])
        print(min(cand, key=key)[0])
    else:
        print(__doc__); return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
