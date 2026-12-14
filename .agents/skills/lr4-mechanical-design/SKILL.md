---
name: lr4-mechanical-design
description: Develop editable mechanical, printable and table parts for LowRider 4. Use for FreeCAD object design, OCCT geometry, interfaces, motion, exports and assembly changes.
---

# Mechanical, table and print design

1. Select one mechanical interface or feature from the live project records. Identify the native source, revision, installed mating evidence, millimetre datums and applicable fit or travel limits. Copy retained native inputs to a revision-labelled working location.
2. Inspect the actual FreeCAD feature tree and dependencies. Use editable parameters with explicit units and stable semantic names. Create or change features in a bounded transaction. Recompute, save, close and reopen the working candidate to prove the native editing route.
3. Inspect the resulting solids, topology and dimensions. Compare the actual output with the interface contract. Check mating datums, stock and hardware access, assembly order, interference, full travel, maintenance access and the relevant loading assumptions. Examine intermediate results around booleans and other fragile features. Record a geometry defect before using a healing operation.
4. For the table, check the native assembly, skins and grid, stock sizes, cut list, fixing features, alignment and workholding. Inspect each SVG/DXF's units, contours and actual machining features. Folding or moving proposals need a stability, load path, centre of gravity, retention, positive-locking and castor assessment and a supervised physical trial.
5. For a printed part, compare exported mesh and build items to the native feature inventory. Inspect mesh integrity, slicing orientation and actual toolpaths at interfaces, bores, thin walls and support contact. Use a labelled first-fit specimen where it can isolate an uncertain fit. Record measured results separately from the CAD and slice results.
6. Choose the smallest reversible design that meets the verified interface. If removing complexity, check actual callers, feature dependencies and output before and after the change. Preserve old sources and evidence.
