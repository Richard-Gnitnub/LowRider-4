# LowRider 4 repository instructions

- Work to the [R01 requirements](requirements/r01.toml) and [project state](PROJECT_STATE.md). R02 remains exploratory until the owner makes a design decision.
- Record engineering values in millimetres and use UK English. Use editable native engineering sources and distinguish installed, historical, proposed and qualified records.
- Keep accepted revisions and evidence traceable. Verify required features through native CAD, export, saved CAM, actual postprocessed motion, independent simulation and physical inspection as applicable.
- Keep raw supplier records, controller backups, network details and unpublished evidence out of public history. Store private working files in ignored `.local/` or the owner's private archive.
- Validate offline. CI must never connect to physical hardware. Firmware changes, uploads, router operation and machine movement require explicit owner authorisation and supervised procedures.
- All changes go through PRs. Level 1 covers routine documentation and maintenance. Level 2 covers engineering design, calibration, tooling and software behaviour. Level 3 covers safety-critical configuration, baseline acceptance and release and requires explicit owner approval. Never self-approve, force-push, bypass branch protection or auto-merge.
- Use `.venv/bin/python` for project checks. Use the separate FreeCAD host for CAD. Run the offline regression and review exact changed artefacts. Test deliberate defects on disposable copies and retain the intended rejection reason.

| Work | Read first |
| --- | --- |
| Context, handoff, IDE, task automation and technical writing | [Workflow](.agents/skills/lr4-workflow/SKILL.md) |
| Branches, worktrees, commits, pull requests and synchronisation | [Git Scope](.agents/skills/git-scope/SKILL.md) |
| Machine inventory, FluidNC, maintenance and drift | [Machine configuration](.agents/skills/lr4-machine-configuration/SKILL.md) |
| Mechanical, table, FreeCAD, geometry and printing | [Mechanical design](.agents/skills/lr4-mechanical-design/SKILL.md) |
| Tooling, CAM, G-code, fixtures and simulation | [CAM](.agents/skills/lr4-cam/SKILL.md) |
| Calibration, supervised trials and physical inspection | [Commissioning](.agents/skills/lr4-commissioning/SKILL.md) |
| Python, debugging, regression, change review and release evidence | [Regression](.agents/skills/lr4-regression/SKILL.md) |
| Hazards, credentials, publication and safety-critical decisions | [Safety review](.agents/skills/lr4-safety-review/SKILL.md) |
