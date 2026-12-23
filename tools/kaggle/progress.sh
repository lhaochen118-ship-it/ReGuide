#!/bin/bash
# usage: progress.sh START_EPOCH TOTAL_EST_MIN ACC1/KERNEL1 [ACC2/KERNEL2 ...]
# Historical helper, not for ReImple pool accounts: read status/PROCESS_ID.json from the coordinator instead.
# Prints ONE compact line: a time-based % bar (elapsed / estimated total, capped at 99% until every kernel is known to
# have stopped) and the state of each kernel. Kaggle exposes no logs while a kernel runs, so % is an estimate. This
# line is the only thing shown to the user while jobs run (working rule #2).
# Source: QuantizeMath research/minimax-rotation-feedback experiments/kaggle/tools/progress.sh
. "$(dirname "$0")/_token.sh"
[ $# -ge 3 ] && [ "$2" -gt 0 ] 2>/dev/null || { sed -n 2p "$0" >&2; exit 2; }
t0=$1; tot=$2; shift 2
el=$(( ($(date +%s)-t0)/60 )); pct=$(( el*100/tot )); [ $pct -gt 99 ] && pct=99; [ $pct -lt 0 ] && pct=0
line=""; done_all=1
for ak in "$@"; do
  s=$(kaggle_state "$ak"); kaggle_terminal "$s" || done_all=0
  line="$line ${ak#*/}:$s"
done
[ $done_all = 1 ] && pct=100
bar=$(printf '%*s' $((pct/5)) '' | tr ' ' '#'); printf '[%-20s] %3d%% |%s\n' "$bar" "$pct" "$line"
