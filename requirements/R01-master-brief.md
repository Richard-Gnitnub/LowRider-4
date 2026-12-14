# LowRider 4 — Engineering, Commissioning and Manufacturing Repository

## 1. Mission

Establish a dedicated engineering repository for my V1 Engineering LowRider 4 CNC machine.

The repository shall become the authoritative source for its mechanical configuration, electrical systems, controller configuration, calibration, modifications, tooling, maintenance and qualified manufacturing processes.

Build upon the engineering practices, reusable skills, regression testing and lessons established across my existing repositories.

The LowRider 4 is primarily intended for machining wood sheet materials, including model railway baseboards, furniture and workshop projects. Metal machining belongs to a separate CNC project.

Do not develop unnecessary software or reproduce functionality that already exists in suitable upstream projects.

## 2. Repository and development environment

Create:

- Local project: `/home/richard/PycharmProjects/LowRider-4`
- GitHub repository: `Richard-Gnitnub/LowRider-4`
- Default branch: `main`
- IDE: PyCharm
- Operating system: Linux Mint
- Python: CPython 3.12.3, subject to workstation verification
- Project interpreter: `.venv/bin/python`

Initially keep the repository private. Separate any future community releases from private machine configuration and engineering records.

Configure:

- A reproducible Python environment.
- `pyproject.toml` and dependency locking.
- PyCharm shared run configurations.
- Environment setup and diagnostic scripts.
- Git and GitHub integration.
- Ruff, pytest and appropriate static analysis.
- GitHub Actions.
- Appropriate `.gitignore` and `.gitattributes` files.
- Repository recovery and backup procedures.

Discover installed software, versions and capabilities before selecting dependencies.

Reuse the established FreeCAD runtime arrangements from my other repositories where applicable. Keep the FreeCAD host Python separate from the project virtual environment.

Set up the project and interpreter directly. Do not unnecessarily delegate terminal commands to me.

## 3. Existing repository review

Before creating the engineering workflow, inspect the current local and GitHub versions of:

- `tracktemplate`
- `Engineering-Regression-Framework`
- `Maryport-Baseboards`
- `Class-97302`
- `97302-N20-Motor`
- `BR-Wagons`

Inspect their AGENTS.md files, project profiles, skills, regression runners, requirement registers, CI workflows, manifests and relevant engineering decisions.

Produce a concise reuse matrix identifying:

- Existing capability.
- Source repository and commit.
- Relevance to LowRider 4.
- Whether to reuse, adapt or exclude it.
- Any dependency or implementation limitations.

Do not blindly copy entire governance systems.

The Engineering Regression Framework must not be treated as an implemented dependency until its actual implementation and release status have been verified. Reuse proven project-level implementations where necessary.

Never modify the existing repositories as part of establishing this project.

## 4. Engineering principles

Apply the following principles throughout:

- Approved requirements must not silently disappear.
- Native engineering sources take precedence over derived exports.
- Preserve accepted revisions and their evidence.
- Every critical manufacturing feature must survive the complete CAD-to-CAM workflow.
- Automated tests must detect missing features, not simply confirm that files exist.
- Digital verification does not establish physical performance.
- CAM export does not constitute CAM simulation.
- Record failures and investigate their causes.
- Never weaken regression tests merely to obtain a pass.
- Keep engineering governance proportional to the task.
- Prefer simple, readable and maintainable solutions.
- Use millimetres as the primary engineering unit.
- Preserve the owner's authority over engineering acceptance and release.

Use UK English throughout documentation.

## 5. Establish the machine baseline

Identify and document the actual machine configuration from available photographs, build records, invoices, CAD files, controller backups and previous LowRider conversations.

Known configuration and design intent include:

- V1 Engineering LowRider 4.
- Jackpot 3 controller.
- FluidNC firmware.
- UK DeWalt router, expected to be the D26200.
- Dual Y and dual Z drive arrangements.
- Touch-plate probing.
- Bambu Lab X1C for printable components.
- Wood sheet machining.
- Folding torsion-box table development.
- Dust extraction and cable-management improvements.

Verify each item against the actual machine. Do not present historical proposals as installed equipment.

