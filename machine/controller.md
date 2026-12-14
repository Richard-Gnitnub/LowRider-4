# R01 controller configuration

**BLOCKED** for controller change and motion validation. Startup logs supplied by the owner on 9 October 2026 report Jackpot3 TMC2226, FluidNC 3.9.9 and the `config.yaml` file on LittleFS. One snapshot reported passing driver diagnostics on X, Y, Y2, Z and Z2. A later troubleshooting snapshot reported those drivers undetected. The saved controller ranges differ from historical machining planning dimensions. The [R01 checklist](../baselines/as-built-checklist.md#controller-details) requests the read-only evidence needed to identify the current controller. Measure the machine before deriving usable limits.

## Capture and retain

Keep the complete active configuration and recovery bundle in private storage. The capture record should identify the board revision, firmware build, WebUI build, active configuration filename, relevant files and hashes, upstream URL and exact revision where traceable, date and owner review. Record how the power supply and motor drivers were identified. Keep controller network settings and credentials private.

Document the axis and motor assignments, pin ownership and polarity, motor direction, current and steps per millimetre, travel, speed and acceleration, homing cycles and endstops, the independent Y/Z pull-offs, probe, spindle outputs and any job or WebUI macros. Keep proposed settings revisioned with their reason and expected change. Export only the settings and evidence that are suitable for the public repository.

## Verification and recovery

Compare a candidate offline with the last accepted sanitised baseline and the pin map for the exact board and firmware. Review changes to limits, home direction, directions and pull-offs, output states, driver configuration and the macro call chain. Compare active configuration against both the measured mechanical envelope and verified stop behaviour. A syntactic check or a synthetic pin test verifies a software rule. It cannot verify which wiring or firmware is active.

Preserve the prior active files, firmware identity and WebUI assets before any authorised change. Record the matching upstream recovery instructions and a known-good recovery bundle. For a supervised restore, record the flash and file versions approved by the owner and follow the board-specific power and connection procedure. Compare the restored boot identity and active-file hash, then verify applicable safety and motion checks under the [commissioning plan](../commissioning/README.md).

The historical macro pack is a private design reference. Confirm measured plate thickness, probe input behaviour, clearance and exact runtime interpretation before any managed probe routine. Current firmware and WebUI identities, actual machine configuration, physical stop behaviour and the accepted board pin map remain open. [V1 Engineering Jackpot3](https://docs.v1e.com/electronics/jackpot3/), [FluidNC source and documentation](https://github.com/bdring/FluidNC), [V1 Engineering FluidNC configuration](https://github.com/V1EngineeringInc/FluidNC_Configs).
