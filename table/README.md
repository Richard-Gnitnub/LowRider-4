# Torsion-box table

The table has its own source history and qualification. The recovered V1 and R04 labels belong to table files and cut drawings. Their relationship to the machine's R01 inventory requires current inspection.

## Recovered source set

| Asset | Evidence inspected | SHA-256 |
| --- | --- | --- |
| `CNC table.FCStd` | Native FreeCAD document. Parameter set records 1,142 × 1,563 mm nominal table size and an 800 × 1,200 mm design cutting area. | `a40fa3e49202a869c1593ed731453402d808ffbc10bf64294b69c4618c64cafe` |
| `CNC tablev2.FCStd` | Native FreeCAD document. Same nominal table size and a 700 × 1,500 mm design cutting area. | `d1edfb698108ea67ef5a03207180ffcc10ff2890d074742ed4ce35af23f40b7f` |
| `LR4tableV1.FCStd` | Native FreeCAD document containing a parametric X beam and a parameter set with 1,042 × 1,863 mm offset dimensions and 12 mm material. | `7f2d3091532ffec68dafdeff0df3f78e7dd167b707b7510e39df803426d53110` |
| `LowRider_V4_R04_Individual_Cut_Files.zip` | Separate derived cut pack. It contains PDF instructions, SVGs and DXFs. The PDF calls for 18 mm MDF with interlocking rails and webs, fixing bores and joint samples. | `c0b18db910bc49b83f252e84089ddb70ba3f18af6c817afa4ee2da713fe08` |
| `Torsion Box Parametric v16.f3d` | Historical Fusion native source. The link between this file and the LowRider designs is unverified. | `68685581869d87ebdbfa404f46871dca62ee899cd6b40fd41b5ee93f83679f54` |

On the bootstrap workstation, the five originals have byte-identical private copies in `.local/evidence/table/historical/`. FreeCAD archive inspection identified saved parameters. Source lineage, assembly completeness, geometry correspondence with the R04 pack and physical acceptance remain open.

The three FreeCAD models passed a read-only native reopen and recompute in FreeCAD 1.1.4 build 45039 with OCCT 7.8.1. The native results were four, three and one valid single-solid bodies respectively, in the order above. The R04 ZIP passed archive integrity. These checks establish readability and basic solid validity. The native runtime log is in `.local/evidence/table/native-reopen.log` on the bootstrap workstation.

The R04 cut order specifies two 1,863 × 90 mm side rails, two 1,004 × 90 mm end rails, two 1,862 × 90 mm Y webs and six 1,039 × 90 mm X webs. It specifies separate joint samples. The owner discussion records a 24 mm OSB top, a glued and screwed core and temporary removable L-girder legs as design history. Confirm which components, stock and supports are actually present before using these values. The 1,042 mm V1 CAD value and approximate 1,040 mm board dimension in the brief refer to different evidence and should not be reconciled by rounding.

## Review and physical assessment

1. Identify the installed table, spoilboard, rail supports and temporary legs. Record measured dimensions, support points, flatness and rail geometry.
2. Recover the accepted native revision, stock layout, cut list and assembly instructions. Trace the R04 mortises, web reliefs and corner bores through the model and each derived file before relying on the pack.
3. Use same-stock samples to inspect half-lap, tab and socket fit. Compare the production material and fastening arrangement with the accepted design before release.
4. If folding support proceeds to design, assess loaded centre of gravity, restraint, positive locks, castor capacity, floor conditions and stability during transition, use and storage. Account for the machine, tools, cables and extractor hose. Keep a tilt or transport trial blocked until the structure and supervised method have owner acceptance.
5. Record rail alignment and reference geometry before and after any approved moves. Recheck calibration from the accepted limits before releasing work.