In particular, establish:

- Machine dimensions and usable cutting envelope.
- Rail sizes and spacing.
- Gantry construction.
- Strut plate configuration.
- Router and collet specifications.
- Stepper motors and drivers.
- Endstop positions and configuration.
- Controller firmware and WebUI versions.
- Power supply.
- Spoilboard and workholding arrangements.
- Current mechanical and electrical completion status.

Record unknown information explicitly.

Create an as-built baseline independently of proposed modifications. Do not commission a machine solely from assumed dimensions or upstream defaults.

## 6. Repository architecture

Establish a practical modular structure along these lines:

```text
LowRider-4/
├── AGENTS.md
├── README.md
├── PROJECT_STATE.md
├── CHANGELOG.md
├── pyproject.toml
├── .agents/
│   └── skills/
├── .github/
│   └── workflows/
├── .run/
├── baselines/
├── requirements/
├── references/
├── machine/
│   ├── configuration/
│   ├── mechanical/
│   ├── electrical/
│   ├── controller/
│   ├── calibration/
│   └── maintenance/
├── table/
├── tooling/
├── materials/
├── modifications/
├── macros/
├── cam/
│   ├── postprocessors/
│   ├── simulation/
│   ├── fixtures/
│   └── reference_jobs/
├── commissioning/
├── manufacturing/
├── engineering/
├── src/
│   └── lowrider4/
├── scripts/
├── tests/
├── docs/
└── reports/
```

Refine this structure following the repository review. Avoid creating empty directories, speculative abstractions or unnecessary documentation.

Keep generated reports outside normal source commits unless intentionally retained as engineering evidence.

## 7. Skills architecture

Adopt the successful progressive-disclosure approach from TrackTemplate.

AGENTS.md shall contain concise, always-on repository rules and routing instructions. Specialist skills shall contain repeatable workflows. Canonical engineering documents shall own requirements and decisions.

Review and adapt the following existing TrackTemplate skills:

- Context recovery.
- Handoff.
- IDE workspace alignment.
- Python writing.
- Debugging.
- Task automation.
- FreeCAD object model.
- OCCT geometry.
- Change validation.
- Quality review.
- Security review.
- Technical authoring.
- Release readiness.
- Architecture review.
- Simplification.

Create additional LowRider-specific skills where justified:

| Skill | Responsibility |
|---|---|
| `lr4-machine-configuration` | Hardware inventory and configuration control |
| `lr4-fluidnc` | Firmware, controller configuration and offline validation |
| `lr4-mechanical-design` | Mechanical modifications, interfaces and native CAD |
| `lr4-print-manufacture` | Printable components, slicing and fit verification |
| `lr4-table-design` | Torsion box, trolley, support and spoilboard engineering |
| `lr4-calibration` | Machine measurement, squaring, levelling and tramming |
| `lr4-cam` | FreeCAD CAM, machining operations and postprocessing |
| `lr4-gcode-validation` | G-code interpretation, limits and motion verification |
| `lr4-cam-simulation` | Stock removal, collision and workholding checks |
| `lr4-tooling` | Cutter inventory and qualified cutting parameters |
| `lr4-commissioning` | Physical trials and machine acceptance |
| `lr4-maintenance` | Inspection, servicing and configuration drift |
| `lr4-regression` | Requirement-based engineering regression |
| `lr4-safety-review` | Machine hazards and safe operating boundaries |

Consolidate overlapping skills where sensible.

Inspect available installed Codex skills and plugins for CAD, SVG, DXF, 3D modelling, mesh inspection, documentation, GitHub and software development. Reuse suitable existing capabilities instead of duplicating them.

Use deterministic scripts for repeatable verification rather than relying entirely on agent judgement.

## 8. Upstream research and community integration

Use official V1 Engineering documentation as the primary machine reference:

- https://docs.v1e.com/lowrider/
- https://docs.v1e.com/tools/milling-basics/
- https://github.com/V1EngineeringInc/FluidNC_Configs
- https://github.com/bdring/FluidNC
- https://forum.v1e.com/

Recover the LowRider project research already completed, including the project source files:

