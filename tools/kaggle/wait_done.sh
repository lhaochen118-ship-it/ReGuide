#!/bin/bash
# usage: wait_done.sh MAX_MIN ACC1/KERNEL1 [ACC2/KERNEL2 ...]
# Exits as soon as any kernel stops running, or after MAX_MIN. Background watchers in the Claude container are
# capped (about 2 h per call), so re-launch this repeatedly for 10-11 h kernels.
# Source: QuantizeMath research/minimax-rotation-feedback experiments/kaggle/tools/wait_done.sh
. "$(dirname "$0")/_token.sh"
max=$1; shift; t0=$(date +%s)
while [ $(( $(date +%s)-t0 )) -lt $(( max*60 )) ]; do
  for ak in "$@"; do
    acc=${ak%%/*}
    s=$(KAGGLE_API_TOKEN=$(cat "$(kaggle_token_file "$acc")") kaggle kernels status "$ak" 2>&1 | grep -o 'KernelWorkerStatus\.[A-Z_]*')
    case "$s" in *RUNNING|*QUEUED) ;; *) echo "$ak $s"; exit 0;; esac
  done
  sleep 60
done
echo "still running after $max min"
