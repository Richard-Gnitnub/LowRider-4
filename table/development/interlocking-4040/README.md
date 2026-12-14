# Interlocking table and 4040 leg study

This candidate adapts the historical R04 torsion-box core. R01 remains the as-built record. The owner selected 4040 leg material for development. The model uses a nominal 40 × 40 mm aluminium extrusion envelope. Select the actual section and confirm its outer size, corner shape and T-slot geometry before finalising hardware. [Example 40-series profiles and section drawings](https://ro.misumi-ec.com/files/images/products/docs/framingsupport.pdf#page=63).

[Open the FreeCAD study](interlocking-4040.FCStd). The model includes the 12 core parts, four locating collars and four nominal square fit gauges. The gauge solids show the collar opening and part of the leg envelope. Leg cut length, feet, bearing seats, structural bracing and positive retention remain open.

## Rails and screw preparation

Dimensions are in millimetres. The nominal core still measures X 1,040 × Y 1,863 × Z 90 with 18 mm stock. R04 web profiles, rail mortise positions and internal grid spacing carry forward. The end rails now extend across the full X width.

| Feature | Candidate geometry |
| --- | --- |
| Long side rails, two | 1,863 × 90 × 18 finished extent. Each end carries the middle finger from Z 33.75 to 56.25. Upper and lower shoulders sit 18.2 in from the end. |
| Short end rails, two | 1,040 × 90 × 18 finished extent. The upper and lower fingers fit around the side rail's middle finger. The middle recess runs from Z 33.55 to 56.45 and is 18.2 deep. |
| Finger relief | R3.3 relief at the internal roots. 0.2 nominal at each opposing shoulder or finger face. Verify same-stock seating and the actual cutter before deriving a cutting file. |
| Direct corner fixing | Four face-normal Ø3.5 clearance bores, one at each end-rail corner, with Ø6.2, 90° head seats. Axes are 9 from the outside side face and at Z 16.875. Each axis meets a Ø2 pilot in the side rail, 14 deep to the 118° drill tip. |
| Collar mounts | Four open 72-high collars, each with a 40.2 nominal opening, six Ø3.2 wing clearances and four Ø6.2 extrusion-bolt clearances. Wing axes are 61 from the rail inner corner and at Z 14, 32 and 50. Each has a coaxial Ø2 rail-face pilot, 9 deep to the 118° drill tip. The 4040 bolt-clearance heights are 20 and 50. |

The profile and screw layout adapt Maryport R12's B11/V16 middle-finger corner, B12 face clearance and receiving pilot, and the shallow 72 mm collar trial. The original Maryport models and older R04 cut files remain separate engineering records. This candidate uses its own 18 mm rail geometry and omits the old timber corner cleats. The direct corner screw is a nominal 3 × 30 trial geometry. The collar pilots use the Maryport 3 × 15 trial arrangement. Confirm the actual screw, head, material, engagement and pilot fit with supplier data and a sample.

The corner pilots enter from the ends of the long rails. The collar pilots enter from the inner rail faces. Keep them as separate setups and depth-controlled operations when preparing any later CAM. Test how accurately the finger roots and coaxial pilots can be made on a small same-stock corner sample.

## CAD checks and open physical work

In FreeCAD 1.1.4 and OCCT 7.8.1, all 20 solids were valid on reopen. All 190 body pairs had zero solid overlap within 0.00001 mm³. The 12-piece core retained the 1,040 × 1,863 × 90 envelope. Rail insertion was checked at eight stations per rail, with the webs in place, long rails installed before end rails, and collars and skins clear of that operation. All 28 direct or collar fixing paths were clear. The collar check included an Ø8 × 35 driver envelope. Deliberately shifting one end inward by 0.5 and one full-height 4040 gauge sideways by 0.2 produced 325.953 and 281.962 mm³ of overlap respectively.

Physical fit remains open. Record cut thickness, finger clearance, collar fit on the selected extrusion and pilot engagement in the chosen stock. Verify the corner and collar joints on a sample before assembling a full table. Design the load path from the table to positive leg bearings, braces and retention before any loaded trial. The 1,863 mm rail also needs a verified supplier or machining setup against the measured R01 working envelope. [R01 evidence checklist](../../../baselines/as-built-checklist.md), [HSE machinery safety](https://www.hse.gov.uk/work-equipment-machinery/introduction.htm).

## Rebuild

The rail and collar geometry is editable in the FreeCAD Python sources. The saved native assembly contains separate solid parts. The builder reuses the two unchanged web profiles from the owner's recovered R04 archive, checks its SHA-256, and repeats the fit checks after saving and reopening the model. Use the project root as the working directory.

```bash
flatpak run --unshare=network --command=sh org.freecad.FreeCAD -c \
  'LD_LIBRARY_PATH=/app/freecad/lib PYTHONPATH=/app/freecad/lib PYTHONDONTWRITEBYTECODE=1 python3 "$@"' \
  sh "$PWD/table/development/interlocking-4040/build_study.py" \
  --output "$PWD/.local/table-study/interlocking-4040.FCStd"
```

Use `--archive` if the unchanged historical ZIP is elsewhere.