- Community Gantry Tools.
- CNC Setup Questions.
- Repository Cleanup Authorization.

Inspect the actual source material rather than relying on conversation summaries.

Investigate and register useful community developments, including:

- Jason Yeager's automatic Z-levelling routine.
- Zach Zundel's Squaring Helper.
- Jamie/Vector76's G-code Test Pattern Generator.
- Printed dial-indicator tramming tools.
- Z-axis parking and support blocks.
- Z-limit switch setting aids.
- Belt-tension measurement tools.
- Dual Y-rail modifications.
- Cable festoon arrangements.
- Dust-shoe and replaceable bristle-strip modifications.
- Emergency-stop mounting solutions.
- LR4-compatible touch-plate mounts.
- MillMage and its Linux availability.
- FreeCAD CAM and suitable FluidNC postprocessors.

Useful starting points:

- https://square.zach.network/
- https://vector76.github.io/gcode_tpgen/
- https://forum.v1e.com/t/gcode-variables-and-loops/41588/17
- https://forum.v1e.com/t/squaring-helper/52986

For each community development, record the author, source, revision, purpose, compatibility, limitations, reuse permissions and validation status.

Prefer upstream integration over unnecessary forks. Pin dependencies and preserve attribution. Do not redistribute third-party designs unless their terms permit it.

Community modifications must remain candidates until their compatibility and safety have been established.

## 9. Mechanical engineering and modifications

Maintain a subsystem inventory covering:

- Gantry.
- Core.
- YZ assemblies.
- X, Y and Z motion.
- Rails and bearings.
- Belts and tensioners.
- Leadscrews.
- Router mounts.
- Strut plates.
- Dust extraction.
- Cable and hose management.
- Endstop mounts.
- Probe mount.
- Parking supports.

For each subsystem retain applicable native CAD, drawings, dimensions, hardware inventory, photographs and inspection evidence.

Develop modifications using editable, parametric FreeCAD models wherever practical.

Check:

- Mating interfaces.
- Fastener access.
- Assembly sequence.
- Interference and collision.
- Full motion envelope.
- Maintenance access.
- Structural suitability.
- Print orientation and manufacturability.

Use the Class-97302 and N20 projects as examples of interface verification, first-fit coupons and staged physical qualification.

Do not substitute an attractive CAD render for engineering verification.

## 10. Folding torsion-box table

Recover and import the existing LowRider torsion-box table project.

Historical design information includes approximately:

- X board dimension: 1040 mm.
- Y board dimension: 1863 mm.
- MDF internal web construction.
- Available 24 mm OSB top skin.
- Interlocking grid webs.
- Glued and screwed construction.
- Temporary removable L-girder legs.
- Future folding trolley with wheels.

Verify these against the actual drawings and approved design revisions.

Maintain the table as an independent subsystem with its own:

- Native FreeCAD assembly.
- Parametric dimensions.
- Cut lists.
- SVG and DXF manufacturing files.
- Stock layouts.
- Assembly bores and mating features.
- Workholding arrangements.
- Assembly instructions.
- Structural and stability checks.
- Physical inspection records.

Evaluate the folding mechanism, centre of gravity, restraint, positive locking, castor capacity and stability in both working and storage positions.

Verify that table movement cannot compromise rail alignment or machine calibration.

Do not approve a folding mechanism without suitable engineering assessment and physical trials.

## 11. Controller and FluidNC configuration

Establish revision-controlled management of the machine's Jackpot 3 configuration.

Retain:

- Firmware identity.
- Upstream configuration source and revision.
- Sanitised as-built configuration.
- Candidate configurations.
- Axis assignments.
- Motor direction.
- Steps per millimetre.
- Travel limits.
- Current settings.
- Homing parameters.
- Endstop definitions.
- Independent motor pull-off values.
- Probe configuration.
- Acceleration and maximum feed rates.
- WebUI and macro compatibility.
- Configuration backup and restoration procedures.

Develop offline validation of configuration files against the installed board and firmware version.

Detect unintended changes to safety-critical configuration, including pin assignments, homing direction, travel limits and motor settings.

