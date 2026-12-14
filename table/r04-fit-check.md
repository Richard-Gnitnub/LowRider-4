# R04 table core fit and measurement check

Checked 14 December 2026. **PASS** for drawing dimensions and nominal digital fit of the historical R04 core. **BLOCKED** for physical fit and R01 as-built acceptance. The checked [R04 cut pack](README.md#historical-r04-cut-list) is a separate historical design record.

## Source and measurement results

The source ZIP SHA-256 is `c0b18db910bc49b83f252e84089ddb70ba3f18af6c817afa4ee4ae2da713fe08`. The outer contour dimensions below were measured from the DXFs and checked against the SVGs and page 1 of the cut order.

| Part | Measured extent (mm) | Checked features | Quantity |
| --- | --- | --- | ---: |
| 01 Long side rail | 1,863 × 90 | 6 mortises and 4 Ø4.5 bores | 2 |
| 02 Short end rail | 1,004 × 90 | 2 mortises and 4 Ø4.5 bores | 2 |
| 03 Y web | 1,862 × 90 | 6 half-lap slots and 2 end tabs | 2 |
| 04 X web | 1,039 × 90 | 2 half-lap slots and 2 end tabs | 6 |
| 05 Half-lap sample | 100 × 90 | 1 half-lap slot | 2 |
| 06 Tab sample | 117.5 × 90 | 1 end tab | 1 |
| 07 Socket sample | 100 × 90 | 1 mortise | 1 |

All seven DXFs specify millimetres and have closed polylines. Their SVG partners declare millimetres and use the same viewBox extents. Reflecting SVG Y about the 90 mm drawing height aligned the actual outlines and internal features with the DXF geometry. The two home-drill rail DXFs retain every polyline in their standard counterparts and omit exactly four bore circles each.

## Nominal fit

| Interface | Checked result |
| --- | --- |
| Core dimensions and layout | 1,040 × 1,863 × 90 mm for the 12-piece, 18 mm MDF core. Opposing inside faces span 1,004 × 1,827 mm. The nominal outer-plan diagonal is 2,133.63 mm. The fitted web centre lines match the rail mortise stations and corresponding web notch centres. |
| Opposed half-laps | Each slot measures 18.4 mm between straight walls and reaches 45.2 mm at its straight root. Nominal 18 mm stock leaves 0.4 mm total lateral clearance. Opposed depths on 90 mm webs leave 0.4 mm at the roots. The model includes R3.3 semicircular reliefs. |
| Tab and mortise | The tab projects 17.5 mm and is 40.0 mm high. Its mating straight walls and ends measure 18.4 × 40.4 mm. Centring an 18 × 40 mm tab leaves 0.2 mm on each side and at each end, with 0.5 mm recess at the outside of an 18 mm rail. The model includes the actual tab and mortise root reliefs. |
| Corner fixing | The companion R04 design note in *Design folding trolley table* specifies four 35 × 35 × 90 mm timber cleats, separate from the CNC pieces. In the nominal butt-joint layout, the recorded Ø4.5 bore axes pass through the cleat plan centres, 17.5 mm from either side. Long rail axes are at Z 20 and 70 mm. End rail axes are at Z 35 and 55 mm, with a minimum 15 mm vertical stagger. Confirm actual cleats, attachment and the selected fastener geometry. |

Eight webs meet the perimeter at 16 tab-and-mortise joints. The two Y webs and six X webs form 12 half-lap crossings. The core had zero solid overlap across all 66 part pairs at final placement. The opposed half-lap and tab/socket coupon pairs each also had zero solid overlap. The tab shoulders contact the socket face as intended.

## Method and limits

- Read the ZIP without altering the originals. Used ezdxf 1.4.5 to read model-space units, polyline closure, extents and DXF bulges. Used SVG path data and Shapely 2.2.0 to compare the same curves by layer and type. Sampled arc angles at no more than 1° intervals and compared matched contours within 0.001 mm. At R3.3 this angular interval has a maximum chord deviation below 0.00013 mm. Circle centres and radii were compared directly. These numerical checks do not set a manufacturing tolerance.
- In FreeCAD 1.1.4 build 45039 and OCCT 7.8.1, rebuilt exact lines, circular arcs and hole faces from DXF data, then extruded each profile by 18 mm. Placed the side rails at X 0–18 and 1,022–1,040 mm and end rails at Y 0–18 and 1,845–1,863 mm. Centred webs over the mating mortises with the X and Y half-laps opposed. Each solid was valid. Boolean common volume was checked against 0.000001 mm³. Two negative controls with 0.5 mm lateral shifts produced 231.75 mm³ of half-lap overlap and 199.74 mm³ of tab/socket overlap.
- Final-position geometry covers this archived core and the two fit-sample pairs. Assembly order, continuous insertion paths, glue fit, fastener engagement, CAM compensation, cut accuracy, skins, supports, stiffness and installed machine travel remain open.

For the physical check, record batch thickness and cut dimensions of the same-stock half-lap and tab/socket samples, seating and flushness, and any binding or gap. Measure the fitted table, both diagonals and rail datums against the [R01 as-built checklist](../baselines/as-built-checklist.md). Keep the nominal dimensions separate from observed readings.
