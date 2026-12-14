# R01 machine baseline

R01 is the active engineering record. Its as-built status is **BLOCKED** pending current evidence and owner acceptance. The [subsystem inventory](r01.toml) records what the recovered evidence says and what is still needed. Historical observations remain identifiable even when later inspections establish different values.

The October controller record is direct historical evidence for Jackpot3 TMC2226 and FluidNC 3.9.9. The owner reported an almost complete assembly, with hose attachment and initial strut machining still to do. The evidence reviewed provides no accepted current measurements, cut trials or safety inspection. Record the actual build state by revisiting the open points in the inventory.

## Evidence register

| ID | Source inspected | What it establishes |
| --- | --- | --- |
| E-R01-01 | Owner build notebook, checklist and experience notes | Historical probe wiring tasks, belt installation and rail-support work. Tick boxes describe the notebook at that point. |
| E-R01-02 | Owner build draft, *LowriderV4 first post* | LR4 assembled from a European kit and printed PLA. It describes YZ cable routing, Z nut correction, Jackpot3 enclosure selection, gantry tube clearance and kit differences. |
| E-R01-03 | *CNC Setup Questions*, owner posts and October startup output | Historical controller identity and channel arrangement. Owner reports a DeWalt, intended strut cuts and remaining hose attachment. Network details and raw output are held privately. |
| E-R01-04 | *Design folding trolley table*, owner posts and R04 cut-order PDF | Owner reported 24 mm OSB and planned glued, screwed construction. The R04 cut package records the manufacturing design at that stage. |
| E-R01-05 | Three local FreeCAD table files and Maryport CAM planning note | Historical dimensions and an X700 by Y1500 mm planning estimate. Earlier models disagree. See the [table recovery record](../table/README.md). |
| E-R01-06 | *Setup automation table*, owner report | The X belt came from a different manufacturer. Verify the actual markings and measure the installed belts. |
| E-R01-07 | October LowRider 4 / Jackpot 3 macro pack | Candidate normal and precision probing flows. The pack records no physical trial and its plate thickness is an assumption. |
| E-R01-08 | *CNC Setup Questions* and *Amazon UK Endmills Table* | Historical tooling research and shortlist. It does not establish purchases, collet fit or cut settings. |

Record a new observation with an evidence ID, date, subsystem, owner or inspector, method and data. Tie measurements to the configuration revision and record any change since collection. Use [commissioning records](../commissioning/README.md) for measured results. Keep nameplates containing serial numbers, original photographs, receipts, log files and controller backups in private evidence storage.
