# R01 CAM and job verification

Status `BLOCKED`. The workflow below defines acceptance evidence. R01 has no qualified post, reference machining job or production release. Work starts from the [R01 baseline](../baselines/) and [manufacturing capability record](../manufacturing/capability.toml).

## From requirement to physical inspection

| Stage | Evidence to retain |
| --- | --- |
| Native engineering source | Approved requirement and stable feature ID, native parametric CAD revision and hash, geometry after clean reopen and recompute, nominal dimensions and tolerances. For each derived SVG or DXF, compare units, scale, closed contours, bore and opening geometry, and locations against native geometry. |
| Setup and stock | Stock and spoilboard dimensions in millimetres, actual datum, WCS, tool and holder geometry, fixture solid geometry, screw positions and head heights, safe clearance, hold-down method and the applicable R01 envelope, calibration and configuration revision. Identify every stock blank and any repositioning as its own setup. |
| Saved CAM operations | Hash and reopen the saved FreeCAD document. Record operation order, active tool assignments, start and final depths, pass schedule, stepover, finish allowance, tabs and clearance settings. Link each required feature to the operation that machines it. |
| Exact posted programme | Retain the emitted bytes and SHA-256, post source and digest, FreeCAD runtime build, options, target FluidNC version, sender and configuration revision. Capture both source and post-change evidence when changing a post, tool or controller. |
| Independent verification | Read the emitted file through an independent interpreter. Retain the interpreted motion and event output with source-line references. Verify machine- and work-coordinate travel, modal units and distance mode, approach and retract, target depth, allowed commands, tool and spindle events, stock and fixture clearance, stop boundaries and terminal state. |
| Stock removal | Archive the simulator name, version, resolution, tool and fixture inputs, output and geometric comparison to the intended part. Check the residual or removed material at each feature. Add a sweep or conservative clearance calculation for fixture screws, clamps, holder and router body if the simulator omits them. |
| Supervised trial | Record operator approval, configuration and job hashes, setup checks, observed states at boundaries, cutter and material IDs, deviations, photographs if appropriate, measurement equipment and uncertainty, and result for each required feature. Retain raw records privately when they include sensitive details. |

The applicable feature inventory can contain internal and external profiles, bores, drilled holes, pockets, dogbones, holding tabs, multiple depth passes, finishing passes, stock nesting and fixture holes. Include whether each feature is required by that job, where it fits in the manufacturing sequence and how it will be checked. Track tool changes, pauses and separate stock jobs as operations with acceptance evidence.

| Feature example | Observable evidence |
| --- | --- |
| Fixing bore | CAD cylinder or closed bore contour. CAM bore or drill operation references correct geometry. Posted tool sweep reaches the centre, diameter and depth within tolerance. The simulated bore breaks through only where required. Physical inspection confirms location and size. |
| Perimeter opening or pocket | CAD and export retain the opening. CAM assigns a matching profile or clearing operation. Interpreted motion covers the required material volume. Simulation shows the opening and retained walls. |
| Holding tab | Operation contains the approved tab positions and height. Posted motion leaves the tab material. Simulation retains the tab until the intended separation. Check during the physical trial. |
| Mating or fixture feature | Relative position in model and derived file, surface geometry after simulation and fit or measured alignment after machining. |
| Stock boundary and nesting | Each piece and its tool sweep fit its assigned stock blank, with cutter access, safe movement between operations, workholding space and an explicit datum for every setup. |

A generated path, a screenshot or a process exit is supporting context. The evidence must show the corresponding feature in the saved CAM operation, posted motion, material result and physical inspection where applicable. Use `BLOCKED` when mandatory evidence is missing or a simulator cannot observe a required property. Use `NOT RUN` when a defined check has yet to run. Keep failed checks with the job evidence.

## Fixture holes before screw-down

Use two separately checked job files as the first qualification candidate.

1. Job A cuts only the planned fixture holes with the initial workholding installed. Record the initial clamp geometry and intended hole locations. Check the posted final retract, clear park position, cutter stop, end-of-programme state and absence of further motion.
2. At the boundary, the owner verifies that Job A ended, the cutter stopped and the machine is in the approved safe state for access. Record the installed screw positions and head heights. Record any stock displacement, tool change or datum disturbance. Control access and restart in accordance with the [operator procedure](../docs/operator.md).
3. Job B uses the changed workholding model, the recorded stock revision and a verified datum. Its file explicitly establishes required modal state. Check trajectory clearance for the new screws, the initial approach, any probing and the final halt before operator approval.

A single-file pause sequence needs independent evidence on the exact firmware, sender and physical controls. Verify that queued motion has ended, the cutter is in the approved safe state and resume requires deliberate owner action. Record the response to cancel, interrupted execution, sender disconnect and restart. Qualify tool-change boundaries against the same criteria, with a verified replacement tool and Z reference. [V1 Milling Basics](https://docs.v1e.com/tools/milling-basics/), [FluidNC supported G-codes](https://wiki.fluidnc.com/en/features/supported_gcodes).

## Reference jobs

Use the Maryport Baseboards manufacturing approach as the starting point. Retain the fixing-bore and perimeter-opening regressions by testing actual geometry and resulting motion. The [tool evaluation](tool-evaluation.md) records the current candidates and gaps. First physical reference jobs and any strut geometry remain subject to R01 source recovery, measured travel, workholding and owner approval. No executable machine job is provided with bootstrap.
