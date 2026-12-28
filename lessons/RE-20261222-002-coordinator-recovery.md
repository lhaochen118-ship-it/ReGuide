# RE-20261222-002 — Separate orchestration success from external execution

- Category: coordinator / durable checkpoints / remote execution; 2026-12-22.
- State: VERIFIED for regression guards and coordinator recovery; live hardware execution not established.

## Symptoms and impact

A resource coordinator serialized independent accelerator acceptance stages, making one pending stage hide other stages. One actual tick terminated with an unclassified error after durable state changes. A separate mailbox operation persisted its canonical result but failed before publishing the projection. An external worker trigger returned HTTP 200 but the response parser did not recognize the schema; only a later actual code artifact demonstrated execution.

## Root cause and scope

Confirmed design issue: planning dependencies unnecessarily coupled independent acceptance tests. Confirmed observability issue: a catch-all error did not identify the failing phase. The exact historical runtime failure cause was not retained; a Git conflict or network failure is a hypothesis, not a proven cause. HTTP success, workflow success and job completion are distinct states.

## Correction and verification

- Independent planning stages with stable IDs; retain existing identity, lease, quota, scope and inventory gates. A blocked test does not justify bypassing them or changing account identity.
- Emit a sanitized stage and reason enum; retain canonical state and actual external reservation separately. Read back exact intended Git commit after an ambiguous ref update. Never force-push or blindly repeat an ambiguous external launch.
- Retry only the missing projection after a durable canonical result; preserve the original request ID. Verify the actual worker commit and independently execute the reviewed immutable source before crediting the code result.
- Regression and a real coordinator tick succeeded after changes. Independent worker code verification also succeeded. No claim of a hardware execution pass based on those results.

## Generalized prevention

Measure each layer separately: configuration/auth → identity/inventory → admission → reservation → external acceptance → terminal hardware execution → source and output hash/manifest → lease release. Preserve exact run and commit evidence in the authorized private workspace. Mark pending, denied, unknown and failed distinctly. Do not infer free capacity, provider entitlement, actual execution or scientific success from a green controller or unit test. Use bounded retries, continue useful local work, preserve deferred experiments and checkpoint at the next feasible action.

Public lesson contains no private credentials, identities, project methods or run receipts. Project-specific evidence remains in the private research workspace.

## 28 Dec 2026 — recovery and scoped terminal reconciliation

Two offline end-to-end regressions exposed real coordinator defects: recovery from a missing canonical branch checked legacy receipts but missed existing peer projections, and scoped REVIEW omitted terminal process reconciliation. A fresh initialization must distinguish prior operation in both supported protocols from a genuine first run. Scoped terminal reconciliation uses the same job-terminal predicate as the general writer and leaves sibling processes unchanged. It does not prove external worker session termination. Before correction: 340/342 tests passed; after correction: 342/342, zero skipped. Exact implementation and run evidence are retained in the authorized private repository. No live registry reset or external execution was performed. Existing state-history guards, reservations and provider checks remain necessary; these tests do not establish recovery if every independent history witness is lost.

## 28 Dec 2026 — exact input and output evidence contracts

Offline regression reproduced two inconsistent validation rules: the provider collection accepted extra dataset/competition/kernel sources beyond the frozen source sets, and a verified zero-byte text result could be COMPLETE yet block peer REVIEW. Compare the saved and actual source sets in both directions (case-insensitive provider names, absent empty categories allowed); do not accept a superset as the same experiment. For declared text outputs, verify actual existence, byte count and SHA-256 consistently at collection and REVIEW, including legitimate empty diagnostic logs. Transport verification is not scientific acceptance; missing or inadequate metrics still need scientific rejection or revision. Keep the nonempty code/FREEZE/test-log requirements. Regression: 342/344 before, 344/344 after, zero skipped. No live job or registry change; not evidence of actual provider metadata drift.
