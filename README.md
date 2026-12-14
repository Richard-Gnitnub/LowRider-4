# LowRider 4

Engineering, commissioning and manufacturing records for a V1 Engineering LowRider 4 woodworking CNC router. Intended work includes model railway baseboards, furniture and workshop projects in sheet materials.

**R01 is the active as-built draft.** Manufacturing capability remains blocked pending inspection and commissioning. R02 is in development.

![Exploded render of the R04 torsion-box table core reconstructed from the recovered cut profiles](table/r04-table-core.png)

*R04 table design reconstructed from the recovered MDF cut profiles. The installed table awaits inspection.*

## What's done and what's open

| Area | Done | Still open |
| --- | --- | --- |
| R01 baseline | Draft inventory, recovered source register and capture checklist. | Dated photos, field measurements and owner acceptance. |
| Table and workholding | Recovered FreeCAD models and R04 cut pack. Recorded the 12 MDF parts, four fit samples and [digital fit and measurement check](table/r04-fit-check.md). | Same-stock sample fit, plus confirmation of the installed table, corner cleats, supports, spoilboard and workholding. |
| Table development | Modelled the interlocking corners, 4040 collars and two perimeter braces. Checked all 52 brace fingers against the rail sockets. | Confirm sheet thickness, joint fit, leg hardware, stiffness and load capacity. |
| Gantry and motion | Recovered build notes, strut drawing and historical dual Y and dual Z channel records. | Fitted struts, drive and rail measurements, clearances and usable XYZ travel. |
| Controller | Historical startup logs identify Jackpot 3 TMC2226 and FluidNC 3.9.9. | Current board, driver and power supply labels, firmware and WebUI versions, active configuration and channel map. |
| Router, probe and extraction | Owner reported a DeWalt router. Recovered probe wiring and hose build notes. | Router and collet labels, touch-plate thickness, extraction route and physical safeguards. |
| Commissioning and manufacturing | Inspection and commissioning stages are documented. | Supervised motion, calibration, physical fit and reference cuts. Manufacturing qualification remains blocked. |

## Interlocking table and 4040 legs

The proposed frame keeps the 1,040 × 1,863 × 90 mm core. Both braces lock into the two long rails and two end rails. The cut list covers 12 MDF parts and two one-piece plywood braces.

[FreeCAD assembly](table/development/interlocking-4040/interlocking-4040.FCStd) · [Cut list CSV](table/development/interlocking-4040/cut-list.csv) · [Joint dimensions and fit checks](table/development/interlocking-4040/README.md)

![Exploded finger joint and screw path at the rail corner, alongside the two-wing collar around a nominal 4040 leg](table/development/interlocking-4040/interlocking-4040-corner-study.png)

*The corner detail shows the original collar trial with the braces omitted. In the revised assembly the collar sits on the lower brace, 8 mm above the rail bottom.*

![Exploded upper and lower perimeter braces with enlarged views of the side-rail finger joint and the assembled corner](table/development/interlocking-4040/brace-assembly.png)

## Engineering records

- [Printable R01 workshop sheet (A4 PDF)](baselines/r01-as-built-workshop-sheet.pdf)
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
