# Linux CAM tool evaluation

Checked 14 December 2026 on Linux Mint 22.3. The bootstrap candidate chain uses FreeCAD CAM for native operation checking, a separate G-code interpretation and stock-removal candidate, and an explicit fixture-clearance check. Qualification requires an R01 job and its actual controller records.

| Candidate | What was checked | Decision and limits |
| --- | --- | --- |
| FreeCAD CAM 1.1.4, revision 45039 | Flathub `org.freecad.FreeCAD` commit `b7e0947f142c4e263d2cf950a7decb5a96f7243b0bf5adc9fda60d8e8d1eb811`, bundled Python 3.13.16. The installed CAM workbench includes the two simulator modules and GRBL posts. Bundled legacy post tests passed 10 of 10. Refactored post tests passed 11 of 11 with migration notices for the older fixture. | Use FreeCAD for inspecting saved CAM operations and its simulator for CAM review. The two post suites exercise FreeCAD behaviour. They leave independent interpretation of the exact emitted R01 file and local simulator behaviour `NOT RUN`. Keep the Flatpak Python environment separate from the repository virtual environment. [FreeCAD release](https://github.com/FreeCAD/FreeCAD/releases/tag/1.1.4). |
| LR4 Sandbox by Jason Yeager, `ceaee06826738b73b3ac195a2f5652a2a3fc5939` | After locked dependency setup, offline Node tests on the upstream fixtures passed. Playback and stock removal passed 78 of 78 checks, sampled-motion carving passed 21 of 21 and FluidNC output parsing passed 18 of 18. Fixture assertions cover units switching, pauses, bore and perimeter cuts, retained tabs, sampled moves and rapid travel through stock. | Candidate for independent interpretation and stock comparison of posted files. The observed checks use the upstream fixtures. Run an exact R01 FreeCAD file with explicit stock, tools and datum. The tested height-map stock model requires independent fixture and machine body collision checks. The output-parser check did not boot the sandbox firmware. Compare firmware mode with the installed version and keep physical stop and restart verification separate. [Pinned source and upstream licence](https://github.com/jeyeager65/lr4-sandbox/tree/ceaee06826738b73b3ac195a2f5652a2a3fc5939). |
| CAMotics 1.2.0 release | Unpacked the upstream amd64 package in a temporary directory. The package contains a CAMotics UI, `camsim` and `gcodetool`. Runtime dependency inspection found missing V8 3.14, OpenSSL 1.1, Qt5 OpenGL and Qt5 WebSockets libraries on this workstation. | Exclude this package from the current workstation baseline. A compatible maintained build remains a candidate for 3-axis stock comparison. Fixture collisions and FluidNC semantics need separate evidence. [Upstream project](https://github.com/CauldronDevelopmentLLC/CAMotics), [Linux package release](https://github.com/CauldronDevelopmentLLC/CAMotics/releases/tag/1.2.0-release). |
| LinuxCNC `rs274` | Official standalone interpreter interface reviewed. No `rs274` executable was found on the workstation. | Candidate independent parser for its overlapping RS274 subset. Controller-specific semantics, stock removal and machine collision checks need other evidence. No LinuxCNC controller deployment planned. [LinuxCNC rs274 manual](https://linuxcnc.org/docs/stable/html/man/man1/rs274.1.html). |
| MillMage | Current vendor docs list Windows and macOS installation. | Excluded from the initial Linux workflow. [MillMage installation](https://docs.millmagesoftware.com/latest/GetStarted/InstallMillMage/). |

## Postprocessor qualification

Start with the installed upstream FreeCAD `grbl_post.py` for a deliberately restricted, single-tool job and compare against the pinned sandbox FluidNC post. Use separate job files where stock, fixtures or tools change during initial qualification. Record all options and deliberate exclusions. The installed FreeCAD GRBL post defaults to commenting out `M6`. A manual operator tool change requires its own checked boundary even when `M6` is omitted. Review every emitted `M3`, `M4`, `M5`, optional pause, tool selection, WCS, probe move, cutter compensation and end block against the actual machine and sender.

| Installed candidate | SHA-256 |
| --- | --- |
| `grbl_post.py` | `5ebb299f4f45bce9cbba1deefdf1076cd1683f2c4491fb6d8cf18852e9a5456d` |
| `refactored_grbl_post.py` | `41cdc388e0cd138f90a1aa041bf507cf2c6930e52c6ca709ef71bf3eb140f1ee` |

Run the two bundled host checks without using the repository Python interpreter.

```bash
flatpak run --command=freecadcmd org.freecad.FreeCAD -t CAMTests.TestGrblPost
flatpak run --command=freecadcmd org.freecad.FreeCAD -t CAMTests.TestRefactoredGrblPost
```

To reproduce the sandbox trial, check out the pinned source in a disposable directory. Install its locked test dependencies with `npm ci --ignore-scripts --no-audit --no-fund` in `tests/`. Return to the repository root and run `node tests/test_gcode_play.js`, `node tests/test_motion_carve.js` and `node tests/test_fluidnc_sim.js`. The initial run used Node 22.23.2. Each test ran against the upstream fixture or generated input.

Before choosing a post and simulator for release, use the same saved FreeCAD job and posted bytes in the following comparisons.

1. Compare CAD feature geometry with actual CAM operation coverage and motion resulting from the post.
2. Supply the R01 datum, stock, tool geometry and workholding explicitly to independent interpretation. Reject ambiguous commands, unbounded offsets, unsupported modal changes and unexplained motion.
3. Compare the simulated stock and final feature dimensions to the intended geometry at adequate resolution. Verify rapid travel and swept tool and holder clearance through the complete operation sequence. Introduce deliberate missing features, undersized tabs, fixture collisions and incorrect boundary ordering in disposable copies. Require rejection for the intended reason.
4. Qualify the single-tool jobs and, later, tool changes and any operator pause on the installed firmware and sender with the owner. Record actual end, abort, interruption and restart observations. Until those records and the [job checks](README.md) are present, R01 manufacturing release remains `BLOCKED`.

No new postprocessor, interpreter or stock simulation engine is needed to establish these candidate checks.
