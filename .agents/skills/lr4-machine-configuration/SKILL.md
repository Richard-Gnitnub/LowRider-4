---
name: lr4-machine-configuration
description: Identify the installed LowRider 4 subsystems, document hardware and revision control, and validate candidate Jackpot 3 or FluidNC configuration offline.
---

# Machine and controller configuration

1. Begin with the [project state](../../../PROJECT_STATE.md) and open its current machine record. Tie each hardware claim to a dated observation, label, measurement, build record or sanitised backup. Mark missing observations as unknown. Record upstream defaults, historic proposals and community parts as candidates.
2. Capture model and revision, dimensions and datums in millimetres, drive and endstop arrangement, tool mounting and power information. Inventory the controller, drivers, motor labels, firmware and WebUI versions separately. Record the physical wiring evidence needed to reconcile each axis, endstop, probe and router control.
3. Keep the original backup in protected local storage. Record firmware identity, board revision, backup date and source identity. Export a sanitised copy for offline review. Remove credentials, tokens, personal identifiers and private network information from files, logs and screenshots.
4. Use the installed board and firmware revisions when selecting the upstream configuration. Compare the candidate with a known baseline. Check board pin roles and conflicts, axis assignments, directions, steps per millimetre, current, travel, independent homing and pull-off behaviour, endstops, probe, feeds, acceleration and macro compatibility. Record both expected and observed values and flag unresolved semantics.
5. Run a realistic negative case against a disposable copy, such as a pin conflict or homing-direction change. Keep the original and candidate as distinct records. Report which checks need the installed machine or owner review.

Keep this workflow offline. Firmware flashing, configuration uploads, router energising and motion require explicit owner authorisation and an appropriate supervised procedure. Use [lr4-safety-review](../lr4-safety-review/SKILL.md) for safety-critical changes.
