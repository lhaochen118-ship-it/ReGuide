#!/bin/bash
# usage: progress.sh START_EPOCH TOTAL_EST_MIN ACC1/KERNEL1 [ACC2/KERNEL2 ...]
# Prints ONE compact line: a time-based % bar (elapsed / estimated total, capped at 99% while anything runs) and the
# state of each kernel. Kaggle exposes no logs while a kernel runs, so % is an estimate. This line is the only thing
# shown to the user while jobs run (working rule #2).
# Source: QuantizeMath research/minimax-rotation-feedback experiments/kaggle/tools/progress.sh
. "$(dirname "$0")/_token.sh"
t0=$1; tot=$2; shift 2
el=$(( ($(date +%s)-t0)/60 )); pct=$(( el*100/tot )); [ $pct -gt 99 ] && pct=99
line=""; done_all=1
for ak in "$@"; do
  acc=${ak%%/*}
  s=$(KAGGLE_API_TOKEN=$(cat "$(kaggle_token_file "$acc")") kaggle kernels status "$ak" 2>&1 | grep -o 'KernelWorkerStatus\.[A-Z_]*' | sed 's/KernelWorkerStatus\.//')
  case "$s" in RUNNING|QUEUED) done_all=0;; esac
  line="$line ${ak#*/}:$s"
done
[ $done_all = 1 ] && pct=100
bar=$(printf '%*s' $((pct/5)) '' | tr ' ' '#'); printf '[%-20s] %3d%% |%s\n' "$bar" "$pct" "$line"
