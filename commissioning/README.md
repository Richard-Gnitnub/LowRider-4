# R01 commissioning

**NOT RUN.** Review recovered evidence for each stage and carry forward accepted observations with their original configuration and date. Each powered stage requires a defined supervised procedure and explicit owner authorisation. Document the expected behaviour and stop conditions before the trial.

| Stage | Record |
| --- | --- |
| 1. Mechanical inspection | Installed gantry, core, YZ plates, rails, belts, lead screws, bearings, router mount, struts, fasteners and cable/hose routing. Verify interference and access. |
| 2. Table, flatness and rails | Rail diameters, spacing and alignment, table support and flatness, spoilboard datum and measurement grid. Confirm stable support. |
| 3. Electrical inspection | Supply and labels, cable and terminal condition, protective measures, physical stop and isolation. Record competent-person assessment where required. |
| 4. Endstops and probe | Switch positions, appropriate input changes, actuator clearance, probe polarity and thickness. |
| 5. Motion direction | Confirm each axis and paired motors respond correctly within controlled travel. Isolate router power for these trials. |
| 6. Initial homing | Homing order, direction, clearance, switch actuation and release, pull-off and alarm recovery. |
| 7. Axis travel and scale | Measure usable XYZ travel separately from firmware limits. Compare commanded and measured travel and document any correction with the changed configuration revision. |
| 8. XY squareness | Record reference mark positions, baselines and diagonals, calculation and post-adjustment repeat. |
| 9. Z gantry levelling | Record left and right readings against the chosen surface, applicable pull-off changes and repeat verification. |
| 10. Router tramming | Record indicator geometry, sweep positions, readings and clearance. |
| 11. Spoilboard | Record stock, map of fixture points and fasteners, survey and authorised surfacing result. |
| 12. Homing repeatability | Record repeated machine position measurements independently of cutter performance. |
| 13. Dimensional machining accuracy | Measure cut features against a drawing. Record cutter, material, run conditions and measurement uncertainty. |
| 14. Reference cuts | Use a released trial job with defined stock, workholding, simulation evidence and inspection criteria. Preserve failures and results. |

The [LowRider 4 calibration guide](https://docs.v1e.com/lowrider/#initial-calibration), [Jackpot3 tests](https://docs.v1e.com/electronics/jackpot3/#tests) and each intended woodworking part's fit requirements inform acceptance criteria. Set limits and uncertainty before testing. General upstream examples and historical dimensions are planning inputs. Where a guide gives a method without a tolerance, agree the required tolerance from the intended part fit or use before testing.

## Measurement record

Copy this field list into a run-specific record. Preserve prior raw and processed results to allow drift checks.

- Record ID, date, operator, supervisor, authorisation and machine configuration revision.
- Stage, requirement ID, feature or datum, axis and units.
- Instrument ID, resolution, calibration reference, measurement method and uncertainty.
- Individual readings and repetitions, calculations and applicable environmental or tool conditions.
- Acceptance limit and source, verdict and relevant evidence links.
- Unexpected behaviour, cause assessment, correction and retest, if applicable.
- Owner disposition and release or restriction.

Use PASS, FAIL, BLOCKED, NOT RUN or NOT APPLICABLE. Include the reason for any blocked, unrun or inapplicable stage. An accepted homing result and an accepted machined dimension are distinct records.
