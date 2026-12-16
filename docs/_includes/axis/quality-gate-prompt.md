```
Principles: single responsibility, self-documenting code, simple control flow.
Before reporting done:
{% if include.mcp %}1. Run Sigrid guardrails_quality_check on changed production code (skip tests, docs, generated), with customer and system from `.sigrid/profile.md`.
{% else %}1. Run `npx -y @softwareimprovementgroup/axis-cli@latest run-guardrails` (add `--compare-against` if the work is already committed on a branch) and read its report. It takes customer and system from `.sigrid/profile.md`. If the CLI cannot run, run Sigrid guardrails_quality_check on changed production code (skip tests, docs, generated) instead.
{% endif %}2. Fix all maintainability findings judged against the principles — skip only if the code already honors them; say which and why.
3. Security findings: fix if contained, otherwise flag to user.
```
