#!/bin/bash
# usage: watch.sh ACCOUNT KERNEL RUN_MINUTES
# Historical helper, not for ReImple pool accounts: read status/PROCESS_ID.json from the coordinator instead.
# Waits up to 10 min in QUEUED (then prints STILL_QUEUED_10MIN and exits: diagnostic only: never delete,
# push again or switch account because of it); once RUNNING, waits RUN_MINUTES (or until it stops) and prints the last progress lines.
# Prints UNKNOWN and exits 1 if the state cannot be read: that is not evidence that the kernel stopped.
# Source: QuantizeMath research/minimax-rotation-feedback experiments/kaggle/tools/watch.sh
. "$(dirname "$0")/_token.sh"
[ $# -eq 3 ] || { sed -n 2p "$0" >&2; exit 2; }
acc=$1; k=$2; rm=$3
t0=$(date +%s)
while s=$(kaggle_state "$acc/$k"); [ "$s" = QUEUED ]; do
  [ $(( $(date +%s)-t0 )) -ge 600 ] && { echo "$acc/$k STILL_QUEUED_10MIN"; exit 0; }
  sleep 20
done
t1=$(date +%s)
while { [ "$s" = RUNNING ] || [ "$s" = CANCEL_REQUESTED ]; } && [ $(( $(date +%s)-t1 )) -lt $(( rm*60 )) ]; do sleep 30; s=$(kaggle_state "$acc/$k"); done
echo "$acc/$k $s"
[ "$s" = UNKNOWN ] && exit 1
KAGGLE_API_TOKEN=$(cat "$(kaggle_token_file "$acc")") kaggle kernels logs "$acc/$k" 2>&1 | python3 -c "
import sys,json
raw=sys.stdin.read()
try: txt=''.join(x['data'] for x in json.loads(raw))
except Exception: txt=raw
print('\n'.join([l for l in txt.splitlines() if l.startswith('[') or 'Error' in l][-12:]))"
