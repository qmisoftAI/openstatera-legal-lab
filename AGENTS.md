# OpenStatera Legal Lab

Read README.md, docs/ARCHITECTURE.md, docs/VALIDATION.md and FORK-CHANGES.md
before code changes. Preserve upstream attribution and Apache-2.0 LICENSE.

Keep qwen3.5:9b; do not download or replace models, add cloud fallback or
approve legal sources automatically. Normal runtime is offline; explicit
--setup is a separate operator-authorized online provisioning step.

Do not commit .runtime, private cases, user source histories, credentials or
model files. Never copy or upload .legal_history from another project.
Keep migrations non-destructive. No unit-test suite; use manual CLI/UI checks
and independently curated legal evaluations. Record actual verification and
remaining limits accurately. A model or parser pass is not legal approval.