Do not assume configurations from earlier Jackpot versions are compatible with Jackpot 3.

Do not commit Wi-Fi passwords, access tokens or sensitive network information.

Do not flash firmware, upload configurations, energise the router or command machine movement without explicit owner authorisation and an appropriate supervised procedure.

## 12. Machine calibration and commissioning

Develop a structured commissioning programme based on V1 Engineering's recommended procedures.

Cover:

1. Mechanical inspection.
2. Table flatness and rail alignment.
3. Electrical inspection.
4. Endstop and probe operation.
5. Motion direction.
6. Controlled initial homing.
7. Axis travel and scale calibration.
8. XY squareness.
9. Z gantry levelling.
10. Router tramming.
11. Spoilboard preparation and surfacing.
12. Homing repeatability.
13. Dimensional machining accuracy.
14. Controlled reference cuts.

Use community calibration tools where verified compatible.

Develop measurement records that capture the actual values, measurement equipment, uncertainty, configuration revision and acceptance criteria.

Separate machine-position repeatability from actual cutting accuracy.

Derive acceptance tolerances from the official guidance and intended woodworking requirements. Do not invent precision claims.

Retain historical calibration results so machine drift can be identified.

## 13. Tool library and materials

Create a machine-specific tooling library.

For each cutter, retain:

- Unique identifier.
- Manufacturer and product reference.
- Cutting diameter.
- Shank diameter.
- Flute count.
- Cutting length.
- Overall length.
- Cutter geometry.
- Compatible collet.
- Maximum rated speed.
- Intended material.
- Qualified machining parameters.
- Physical trial evidence.

Develop material profiles for MDF, plywood, OSB and other relevant wood products.

Include feed rate, spindle speed, plunge rate, depth of cut, stepover, chip load and observed finish.

Distinguish manufacturer guidance, conservative candidate settings and physically qualified cutting parameters.

Recover the previous research into the 3.175 mm single-flute upcut cutter and initial strut machining.

Treat historical cutting parameters as starting proposals, not approved production settings.

## 14. FreeCAD CAM integration

Use Maryport Baseboards as the primary reference for CNC manufacturing.

Support the complete workflow:

```text
Engineering requirements
        ↓
Native parametric CAD
        ↓
Manufacturing feature inventory
        ↓
Stock and workholding
        ↓
CAM operations
        ↓
Postprocessed G-code
        ↓
Independent validation and simulation
        ↓
Operator approval
        ↓
Supervised machining
        ↓
Physical inspection
```

Establish and validate a FreeCAD CAM postprocessor appropriate for the installed FluidNC version.

Support:

- Internal and external profile machining.
- Boring and drilling.
- Pocketing.
- Dogbones and internal corner relief.
- Holding tabs.
- Multiple depth passes.
- Finishing passes.
- Stock nesting.
- Tool changes.
- Work coordinate systems.
- Safe retraction.
- Fixture-hole machining.
- Operator-controlled pauses.
- Separate stock jobs.

The workflow must support machining fixture holes first, stopping safely for screw-down, then continuing through a verified subsequent job or supported pause sequence.

Verify the controller's actual behaviour at every stop and tool-change boundary.

Do not assume a generic GRBL-compatible postprocessor guarantees FluidNC compatibility.

## 15. CAM simulation and G-code verification

Investigate suitable existing simulation tools and their Linux compatibility.

Evaluate FreeCAD's CAM simulation, suitable independent G-code interpreters and stock-removal simulation tools.

Select tools based on demonstrated capabilities rather than marketing descriptions.

Establish checks for:

- Machine travel.
- Units and coordinate systems.
- Absolute and incremental motion.
- Tool diameter and cutting depth.
- Safe Z clearance.
- Stock boundaries.
- Fixture and screw collisions.
- Rapid moves through material.
- Missing machining operations.
- Remaining holding tabs.
- Incorrect operation ordering.
- Tool-change handling.
- Unsupported controller commands.
- Unintended spindle activation.
- Safe job termination.
- Material removal against intended final geometry.

Inspect actual saved CAM operations and actual postprocessed G-code.

