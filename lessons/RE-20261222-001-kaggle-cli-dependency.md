# RE-20261222-001 — CLI installation success does not prove executable readiness

- Symptom: the pinned Kaggle CLI package installed successfully, but all CLI commands failed before execution. An isolated Python 3.11/3.12 matrix reproduced `ModuleNotFoundError: No module named 'six'`.
- Cause: a runtime dependency was missing even though pip reported installation success. A clean environment is needed to detect missing transitive dependencies; relying on packages already present in a notebook/runner can conceal the defect.
- Fix: declare `six==1.17.0` alongside `kaggle==2.2.5`, install in a fresh venv using a pinned Python version, isolate HOME/config for account commands, and test the executable before contacting the provider.
- Verified: Python 3.11 and 3.12 both passed the import, version and help-option checks for kernels list/push/output and quota after the dependency fix. This is a CLI compatibility regression result, NOT a live hardware or provider-quota result.
- General rule: before a remote job, separately verify package installation, executable/import, command schema, auth, actual quota and provider-side inventory. Classify failures and stop after bounded attempts; never hide an auth or runtime failure with account switching or fabricated results. Keep sensitive identifiers and raw errors containing credentials out of shared logs.
