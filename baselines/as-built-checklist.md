# R01 as-built evidence checklist

Capture opened 14 December 2026. Baseline acceptance is **BLOCKED** pending dated observations and owner review. See the [inventory and historical evidence](README.md) for what has already been recovered.

Use the paper form to record measurements, photo references and controller details by hand. [Printable R01 workshop sheet (A4 PDF)](r01-as-built-workshop-sheet.pdf)

## First evidence batch

Start with the whole-machine and under-table photos, router and controller labels, and table dimensions. These establish what exists today and which historical drawing, if any, describes it. Send the controller archive through private storage separately. Note anything missing, inaccessible or changed since the photo date.

For measurements and close-ups that require access to the machine, use an isolated, stationary machine with the gantry safely supported against descent. Leave powered movement, endstop and probe tests, and opening mains enclosures to the appropriate supervised inspection. Use an existing controller export if available. Keep raw photos, label serial numbers, logs and controller files in private evidence storage. [HSE machinery maintenance and safe isolation](https://www.hse.gov.uk/work-equipment-machinery/maintenance.htm).

## Measurements in millimetres

Use one labelled machine orientation throughout. X runs across the gantry, Y along the table and Z perpendicular to the spoilboard. Mark the reference corner and use it to identify near/far and left/right. Send values as measured, with the instrument and measurement points. Leave unclear dimensions open.

- [ ] **Table and support.** Deck width across X and length along Y, between actual outside edges. Measure both diagonals between the same four labelled corners. Record top skin and spoilboard thickness separately where their edges are visible, working height and support positions. Identify the sheet material from an exposed edge, label or existing record.
- [ ] **Rails and guides.** Outside diameters and visible end-to-end lengths of the X tubes and Y rail or rails. Record the opposite guide or bearing surface actually fitted. Identify the two surfaces used for Y spacing and measure between the same datums near, mid-table and far. Note rail support positions and front/rear overhang.
- [ ] **Gantry and struts.** Gantry span between named left and right references, X tube centre spacing, and minimum visible lower-tube clearance to each side plate at the resting position. Record fitted strut material and thickness, or write “temporary”, “absent” or “unknown”. Photograph the measured gap with the scale visible if accessible.
- [ ] **Drive and probing.** Photograph belt markings and record installed X and Y belt widths where accessible. Record readable motor and lead-screw identifiers. Measure the touch-plate thickness if the plate exists and is accessible. Record the router model and marked collet sizes. Identify belt pitch or screw lead from markings or receipts where available.
- [ ] **Workholding.** Spoilboard size and workholding type, positions of inserts, screws, rails or clamps from the datum, and any protruding hardware. Include a clear top-down photo or a marked sketch. Record external table size separately from stock area and cutter access.
- [ ] **Table joint fit, if sample pieces are available.** Identify the stock and measure its thickness at both joints. Measure the clear slot and mortise widths, tab projection and assembled joint seating. Record any gap, binding or face step during an unloaded hand fit. Photograph the dry fit and any installed corner cleats. See the [digital R04 fit check](../table/r04-fit-check.md).
- [ ] **Usable XYZ and calibration, later.** Record measured usable X and Y cutter travel, and Z reach and clearance for a named tool, stock, spoilboard datum and workhold. Record the limiting obstruction at each end. Capture flatness, XY squareness, Z gantry level, tram and repeatability through the [commissioning plan](../commissioning/README.md). Retain any existing dated measurements for comparison. A table dimension, design envelope or firmware limit does not establish usable travel.

## Photos

Use dated, original-resolution photos. Include an orientation mark in the overview and a scale in dimensional details where practical. Keep people, addresses and unrelated workshop information out of shared copies. Note a missing view instead of moving the machine or opening an electrical enclosure solely for a photo.

- [ ] **Whole assembly.** Front three-quarter, opposite end or side, and a top view showing the complete deck, gantry and Y guides. Label the chosen reference corner.
- [ ] **Table underside.** Core or exposed edges, legs, cross-bracing and rail mounting points. Include restraint, latches or castors only if installed. Add the spoilboard and workholding overview from above.
- [ ] **Gantry and drive.** Full gantry to show the fitted struts, both YZ ends, lower X tube clearances, belt anchors/idlers, accessible motor details, lead screws and the X/Y/Z switch locations. Photograph paired sides separately.
- [ ] **Router, probe and extraction.** Router nameplate, mount and collet markings, touch plate and lead, dust shoe, hose route and cable strain relief. Photograph the parts that are fitted and note loose parts separately.
- [ ] **Controller and controls.** Exterior enclosure and accessible board/PSU labels, connector labels where visible safely or already photographed, and the physical stop and isolation controls. A WebUI screenshot can document software identity. A photo captures layout and labels, while safety and function are assessed during commissioning.

## Controller details

Capture the present state without changing it. Use the existing maintenance export or a read-only capture when the owner has authorised access. Retain a private original and provide a sanitised copy for engineering review. Remove Wi-Fi names and credentials, network identifiers, device serial numbers and access tokens from shared files, screenshots and logs. [V1 Engineering Jackpot3 documentation](https://docs.v1e.com/electronics/jackpot3/).

- [ ] **Hardware.** Jackpot board model and PCB revision, driver variant and populated channels, PSU model and rated output voltage/current, and controller/router power and physical-stop arrangement as documented. Use “unknown” for inaccessible labels.
- [ ] **Software and active files.** Exact FluidNC version/build and WebUI version, active configuration filename, dated read-only YAML export, and any included files and macros. Record the upstream source or local origin if known. Keep original bytes and digests in private storage.
- [ ] **Startup and channel map.** Sanitised current startup log from an authorised normal session, including driver detection and alarms. Map motor, endstop and probe channels to their physical locations. Label left/right and near/far using the photo orientation. The historical snapshots differed on driver detection.
- [ ] **Configured values.** Preserve axis directions, motor assignments and currents, steps/mm, feed and acceleration limits, configured travel and soft/hard-limit settings, homing order/directions, independent Y/Z pull-off values, switch and probe polarity, and router-enable/output behaviour if configured. These are configured values. Functional results belong to commissioning.

## Return record

Use one evidence reference per measurement, photo or file. Include the capture date, orientation or datum, instrument and resolution where applicable, and what the photo or file shows. Record repeated readings where available. Distinguish a direct observation, an owner report and a setting reported by software.

| Date | Reference | Item and datum | Reading or observation | Method, resolution or filename | Open point |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

Match the observed assembly and controller export to the historical sources before accepting a baseline revision. Keep conflicts visible until resolved. Use the [hazard record](../machine/hazards.md) and [commissioning plan](../commissioning/README.md) for the next inspection and powered checks.
