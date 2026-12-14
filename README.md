# LowRider 4

Engineering, commissioning and manufacturing records for a V1 Engineering LowRider 4 woodworking CNC router. Intended work includes model railway baseboards, furniture and workshop projects in sheet materials.

**Active scope: R01.** The repository bootstrap and as-built evidence capture are in progress. Manufacturing capability remains **blocked**. R02 is exploratory and awaits owner design decisions.

| Subsystem | Current evidence and next check |
| --- | --- |
| Gantry and motion | Build notes and historical dual Y / dual Z channels. Confirm installed struts, drive hardware, rail dimensions and usable XYZ travel. |
| Controller | Historical startup identifies Jackpot 3 with TMC2226 drivers and FluidNC 3.9.9. Confirm the current board, firmware, WebUI and configuration. |
| Router and tooling | Owner reported a DeWalt router. Verify the exact variant, collet and cutter against labels. No tooling or cutting parameters have been qualified. |
| Table and workholding | Historical native table designs and a separate R04 cut pack are recorded. Confirm the installed support, rail geometry, spoilboard and workholding. |
| Probing, extraction and safety | Historical work on the probe and dust hose. Confirm installed equipment, physical safeguards and inspection evidence. |
| Calibration and commissioning | No current accepted calibration or machining trial. See the commissioning record for gates and required measurements. |

## Engineering records

- [R01 inventory](baselines/README.md), [as-built checklist](baselines/as-built-checklist.md) and [machine-readable baseline](baselines/r01.toml)
- [Controller evidence](machine/controller.md), [hazard register](machine/hazards.md) and [table recovery](table/README.md)
- [Commissioning](commissioning/README.md), [operator procedure status](docs/operator.md), [tooling](tooling/README.md) and [materials](materials/README.md)
- [CAM verification](cam/README.md) and [manufacturing capability](manufacturing/capability.toml)
- [Project state](PROJECT_STATE.md), [original R01 brief](requirements/R01-master-brief.md), [requirements and verification](requirements/verification.md) and [reuse assessment](engineering/reuse-matrix.md)
- [Upstream and community references](references/register.md) and [candidate modifications](modifications/README.md)

## Local development

On Linux Mint, use CPython 3.12.3 with uv. PyCharm uses `.venv/bin/python`. FreeCAD runs in its separate Flatpak host.

```bash
scripts/setup.sh
.venv/bin/python -m lowrider4 status
.venv/bin/python -m lowrider4 regression --require-clean
.venv/bin/python -m lowrider4 release-check
```

Regression writes `reports/bootstrap.json`. The release check exits nonzero while machine qualification is blocked. See the [development and recovery guide](docs/development.md) for PyCharm and backup procedures.

The R01 as-built draft starts from recovered records. Use the checklist to capture the current assembly, controller and table before planning supervised commissioning.
