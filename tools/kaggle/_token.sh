#!/bin/bash
# Sourced by the other scripts. Resolves the token file of a Kaggle account without storing anything in the repo.
# Layout (inside the container only, chmod 600):  $KAGGLE_TOKEN_DIR/.kaggle_<account>/access_token
# fallback: ~/.kaggle/access_token (default account). Override the base dir with KAGGLE_TOKEN_DIR (default /root).
kaggle_token_file() {
  local acc=$1 base=${KAGGLE_TOKEN_DIR:-/root}
  local f="$base/.kaggle_$acc/access_token"
  [ -f "$f" ] || f="$HOME/.kaggle/access_token"
  echo "$f"
}
