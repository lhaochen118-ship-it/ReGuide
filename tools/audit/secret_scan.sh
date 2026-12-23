#!/bin/bash
# Run before every commit (working rule #10). Fails if a token or a listed account name appears in the working tree
# (tracked or untracked, .gitignore respected) or in the staged content. Account names are passed via the environment,
# never written to the repo:
#   QQ_ACCOUNT_NAMES="name1 name2" bash tools/audit/secret_scan.sh
# File names are checked too, and binary files are read as bytes. Text in UTF-16 or inside archives is NOT detected.
# Exit codes: 0 clean, 1 finding, 2 the scan could not run. Text that only quotes these patterns does not match them.
root=$(git rev-parse --show-toplevel 2>/dev/null)
[ -n "$root" ] && cd "$root" || { echo "secret scan: NOT RUN (not a git repository)" >&2; exit 2; }
# "sk-" also occurs inside ordinary names ("task-...", "mask-..."), so it must start a word (after punctuation or a
# JSON/URL escape) or be followed by one long unbroken run.
SK='(^|[^A-Za-z0-9]|\\[nrtbf]|\\u[0-9A-Fa-f]{4}|%[0-9A-Fa-f]{2}|\[[0-9;]*m)sk-[A-Za-z0-9_-]{20,}|sk-([A-Za-z0-9]+-){0,3}[A-Za-z0-9]{24,}'
TOKENS="KGAT_[A-Za-z0-9_-]{16,}|KGRT_[A-Za-z0-9_-]{16,}|hf_[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|${SK}|\"key\"[[:space:]]*:[[:space:]]*\"[0-9a-f]{32}\""
bad=0
scan() {  # scan LABEL GREP_ARGS...   git grep handles any file name and reads the index with --cached
  local label=$1 where hits rc; shift
  for where in --untracked --cached; do
    hits=$(git grep -a -l $where "$@"); rc=$?
    [ $rc -gt 1 ] && { echo "secret scan: NOT RUN (git grep failed)" >&2; exit 2; }
    [ $rc = 0 ] && { echo "$label (${where#--}):"; echo "$hits"; bad=1; }
  done
}
scan "TOKEN PATTERN in" -E -e "$TOKENS"
files=$(git -c core.quotePath=false ls-files --cached --others --exclude-standard) || { echo "secret scan: NOT RUN (git ls-files failed)" >&2; exit 2; }
names() {  # names LABEL GREP_ARGS...   a here-string, so an early match cannot break a pipe
  local label=$1 hits; shift
  hits=$(grep "$@" <<<"$files") && { echo "$label (file name):"; echo "$hits"; bad=1; }
}
names "TOKEN PATTERN in" -E -e "$TOKENS"
for n in $QQ_ACCOUNT_NAMES; do scan "ACCOUNT NAME found in" -i -F -e "$n"; names "ACCOUNT NAME found in" -i -F -e "$n"; done
[ -n "$QQ_ACCOUNT_NAMES" ] || echo "secret scan: QQ_ACCOUNT_NAMES is empty, account names were not checked"
[ $bad = 0 ] && echo "secret scan: clean"
exit $bad
