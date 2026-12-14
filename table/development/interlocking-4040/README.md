# Interlocking table and 4040 legs

**Development study.** This adapts the [historical R04 core](../../README.md#historical-r04-cut-list) to the Maryport baseboard joint pattern and the owner's choice of 4040 legs. R01 remains the as-built draft. Physical fit, strength and manufacturing release remain open.

[FreeCAD assembly](interlocking-4040.FCStd) · [Cut list CSV](cut-list.csv) · [Corner and collar detail](interlocking-4040-corner-study.png)

![The upper and lower braces engage open sockets in all four rails. Enlarged details show the web rebate and corner seat.](brace-assembly.png)

## Development cut list

The 14 sheet parts form a core measuring X 1,040 × Y 1,863 × Z 90 mm. Dimensions below are finished extents including fingers, before any allowance for stock preparation, hold-down or cutter access. The [CSV](cut-list.csv) identifies every part in the FreeCAD tree.

| Part | Qty | Material | Length × width × thickness (mm) | Features per part |
| --- | ---: | --- | --- | --- |
| Long side rail | 2 | MDF | 1,863 × 90 × 18 | Middle finger at both ends, 6 web mortises, 8 upper and 8 lower sockets, 2 corner pilots and 6 collar pilots |
| Short end rail | 2 | MDF | 1,040 × 90 × 18 | Upper and lower corner fingers at both ends, 2 web mortises, 5 upper and 5 lower sockets, 2 countersunk clearances and 6 collar pilots |
| Y web | 2 | MDF | 1,862 × 90 × 18 | 6 half-laps opening upwards, 2 end tongues and 4 brace rebates |
| X web | 6 | MDF | 1,039 × 90 × 18 | 2 half-laps opening downwards, 2 end tongues and 4 brace rebates |
| Upper perimeter brace | 1 | Trial plywood | 1,863 × 1,040 × 8 | One open frame, 24 mm band, 26 fingers and 4 solid corner seats |
| Lower perimeter brace | 1 | Trial plywood | 1,863 × 1,040 × 8 | One open frame, 48 mm band, 26 fingers and 4 relieved leg passages |

The end rails grew from 1,004 to 1,040 mm to interlock across the full width. The original rail and web profiles, timber corner cleats, samples and cutting layout belong to the historical R04 design. Each one-piece brace needs a whole blank at least as large as its finished extent. Verify supplier capacity or a suitable machining setup for the blanks and long parts. The installed [R01 working envelope](../../../baselines/as-built-checklist.md) awaits measurement.

The four 72 mm collars are separate fittings. Four nominal 40 × 40 mm aluminium extrusion gauges show the interfaces only. Leg cut lengths depend on working height, feet and retention. Skins, fixtures, fasteners and new fit samples are outside the sheet count.

## Perimeter braces and grid

The two rings tie the four vertical rails together above and below the grid. Both widen into integral corner gussets based on a 150 mm triangle measured from the inner corner. The upper gussets cover the leg ends. The lower gussets have 41.2 mm square open corner cut-outs with R3.3 internal relief. The 8 mm plywood thickness is a trial choice to retain the 90 mm core and give the 72 mm collar 2 mm of headroom.

Each horizontal finger passes through 18 mm of rail to finish flush. The 26 mm fingers fit 26.4 mm sockets with 0.2 mm nominal clearance per side. Sockets open at the top and bottom edges with R3.3 root relief. The flat seat is 8 mm deep, with **no allowance for extra thickness**. The brace shoulders meet the inside rail faces at nominal size. Check actual stock, seating, flatness and glue clearance before accepting these dimensions.

| Rail | Finger centres along the rail (mm from the outer end) | Joints per rail |
| --- | --- | ---: |
| Long side | 100, 266.143, 532.286, 798.429, 1,064.571, 1,330.714, 1,596.857, 1,763 | 8 above, 8 below |
| Short end | 100, 260, 520, 780, 940 | 5 above, 5 below |

The centres follow the Maryport straight-run spacing with one additional finger near each end for the gussets. The model uses exact seventh points on the long rails. The two braces give **52 finger joints** in total.

The eight vertical webs retain 16 separate tongues and 12 opposed half-lap crossings. Each end now has a 24.2 mm upper rebate and a 48.2 mm lower rebate, measured from the rail's inner face. Both rebates are 8.2 mm deep with R3.3 root relief. The internal grid spacing and the [R04 tongue and half-lap dimensions](../../r04-fit-check.md#nominal-fit) carry forward.

## Corners, collars and screw preparation

![The earlier trial shows the rail interlock, screw axis and 4040 collar with the surrounding braces omitted](interlocking-4040-corner-study.png)

The detail above shows the earlier collar position. In the braced model, Z is measured from the bottom of the rails. The lower brace occupies Z 0–8, the collars Z 8–80 and the upper brace Z 82–90. Both the collars and their rail pilots moved up 8 mm.

| Interface | Modelled dimensions in mm |
| --- | --- |
| Four rail corners | The long rail's middle finger spans Z 33.75–56.25. The end rail has upper and lower fingers and a middle recess spanning Z 33.55–56.45. Shoulder depth is 18.2 with R3.3 relief. |
| Four corner screws | End rail Ø3.5 clearance and Ø6.2, 90° head seat, 9 from the outside side face at Z 16.875. Each meets a Ø2 pilot entering the end of the long rail, 14 deep to the 118° tip. |
| 24 collar screws | Each wing has three Ø3.2 clearances, 61 from the inner corner at Z 22, 40 and 58. Coaxial Ø2 pilots enter the inside rail faces, 9 deep to the 118° tip. |
| Four 4040 collars | Nominal opening 40.2. Each collar has four Ø6.2 extrusion bolt clearances on two faces at Z 28 and 58. The centred gauge leaves 0.1 per side. |

The trial uses the Maryport R12 B11/V16 corner, B12 clearance and pilot pattern, and shallow collar. Nominal screws are 3 × 30 at the corners and 3 × 15 at the wings. Confirm head size, thread engagement and pilot fit on the chosen stock. End pilots and inside-face pilots need separate, depth-controlled setups. Confirm the extrusion section, slot hardware and real end contact area before selecting fixings.

## Digital fit and outstanding checks

FreeCAD 1.1.4 and OCCT 7.8.1 gave the following results after saving, closing and reopening the assembly.

- All 22 solids were valid. All 231 pairs had zero overlap within 0.00001 mm³. The 14 sheet parts matched the CSV quantities and finished extents.
- All 52 fingers, matching sockets and seats passed the geometry probes. A comparison against the earlier model found no web changes outside the 32 rebates and their reliefs.
- With the web grid in place, the study sampled eight insertion positions per rail, sides first. It sampled six per brace, with the lower brace approaching from below and the upper brace from above. The collars fit between those steps. The nominal gauges enter from below and meet solid upper seats across the full 40 × 40 mm square.
- All 28 fixing axes cleared a Ø0.9 probe. Collar access also cleared an Ø8 × 35 driver envelope. The probes check alignment. Actual screw engagement still needs a sample.
- A 0.5 mm shift of the upper brace along Y produced 282.327 mm³ of overlap with the left rail. A 0.5 mm inward shift of the near end rail and a 0.2 mm sideways gauge shift produced 325.953 and 281.962 mm³ of overlap respectively. Disposable copies with a missing finger, an infilled socket and the old 1,004 mm end-rail length each failed their specific check.

**Physical work remains open.** Confirm the joints with same-stock samples. Check rail straightness, diagonals and flushness. Review bending, racking, leg restraint, feet and load transfer with the selected 4040 profile and skins. The square gauges omit slots and hollow sections. The nominal fit establishes no stiffness or load rating. No CAM or production cutting files have been released.

## Verify or rebuild

Run from the project root with the [FreeCAD host](../../../docs/development.md#freecad-host). The editable Python sources construct the rails, grid, braces and collars without a private archive. The native file contains separate solids grouped by function.

```bash
study="$PWD/table/development/interlocking-4040"
flatpak run --unshare=network --command=sh org.freecad.FreeCAD -c \
  'LD_LIBRARY_PATH=/app/freecad/lib PYTHONPATH=/app/freecad/lib PYTHONDONTWRITEBYTECODE=1 python3 "$@"' \
  sh "$study/build_study.py" --verify "$study/interlocking-4040.FCStd"
```

To rebuild and compare the results before and after reopening, replace the final `--verify` option and its path with `--output "$PWD/.local/table-study/interlocking-4040.FCStd"`. The FreeCAD checks run separately from the R01 bootstrap regression.
