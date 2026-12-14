# Torsion-box table

The table has its own source history and qualification. The recovered V1 and R04 labels belong to table files and cut drawings. Their relationship to the machine's R01 inventory requires current inspection.

## Development cut list

The [interlocking table and 4040 leg study](development/interlocking-4040/README.md) adds upper and lower plywood perimeter braces. Each brace has eight fingers along each long rail and five along each end rail. The end rails now span 1,040 mm including their corner fingers. All eight webs have rebates for the braces.

[View the 14-part cut list](development/interlocking-4040/README.md#development-cut-list) · [Download CSV](development/interlocking-4040/cut-list.csv) · [Open FreeCAD assembly](development/interlocking-4040/interlocking-4040.FCStd)

The historical R04 order below remains the record of the original profiles. Its rail drawings, web drawings, samples and nest do not cover these new joints.

## Recovered source set

| Asset | Evidence inspected | SHA-256 |
| --- | --- | --- |
| `CNC table.FCStd` | Native FreeCAD document. Parameter set records 1,142 × 1,563 mm nominal table size and an 800 × 1,200 mm design cutting area. | `a40fa3e49202a869c1593ed731453402d808ffbc10bf64294b69c4618c64cafe` |
| `CNC tablev2.FCStd` | Native FreeCAD document. Same nominal table size and a 700 × 1,500 mm design cutting area. | `d1edfb698108ea67ef5a03207180ffcc10ff2890d074742ed4ce35af23f40b7f` |
| `LR4tableV1.FCStd` | Native FreeCAD document containing a parametric X beam and a parameter set with 1,042 × 1,863 mm offset dimensions and 12 mm material. | `7f2d3091532ffec68dafdeff0df3f78e7dd167b707b7510e39df803426d53110` |
| `LowRider_V4_R04_Individual_Cut_Files.zip` | Separate derived cut pack. It contains PDF instructions, SVGs and DXFs. The PDF calls for 18 mm MDF with interlocking rails and webs, fixing bores and joint samples. | `c0b18db910bc49b83f252e84089ddb70ba3f18af6c817afa4ee4ae2da713fe08` |
| `Torsion Box Parametric v16.f3d` | Historical Fusion native source. The link between this file and the LowRider designs is unverified. | `68685581869d87ebdbfa404f46871dca62ee899cd6b40fd41b5ee93f83679f54` |

On the bootstrap workstation, the five originals have byte-identical private copies in `.local/evidence/table/historical/`. FreeCAD archive inspection identified saved parameters. Source lineage, assembly completeness, geometry correspondence with the R04 pack and physical acceptance remain open.

The three FreeCAD models passed a read-only native reopen and recompute in FreeCAD 1.1.4 build 45039 with OCCT 7.8.1. The native results were four, three and one valid single-solid bodies respectively, in the order above. The R04 ZIP passed archive integrity. These checks establish readability and basic solid validity. The native runtime log is in `.local/evidence/table/native-reopen.log` on the bootstrap workstation.

### Native CAD measurement check

Recomputed disposable copies in the same FreeCAD and OCCT versions and measured the resulting solids. Part extents below are shown as length × section height × thickness in millimetres.

| File | Measured geometry | Static contact check |
| --- | --- | --- |
| `CNC table.FCStd` | 1,563 × 120 × 12 and 1,142 × 120 × 12 frame members. 1,563 × 75 × 12 rail support. | The linked frame pair and both support-to-frame contacts had zero minimum separation and zero shared volume at the displayed precision of 0.000001 mm and mm³ respectively. |
| `CNC tablev2.FCStd` | The same frame-member sizes. | The linked frame pair had zero minimum separation and zero shared volume at the same precision. |
| `LR4tableV1.FCStd` | One 1,042 × 200 × 12 X beam. | Only one solid was available for measurement. |

The older sources also contain solids representing planned cutting areas. Those were excluded from the fit check. The earlier models and the R04 pack give different dimensions and section sizes. The static checks cover only the saved CAD solids. The complete assembly and installed table still need confirmation.

## Historical R04 cut list

From page 1 of `LowRider_V4_R04_Cut_Order.pdf` in the recovered ZIP. The order specified 18 mm MDF with 12 production parts and four fit samples. The dimensions are finished extents of the individual design parts.

| File | Part | Finished extent (mm) | Quantity |
| --- | --- | --- | ---: |
| R04-01 | Long side rail | 1,863 × 90 | 2 |
| R04-02 | Short end rail | 1,004 × 90 | 2 |
| R04-03 | Y web | 1,862 × 90 | 2 |
| R04-04 | X web | 1,039 × 90 | 6 |
| R04-05 | Half-lap sample | 100 × 90 | 2 |
| R04-06 | Tab sample | 117.5 × 90 | 1 |
| R04-07 | Socket sample | 100 × 90 | 1 |

The archive has seven individual SVG/DXF profiles and two alternate rail DXFs for home drilling. The PDF's 2,132 × 858 mm compact nest is a quote-stage value. The owner reported using 24 mm OSB for the top and discussed a glued and screwed core and temporary L-girder legs. The reviewed order records show design preparation. Supplier fulfilment and the relationship to the installed table remain open. The 1,042 mm V1 CAD offset and approximate 1,040 mm board dimension in the brief have different sources.

See the [digital R04 fit and measurement check](r04-fit-check.md) for actual drawing measurements, nominal joint fit, and the checks that still need physical evidence.

## Review and physical assessment

1. Identify the installed table, spoilboard, rail supports and temporary legs. Record measured dimensions, support points, flatness and rail geometry.
2. Link the accepted native revision and stock layout to the recovered cut list and assembly notes. Confirm the feature trace through CAM and the first-fit pieces before relying on the pack.
3. Use same-stock samples to inspect half-lap, tab and socket fit. Compare the production material and fastening arrangement with the accepted design before release.
4. If folding support proceeds to design, assess loaded centre of gravity, restraint, positive locks, castor capacity, floor conditions and stability during transition, use and storage. Account for the machine, tools, cables and extractor hose. Keep a tilt or transport trial blocked until the structure and supervised method have owner acceptance.
5. Record rail alignment and reference geometry before and after any approved moves. Recheck calibration from the accepted limits before releasing work.
