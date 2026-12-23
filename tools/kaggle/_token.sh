#!/bin/bash
# Sourced by the other scripts. Resolves the token file of a Kaggle account without storing anything in the repo.
# Layout (inside the container only, chmod 600):  $KAGGLE_TOKEN_DIR/.kaggle_<account>/access_token
# Override the base dir with KAGGLE_TOKEN_DIR (default /root). There is no fallback to ~/.kaggle/access_token: a mistyped
# account name would then contact the provider as another identity.
kaggle_token_file() {
  echo "${KAGGLE_TOKEN_DIR:-/root}/.kaggle_$1/access_token"
}
# kaggle_state ACC/KERNEL -> QUEUED, RUNNING, COMPLETE, ... or UNKNOWN after 3 failed reads.
# UNKNOWN (network, permission, missing token) never means that the kernel stopped.
kaggle_state() {
  local f s i; f=$(kaggle_token_file "${1%%/*}")
  for i in 1 2 3; do
    [ -s "$f" ] && s=$(KAGGLE_API_TOKEN=$(cat "$f") kaggle kernels status "$1" 2>&1 | sed -n 's/.*KernelWorkerStatus\.\([A-Z_]*\).*/\1/p' | head -1)
    [ -n "$s" ] && { echo "$s"; return 0; }
    [ -s "$f" ] && [ $i -lt 3 ] && sleep 5
  done
  echo UNKNOWN
}
kaggle_terminal() { case "$1" in COMPLETE|ERROR|CANCEL_ACKNOWLEDGED) return 0;; *) return 1;; esac; }
