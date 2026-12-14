# R01 requirements and verification

[The original R01 brief](R01-master-brief.md) preserves the supplied text. The owner subsequently authorised public visibility. Apply that decision in place of the brief's initial private-repository instruction. R02 remains a development concept. This repository has no adopted R02 requirements or selected R02 design.

[The requirements register](r01.toml) maps every section of the brief to its implementation or engineering record. `implemented` describes bootstrap coverage. `partial` identifies obligations that extend into baseline capture, commissioning or qualification. Physical acceptance requires a separate owner decision with evidence.

## Evidence

Run `.venv/bin/python -m lowrider4 regression`. The report in `reports/bootstrap.json` records Git commit and tree, worktree cleanliness, tracked source SHA-256 hashes, versions, scope, checks, pytest cases and limitations. For an exact local commit run with `--require-clean`. GitHub runs the same checks against the PR merge candidate and retains its report. Result states are PASS, FAIL, BLOCKED, NOT RUN and NOT APPLICABLE. Tests that are skipped or absent cause failure.

Run `.venv/bin/python -m lowrider4 release-check` to check freshness of the bootstrap evidence and current manufacturing hold. It exits nonzero while R01 qualification is blocked. Accepted engineering results should identify the measurement equipment, revision, applicable requirements, raw evidence, criteria and owner acceptance. Retain failed trials and their disposition.

A critical feature trace links its requirement, native CAD geometry, export, saved CAM operation, postprocessed motion, simulated result and measured part. Verify the feature at each relevant stage. A screenshot or successful export gives no evidence of cutting behaviour.

## Deliberate defects

Bootstrap tests mutate disposable copies of the R01 source, register, baseline and capability records. They exercise a changed source, missing requirements and inventory, unsupported physical or capability pass claims, invalid evidence paths, stale or altered reports, and empty or skipped pytest runs. Each test expects the intended rejection reason.

The following permanent engineering fixtures are pending appropriate authoritative inputs and independent verification. Record each rejection reason against the changed artefact. A failure in an unrelated check does not demonstrate detection.

| Requirement | Deliberate defects | Evidence or verifier needed |
| --- | --- | --- |
| R01-09, R01-10, R01-16 | Missing fixing bore, infilled perimeter opening, shifted mating feature, wrongly scaled DXF, missing printable component | Reviewed native model and export, geometric feature checks and inspection of sliced build items |
| R01-11, R01-16 | Duplicate or conflicting controller pin, changed homing direction | Published board capability, installed firmware, sanitised owner-accepted config and board-specific validator |
| R01-14, R01-15, R01-16 | Missing holding tab, wrong cutter, travel outside limits, rapid below clearance, fixture-screw intersection, missing screw-down boundary, final depth error, unsupported command | Saved CAM job, post revision, controller semantics, interpreter, verified stock/workholding geometry and simulation |
| R01-15, R01-16, R01-17, R01-18 | Missing required simulation, failed physical trial marked as passed, weakened engineering verifier or baseline | Qualification evidence contract, accepted control specimens, independent replay and protected review |
