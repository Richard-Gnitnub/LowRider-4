---
name: lr4-cam
description: Prepare offline FreeCAD CAM, FluidNC postprocessing, independent G-code and stock checks, and tooling records for wood sheet jobs.
---

# CAM and manufacturing evidence

1. Identify the native CAD revision, stock, material, fixture and cutter. Trace each critical feature from requirement through actual geometry and export into a saved CAM operation. Include features that a profile could hide, such as a missing bore, infilled opening or omitted tab.
2. Record the native job and the actual stock and workholding datum. Check work coordinates, separate stock jobs, tool assignment, safe retraction and operation order. When fixture holes precede screw-down, retain an explicit job boundary or a verified stop sequence. Confirm the intended resume state, tool changes and final state.
3. Pin the postprocessor and target FluidNC revision. Review emitted G-code with an independent interpreter that accounts for modal state, including units, coordinate system, absolute/incremental motion, canned cycles, spindle commands and tool changes. Flag unsupported commands. Measure interpreted bounds and depth against the qualified work envelope and setup.
4. Replay the material removal for the appropriate stock, cutter geometry and fixture volumes. Use the interpreted cutter trajectory to check rapid clearance, screws, clamps, unexpected plunge, tabs, remaining material and final feature coverage. Where the simulator cannot verify a necessary property, record the limitation and the missing evidence. Keep saved CAM, postprocessed code, simulation and physical result as independently identifiable records.
5. Use a stable tool identifier. Record manufacturer data, cutter and shank dimensions, flute count, usable cutting length, compatible collet and speed limit. Record feeds, router speed, plunge, depth, stepover and resulting chip load for the material and thickness. Record manufacturer guidance, candidate settings and measured result in their respective fields.
6. Test at least one relevant deliberate loss on disposable inputs before claiming a new verifier detects the failure. Name the intended rejection and inspect why it failed. Route live machine or machining trials through [lr4-commissioning](../lr4-commissioning/SKILL.md).
