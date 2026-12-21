#!/bin/bash
# Run before every commit (working rule #10). Fails if a Kaggle/HF token pattern or a listed account name appears in
# tracked or staged files. Account names are passed via the environment, never written to the repo:
#   QQ_ACCOUNT_NAMES="name1 name2" bash tools/audit/secret_scan.sh
# Files allowed to match the token regex because they contain the regex itself are listed in ALLOW.
cd "$(git rev-parse --show-toplevel)" || exit 2
ALLOW='^(tools/audit/secret_scan.sh|docs/working-rules.md|docs/kaggle-compute-guide.md)$'
bad=0
hits=$(git ls-files -co --exclude-standard | xargs -r grep -IlE 'KGAT_|hf_[A-Za-z0-9]{20,}|"key"[[:space:]]*:[[:space:]]*"[0-9a-f]{32}"' 2>/dev/null | grep -vE "$ALLOW")
[ -n "$hits" ] && { echo "TOKEN PATTERN in:"; echo "$hits"; bad=1; }
for n in $QQ_ACCOUNT_NAMES; do
  h=$(git ls-files -co --exclude-standard | xargs -r grep -IlF "$n" 2>/dev/null)
  [ -n "$h" ] && { echo "ACCOUNT NAME found in:"; echo "$h"; bad=1; }
done
[ $bad = 0 ] && echo "secret scan: clean"
exit $bad
