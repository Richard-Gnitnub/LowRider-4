# Manufacturing capability

[Capability manifest](capability.toml) provides the machine-readable status for R01. Read `schema_version` before interpreting fields. This bootstrap publishes schema version 1 with a blocked capability.

Consumers must require an accepted revision, expected units, a passing status, explicit release authorisation and applicable physical qualification evidence before treating any job as eligible. Missing or unfamiliar values block eligibility. Empty arrays convey zero qualified entries. The envelope, material thickness bounds, postprocessor identity and controller compatibility will be populated only from an owner-accepted evidence set. No cross-repository consumer is enabled at bootstrap.

A future accepted capability must identify the machine configuration and current calibration evidence behind each qualified combination of material, cutter, cutting parameters, operation and workholding. Reassess affected combinations if the machine configuration changes.
