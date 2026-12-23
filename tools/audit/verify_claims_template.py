"""Mechanical audit: recompute every number quoted in the docs from the raw result files and compare.

Adapted from QuantizeMath research/cassq-v1 scripts/verify_claims.py (167 claims there; it was introduced after two
self-audits found 26 errors in hand-written numbers). Rule: whenever you write a number into a document, add a claim
line here and run this script before committing. Exit code 1 on any mismatch or missing file.

    python tools/audit/verify_claims_template.py        # copy to experiments/verify_claims.py and edit CLAIMS

A claim = (where it is quoted, description, quoted value, relative tolerance for rounding, recomputation function).
"""
import glob
import json
import math
import os
import statistics as st
import sys
from pathlib import Path

# The repository root, wherever this file was copied to (tools/audit/ here, experiments/ in a project repo).
ROOT = next((str(d) for d in Path(__file__).resolve().parents if (d / ".git").exists()), None)
if ROOT is None:
    raise SystemExit("verify_claims: run this inside a git repository")
RES = os.path.join(ROOT, "results")          # raw *.jsonl files live here (recursive)


def rows(rel):
    p = os.path.join(RES, rel)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as handle:
        return [json.loads(l) for l in handle if l.strip()]


def finite_number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{label} must be a finite number")
    return value


def pick(rel, key, **match):
    """Value of `key` in the single row matching all `match` fields (median if several rows match)."""
    rs = rows(rel)
    if rs is None:
        return None
    v = [r[key] for r in rs if all(r.get(k) == x for k, x in match.items()) and r.get(key) is not None]
    for value in v:
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"non-finite {key} in {rel}")
    return v[0] if len(v) == 1 else (st.median(v) if v else None)


def count_wins(rel, key, new, base, lower_is_better=True, by=("model", "bits", "group", "ncal", "seed")):
    """'x/y' paired wins of method `new` over `base` (strict inequality; ties are not wins).

    Two rows with the same `by` fields and method but different values are an error: `by` misses a field, or a rerun
    was appended. Keeping either one silently would change x/y."""
    rs = rows(rel)
    if rs is None:
        return None
    idx = {}
    for r in rs:
        d, m = idx.setdefault(tuple(r.get(k) for k in by), {}), r.get("method")
        if m in (new, base):
            value = r.get(key)
            if value is not None:
                finite_number(value, f"{key} for {m}")
            if d.setdefault(m, value) != value:
                raise ValueError(f"conflicting rows for {m} {dict(zip(by, (r.get(k) for k in by)))}")
    pairs = [(d[new], d[base]) for d in idx.values() if d.get(new) is not None and d.get(base) is not None]
    if not pairs:
        return None
    wins = sum((a < b) if lower_is_better else (a > b) for a, b in pairs)
    return f"{wins}/{len(pairs)}"


def total_jsonl_files():
    return len(glob.glob(os.path.join(RES, "**", "*.jsonl"), recursive=True))   # recursive: never miss a subdir


CLAIMS = [
    # ("docs/RESULTS.md table 1", "OLMoE 3-bit g128 @16 GPTQ-1% WT2 ppl", 10.303, 5e-4,
    #  lambda: pick("kaggle/olmoe_results.jsonl", "ppl_wt2", method="default", bits=3, group=128, ncal=16, seed=0)),
    # ("README", "fixed rel=1.0 beats CV", "8/11", 0, lambda: count_wins("kaggle/fixed.jsonl", "ppl_wt2", "fixed1", "cv")),
]


def main():
    bad = 0
    for where, desc, quoted, rtol, fn in CLAIMS:
        try:
            got = fn()
            if got is None:
                status = "MISSING"
            elif isinstance(quoted, str):
                if isinstance(got, float) and not math.isfinite(got):
                    raise ValueError("recomputed value must be finite")
                status = "OK" if str(got) == quoted else "MISMATCH"
            elif isinstance(quoted, bool):
                status = "OK" if type(got) is bool and got == quoted else "MISMATCH"
            else:
                finite_number(quoted, "quoted value")
                finite_number(got, "recomputed value")
                finite_number(rtol, "relative tolerance")
                if rtol < 0:
                    raise ValueError("relative tolerance must be nonnegative")
                # Finite inputs can still overflow both sides of the unscaled comparison.
                scale = max(abs(got), abs(quoted), 1e-300)
                difference = abs(got / scale - quoted / scale)
                tolerance = rtol * (max(abs(quoted), 1e-300) / scale)
                status = "OK" if difference <= tolerance else "MISMATCH"
        except Exception as e:   # one broken claim must not hide the others
            got, status = f"{type(e).__name__}: {e}", "ERROR"
        bad += status != "OK"
        print(f"{status:8s} {where} | {desc} | quoted {quoted} | recomputed {got}")
    print(f"{len(CLAIMS) - bad}/{len(CLAIMS)} claims OK; {total_jsonl_files()} raw jsonl files under results/")
    if not CLAIMS:
        print("NOT RUN: CLAIMS is empty, so nothing was audited")
    sys.exit(1 if bad or not CLAIMS else 0)


if __name__ == "__main__":
    main()
