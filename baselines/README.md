# R01 machine baseline

R01 as-built capture opened on 14 December 2026. The [subsystem inventory](r01.toml) is a draft pre-filled from recovered records. As-built acceptance is **BLOCKED** pending current evidence and owner approval. Use the [capture checklist](as-built-checklist.md) for measurements, photos and controller details.

## Recovered observations

| Area | Evidence on record | Current confirmation |
| --- | --- | --- |
| Frame and motion | The build draft identifies the European LR4 kit and printed PLA parts. The notebook records printing a rail clip, rail end caps and a parallel-edge tool, drilling support holes, securing clamps, and fitting belt holders and belts. The owner reported a different make of X belt. The December strut drawing records design work. E-R01-01, E-R01-02, E-R01-06, E-R01-09. | Dated assembly photos, rail layout, motor and belt marks, actual gantry dimensions and fitted struts. |
| Probe and extraction | The build notebook records soldering the probe lead and lists routing and crimping as open at that point. On 5 October the owner described the machine as nearly complete, with hose attachment and initial strut cutting still to do. E-R01-01, E-R01-03, E-R01-07. | Touch-plate thickness and wiring, actual hose route, strut condition, and dated functional records when commissioned. |
| Controller | Startup output from 9 October identifies Jackpot3 TMC2226, FluidNC 3.9.9, LittleFS, and `config.yaml` with X, Y, Y2, Z and Z2 channels. Driver detection differed between two sessions. E-R01-03. | Board label, firmware and WebUI identity, active configuration export, current startup log and separate channel-to-hardware map. |
| Router | The owner reported a DeWalt router. D26200 and a 3.175 mm cutter were discussed. E-R01-03, E-R01-08. | Router nameplate, collet markings, installed mount and actual cutter inventory. |
| Table and workholding | Recovered native FreeCAD models and the separate R04 cut pack document design work. On 4 December the owner reported having used 24 mm OSB for the top. The Maryport note's X700 × Y1500 mm was a planning estimate. E-R01-04, E-R01-05. | Actual deck/skin/spoilboard, underside supports, rail datums, workhold and measured usable travel. Match against the [historical designs and cut list](../table/README.md). |
| Print preparation | Saved Bambu Studio projects document preparation of a 30 mm pipe remix and a Jackpot3 enclosure. The 30 mm value is the remix size. E-R01-10. | Correlate the saved plates and part revisions with fitted hardware and measure the actual tubes. |

October logs and build notes establish what was reported then. Current installed dimensions, accepted calibration, cut trials and safety inspection evidence are open. The reviewed records contained no authenticated photograph of the current machine. The table design numbers and controller limit values remain source-specific until measured on the machine.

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
| E-R01-09 | Owner's strut SVG attached to *Polish SVG DXF Files*, 6 December 2026 | The supplied drawing matches the local original byte for byte. Two profiles share an 869 × 180 mm drawing canvas. Manufacture and installation remain unverified. Source SHA-256 `230827da5e89cf0d87f68ca79a4c9b377ab6f51c0ea37767b13247c08d8551ae`. |
| E-R01-10 | Saved Bambu Studio 3MF projects for AJ Venter's 30 mm pipe remix of the V1 Engineering design and a Jackpot3 enclosure | Embedded previews show the prepared core, belt and stop parts, rail clips and enclosure. Installed dimensions and the exact parts printed remain open. |

Record a new observation with an evidence ID, date, subsystem, owner or inspector, method and data. Tie measurements to the configuration revision and record any change since collection. Use [commissioning records](../commissioning/README.md) for measured results. Keep nameplates containing serial numbers, original photographs, receipts, log files and controller backups in private evidence storage.

For E-R01-10, the local pipe-remix file dated 4 June 2026 has SHA-256 `44da0f94ad8bb686a24c3952893241c730db469160d4cb9c9fbca4ad560af516`. The local enclosure file dated 20 June 2026 has SHA-256 `8e86ded33820b866c8a45878c291e04eb4f8ddf08eb63e65b810da2553a7a750`.
