#!/bin/bash
# usage: wait_done.sh MAX_MIN ACC1/KERNEL1 [ACC2/KERNEL2 ...]
# Historical helper, not for ReImple pool accounts: read status/PROCESS_ID.json from the coordinator instead.
# Exits as soon as any kernel is known to have stopped, or after MAX_MIN. An unreadable state (UNKNOWN) keeps waiting.
# Background watchers in the Claude container are capped (about 2 h per call), so re-launch this repeatedly for
# 10-11 h kernels.
# Source: QuantizeMath research/minimax-rotation-feedback experiments/kaggle/tools/wait_done.sh
. "$(dirname "$0")/_token.sh"
[ $# -ge 2 ] || { sed -n 2p "$0" >&2; exit 2; }
max=$1; shift; t0=$(date +%s)
while :; do
  line=""
  for ak in "$@"; do
    s=$(kaggle_state "$ak"); kaggle_terminal "$s" && { echo "$ak $s"; exit 0; }
    line="$line ${ak#*/}:$s"
  done
  [ $(( $(date +%s)-t0 )) -ge $(( max*60 )) ] && break
  sleep 60
done
echo "still waiting after $max min |$line"