A successful toolpath generation, screenshot or process exit is not sufficient evidence.

Where a simulator cannot establish a required property, record the limitation and block manufacturing release until an appropriate alternative check is available.

## 16. Engineering regression testing

Adapt the proven regression approaches from my existing repositories.

The regression suite shall include:

| Category | Verification |
|---|---|
| Source integrity | Inventory, revisions, SHA-256 hashes and provenance |
| Requirements | Traceability and preservation |
| CAD | Native reopen, recompute, dimensions and geometry |
| Assembly | Interfaces, alignment and motion |
| Print manufacture | Mesh integrity, actual build items and sliced output |
| DXF/SVG | Correct geometry, scale, closed contours and feature inventory |
| Controller | Configuration compatibility and unintended changes |
| CAM | Operation coverage, sequencing and tool assignments |
| G-code | Interpreted motion and controller compatibility |
| Simulation | Stock removal, collision and workholding evidence |
| Calibration | Measurement integrity and qualification status |
| Documentation | Links, references and consistency |
| Environment | Local setup and reproducible CI |
| Regression integrity | Detection of deliberate engineering defects |

Apply the central Maryport lesson:

**A feature can exist in the native CAD model and still be completely absent from the manufacturing operation.**

Trace critical features through:

```text
Requirement → CAD feature → export → CAM operation
→ G-code → simulated result → physical inspection
```

Do not check only file existence, object names or metadata.

Use actual geometry, tool motion and manufacturing evidence.

## 17. Deliberate negative testing

Create permanent regression cases demonstrating that the checks detect realistic failures.

Include deliberate alterations such as:

- Missing fixing bores.
- An infilled perimeter opening.
- A missing holding tab.
- A shifted mating feature.
- An incorrectly scaled DXF.
- A missing printable component.
- A duplicate or conflicting controller pin assignment.
- An unintended homing-direction change.
- An incorrect cutter diameter.
- A toolpath outside the qualified envelope.
- A rapid move below the safe clearance plane.
- A toolpath crossing a fixture screw.
- A missing screw-down pause or required job boundary.
- Incorrect final cutting depth.
- An unsupported G-code command.
- Missing mandatory simulation evidence.
- A failed physical trial incorrectly labelled as passed.
- A weakened verifier or silently modified baseline.

Run deliberate defects against disposable copies only.

Require the intended verifier to reject each defect for the correct reason.

Do not count failure caused by an unrelated error as successful defect detection.

## 18. Regression execution and evidence

Provide a simple command-line interface, following the successful BR-Wagons approach.

Suggested commands:

```bash
python -m lowrider4 doctor
python -m lowrider4 status
python -m lowrider4 regression
python -m lowrider4 regression --affected
python -m lowrider4 regression --all
python -m lowrider4 validate-config
python -m lowrider4 validate-job
python -m lowrider4 simulation
python -m lowrider4 release-check
```

Implement only commands with meaningful, tested functionality.

Reports shall record:

- Exact Git commit and tree.
- Source artefact hashes.
- Runtime and tool versions.
- Test scope.
- Applicable requirements.
- Individual results.
- Logs and evidence locations.
- Outstanding limitations.
- Physical qualification status.

Use the result states:

- PASS
- FAIL
- BLOCKED
- NOT RUN
- NOT APPLICABLE

Mandatory checks must fail closed.

Zero discovered tests, missing evidence, skipped mandatory checks and stale reports must not produce a successful release decision.

## 19. Machine safety

Maintain a proportionate machine hazard register.

Cover electrical safety, emergency stopping, unexpected restart, dust extraction, fire, cutter breakage, entanglement, crushing, workpiece movement, unsupported gantry descent and folding-table instability.

Distinguish software controls from physical safety measures.

A WebUI button, software feed hold or controller macro must not be represented as an independently verified emergency-stop system.

Any modification involving UK mains wiring, router switching, relays or protective earthing requires appropriate competent-person assessment.

All automated validation shall operate offline by default. CI shall never connect to, energise or move the physical machine.

Physical commissioning and machining remain supervised owner activities.

## 20. GitHub governance

Apply the successful practices from my existing engineering repositories:

