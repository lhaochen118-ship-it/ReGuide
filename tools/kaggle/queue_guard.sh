#!/bin/bash
# usage: queue_guard.sh KIND KERNEL_DIR ACC1 [ACC2 ...]      KIND = t4 | rtx | cpu
# Pushes the kernel in KERNEL_DIR and enforces the user's queue rule (21/12/2026):
#   rtx (RTX PRO 6000 96 GB): still QUEUED after 30 min -> delete + push again; after 3 tries -> next account
#   t4  (T4 x2):              still QUEUED after 15 min -> same, 3 tries per account
#   cpu:                      10 min (older rule #9), 3 tries per account
# The kernel id in kernel-metadata.json is rewritten to <ACC>/<slug> for each account.
# RTX takes machine_shape from kernel-metadata.json (make_kernels.py writes it) or RTX_MACHINE_SHAPE (read it once from a kernel that ran on RTX: kaggle kernels pull ... -m; see
# docs/resource-allocation.md §4). Records each push in the ledger (tools/kaggle/ledger.py, outside the repo).
# Exit 0 + "RUNNING <acc>/<slug>" when it leaves the queue; exit 3 when every account timed out (ask the user).
. "$(dirname "$0")/_token.sh"
kind=$1; dir=$2; shift 2
case $kind in
  rtx) lim=${QG_RTX_MIN:-30}
       shape=${RTX_MACHINE_SHAPE:-$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('machine_shape',''))" "$dir/kernel-metadata.json")}
       [ -n "$shape" ] || { echo "rtx: no machine_shape in metadata and RTX_MACHINE_SHAPE unset"; exit 1; }
       acc_flag=(--accelerator "$shape");;
  t4)  lim=${QG_T4_MIN:-15};  acc_flag=(--accelerator NvidiaTeslaT4);;
  cpu) lim=${QG_CPU_MIN:-10}; acc_flag=();;
  *) echo "KIND must be t4|rtx|cpu"; exit 1;;
esac
tries=${QG_TRIES:-3}; poll=${QG_POLL_S:-60}; est_h=${QG_EST_H:-1}
slug=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['id'].split('/')[-1])" "$dir/kernel-metadata.json")
led="$(dirname "$0")/ledger.py"
for acc in "$@"; do
  export KAGGLE_API_TOKEN=$(cat "$(kaggle_token_file "$acc")")
  python3 - "$dir/kernel-metadata.json" "$acc" "$slug" <<'PY'
import json,sys
p,acc,slug=sys.argv[1:]; m=json.load(open(p)); m["id"]=f"{acc}/{slug}"; json.dump(m,open(p,"w"),indent=1)
PY
  for t in $(seq 1 "$tries"); do
    kaggle kernels push -p "$dir" "${acc_flag[@]}" >/dev/null 2>&1 || { echo "push failed $acc/$slug (try $t)"; sleep 30; continue; }
    start=$(date +%s); st=QUEUED
    while :; do   # check at least once, then until the limit
      sleep "$poll"
      st=$(kaggle kernels status "$acc/$slug" 2>&1 | grep -o 'KernelWorkerStatus\.[A-Z_]*' | sed 's/.*\.//')
      [ "$st" != QUEUED ] && [ -n "$st" ] && break
      [ $(( ($(date +%s)-start)/60 )) -ge "$lim" ] && break
    done
    if [ "$st" != QUEUED ] && [ -n "$st" ]; then
      python3 "$led" add "$acc" "$slug" "$kind" "$est_h" >/dev/null 2>&1
      echo "RUNNING $acc/$slug ($st, try $t)"; exit 0
    fi
    kaggle kernels delete "$acc/$slug" -y >/dev/null 2>&1
    echo "QUEUED > ${lim} min: deleted $acc/$slug (try $t/$tries)"
  done
done
echo "ALL_ACCOUNTS_QUEUED $slug"; exit 3
