# RE-20261222-003 · Checks that report success without knowing

- Category: tooling / coordinator / verification; 2026-12-22; found by code audit.
- State: VERIFIED for the listed code by offline regression tests; items marked "seen live" were observed in real coordinator runs.

## Symptoms

Each of these reported a good result although it had not checked, or could not tell:

| Check | False result | Cause |
|---|---|---|
| Secret scan | "clean" for files with spaces or Vietnamese names, for staged-only content, and outside a repository | `xargs` split or quoted paths, errors sent to `/dev/null`, `cd ""` succeeds |
| Progress bar, wait script | 100% or "stopped" when the network failed | Empty status treated as "not running" |
| Claim check | Read `results/` outside the project; a missing file gave "0/0" | Path fixed to the template's own depth; missing treated as empty |
| Job submission | "Accepted" when the server refused | The CLI prints the error and exits 0 |
| Secret pattern | Rejected ordinary names such as `task-...` or `mask-...` | Prefix `sk-` matched inside a word |

## Other mechanisms found in the same audit

- **Shared budget:** routine inventory used the calls that the waiting job needed, so an admissible job could wait forever. Serve demand first, then background work.
- **One bad item:** one oversized request stopped every later cycle. Reject the item, keep the loop.
- **Provider enums:** two cancel states were missing. Compare parsers with the enum of the pinned SDK, not with observed values only.
- **Local time assumptions:** the GPU week was assumed to start on Monday; the provider's own reset field says Saturday 00:00 UTC. Read such facts from the provider.

- **Read after write (seen live, 23/12/2026):** a read directly after a successful Git ref update returned the old value, and the job stopped as if it had lost a race. Use the write response as proof; read back only when that response was lost, and repeat the read.
- **Short outages (seen live, 23/12/2026):** one lost request ended a whole cycle. Repeat requests that have no second effect; leave the others to the caller.
- **Tests as a gate:** a test that reads live configuration can stop production when someone edits that configuration. Give it a frozen copy.
- **Sandbox differences:** a client that writes through an API failed in a sandbox that only allows `git push`, and hid the reason. Report the reason and offer the allowed path explicitly.

## Prevention

1. Give every check three outcomes: yes, no, unknown. Unknown is never printed as success.
2. Test a check with input it must reject, and with the check itself broken (no network, wrong directory, missing file).
3. Do not discard stderr or an exit code in a verification script.
4. Unit tests on pure functions are not enough. Run the real entry point against an offline double of the service; most of these defects were visible only there.
5. Confirm that a new regression test fails on the old code before trusting it.

Regression: `python -m unittest discover -s tests`. Project-specific evidence stays in the private workspace.