- Protected main branch.
- Feature branches.
- Pull requests.
- Required regression status checks.
- CODEOWNERS.
- Owner approval for engineering baseline and release changes.
- No agent self-approval.
- No force pushes.
- No bypass of branch protection.
- No automatic merging.
- Independent review where available.

Verify the actual repository protection settings rather than assuming they exist.

Use proportionate change levels:

**Level 1 — Routine:** Documentation and non-behavioural maintenance.

**Level 2 — Engineering:** CAD, CAM, calibration, tooling or software behaviour changes.

**Level 3 — Safety and release:** Controller safety-critical configuration, machine qualification, approved baselines and manufacturing release.

Level 3 requires explicit owner acceptance.

Do not import TrackTemplate's full phase-governance structure where a simpler project state and verification record suffice.

## 21. Manufacturing capability interface

Develop a machine-readable capability manifest for future integration with my other repositories.

It should eventually communicate:

- Qualified machine working envelope.
- Approved material types and thickness ranges.
- Available cutters.
- Qualified cutting parameters.
- Workholding constraints.
- Supported machining operations.
- Postprocessor identity.
- Controller compatibility.
- Machine configuration revision.
- Calibration and qualification status.

This will allow projects such as Maryport Baseboards to validate their CNC jobs against the actual machine before manufacturing.

Keep the interface versioned and independent of private controller credentials.

Do not modify or automatically integrate other repositories during the initial bootstrap.

## 22. Development roadmap

Use a practical staged approach.

**Stage 0 — Repository bootstrap**

Environment, repository, skills, upstream references, CI, machine inventory and initial regression infrastructure.

**Stage 1 — As-built baseline**

Mechanical and electrical inventory, photographs, configuration backups, open engineering issues and actual machine dimensions.

**Stage 2 — Commissioning**

Homing, calibration, squareness, levelling, tramming and repeatability.

**Stage 3 — First qualified cuts**

Reference coupons, dimensional measurements, permanent gantry struts where still required and initial tooling qualification.

**Stage 4 — CAM qualification**

FreeCAD CAM integration, postprocessor validation, independent simulation and representative test jobs.

**Stage 5 — Production readiness**

Qualified machining workflow and capability manifest suitable for Maryport Baseboards and other woodworking projects.

**Stage 6 — Improvement programme**

Folding trolley, dust extraction, cable management, community modifications, maintenance and controlled process optimisation.

Review the actual machine state and revise the order where justified. Avoid repeating completed physical work where suitable evidence already exists.

## 23. README and operator documentation

Create a professional, visually informative README.

Use actual photographs of my LowRider where available.

Provide:

- Project purpose.
- Machine specifications.
- Build progress.
- Subsystem status.
- Current calibration status.
- Qualified tooling.
- Outstanding engineering issues.
- Repository navigation.
- Local setup instructions.
- Regression commands.
- Next engineering task.

Develop concise operator procedures for machine setup, homing, probing, workholding, job preparation, tool changes, shutdown and maintenance.

Use photographs, drawings and diagrams where they materially improve understanding.

## 24. Initial delivery and acceptance

For the initial task, complete the repository bootstrap rather than attempting to finish the entire machine programme.

Deliver:

- Repository and local PyCharm project.
- Working interpreter and virtual environment.
- Existing repository reuse assessment.
- Initial specialist skills.
- Initial requirement register.
- Machine and subsystem inventory.
- Project state and development roadmap.
- Upstream and community reference register.
- Working regression infrastructure.
- Deliberate negative tests.
- GitHub Actions.
- README.
- GitHub governance verification.
- Initial reviewable pull request.

Run the actual available tests before submission.

Perform a complete diff review against the requirements of this prompt. Ensure no requirement has silently disappeared.

Report the exact commit, changes, tests, failures, blockers and decisions requiring owner input.

Do not claim that the machine is commissioned, safe for operation or qualified for production merely because the repository bootstrap passes.

The overriding objective is to establish a practical, dependable CNC engineering repository that improves with every machining job, physical trial and development iteration.

Build upon what we have already learnt. Do not start from scratch unnecessarily.
