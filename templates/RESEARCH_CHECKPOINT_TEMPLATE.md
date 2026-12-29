# Research memory checkpoint · <CP-ID>
Copy into research/checkpoints/CP-<unique-id>.md; maintain research/checkpoints/README.md as the checkpoint index. Use every 3 substantive steps or the next safe boundary after 30 minutes active work (whichever earlier), plus mandatory batch/gate/handoff triggers. GPT Work Web additionally commits and verifies each small coherent increment immediately, updating the existing checkpoint with WIP/evidence and exact resume action; do not wait for this consolidation interval. Source: docs/research-memory-protocol.md in ReGuide.

## 1. Coverage cursor
- Project, authorized branch, previous CP-ID, date, owner/session:
- Trigger, actual completed research steps, current focus / ongoing work IDs / reviewed result cursor / next adaptive review:
- Start/end source commit range, run IDs, note/log ranges, subagent reports and source docs actually reviewed:
- Source inventory (each new source → captured IDs or exclusion reason):
| Source / range / run | Actual review depth | Finding/incident IDs or reason no material delta | Pending |
|---|---|---|---|
| | | | |
- Inaccessible/unreviewed sources and limitations (do not claim complete coverage):

## 2. Central incident delta (ReGuide)
| Incident ID | Error / root cause or hypothesis | Fix / verification | Generalized guard / recurrence | Central path + confirmed commit or CENTRAL_SYNC_PENDING |
|---|---|---|---|---|
| | | | | |

## 3. Topic scientific delta
| F-ID / card | New / revised / merged / invalidated | One-sentence finding | I-level / novelty / evidence | Source and affected dependents |
|---|---|---|---|---|
| | | | | |

## 4. Paper composition and backlog decisions
- P-IDs changed, CORE/SUPPORT/APPENDIX findings, dependency/overlap and why:
- Independent candidates or merge/split recommendation; not manuscript drafting:
- New or updated follow-up dossiers / priorities / next highest-ranked eligible direction:

## 5. Audit and persistence
- Count deltas from actual rows; empty delta allowed:
- ID/link/dependency check, proof/claim/raw data audit; actual results / skipped and reason:
- ReGuide main + confirmed commit or pending with reason:
- Topic branch + confirmed commit or PROJECT_SYNC_PENDING with reason:
- Read-back and cursor for next checkpoint (record commit receipt after commit in next CP or handoff; don't predict its own SHA):
- GPT Work incremental recovery: latest confirmed remote branch/commit and evidence path, small completed/unfinished increment, exact next action, pending sync or unavailable remote (if any); reuse current checkpoint, not a separate registry:
- If using the shared conversation ledger: its canonical path, exact process_id, assigned actor/model and task IDs, applicable attempt/revision, last inspected commit, this process/worker's handled message IDs and unresolved question IDs (include pending append IDs if a write is uncertain; no duplicate conversation log):

## 6. Resume
- Current three-cycle GPT group: completed cycles (0–3), cycle checkpoint references, unfinished action/constraint if interrupted; lane A/B, originating occurrence, generation, handoff SHA, successor request ID and confirmed claim or pending reason, actual start time with offset, controller and confirmed hourly task ID/schedule, common portfolio/candidate ID/verified owner-claim commit, other-agent ownership references, own checkpoint/cursor, actual invocation/skip evidence if observable (runtime or quota unavailable, or no disjoint candidate), per [ReImple AGENTS](https://github.com/lhaochen118-ship-it/ReImple/blob/main/AGENTS.md).
- Highest-value next action, exact task/command/proof question:
- Branch Claude record and last verified (process, attempt, result) cursor, pending OPEN or unverified returns if relevant:
- Pending sync and missing evidence:
- Concise user-facing summary, if needed:

- Assigned goal, venue/track, quality gate, acceptance target and actual justified forecast separately:
- Loop state and pause/success reason; remaining context/budget if observable:
- Last validated step, exact unfinished next action, current job IDs/status/config hash/output manifest, dependencies and pending sync:
- On actual runtime resume: restore this cursor, reconcile artifacts and reuse validated results. Continue within the assigned scope and stopping point; preserve WAITING when the user requested a new prompt before the next task. No automatic reactivation assumed.

- Before ending the session: verify goal satisfaction or actual pause constraint; identify independent/pivot alternatives considered and any feasible next action. If fewer than three substantive cycles are complete and meaningful work remains within the authorized scope and stopping point, continue immediately after the checkpoint (#67). At three cycles, end the invocation and hand off to the next generation per ReImple AGENTS; record any unavoidable interruption honestly.

- Connectivity incident/attempts and last verified state; offline tasks completed; deferred remote run IDs and NEXT_RUNS.md links; UNKNOWN submitted jobs; next sensible reconnect check and pending sync. Resume eligible batch only after verification (#68).
