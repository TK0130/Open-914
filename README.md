# Open-914

A community CAD project for people maintaining and restoring the **1974 US Porsche 914-4**.

**Assume every part is dimensionally inaccurate until proven otherwise.** The models are reconstructions based on images, scans and available reference dimensions. Many shapes and mounting positions are estimates. Even a scan can contain distortion, missing surfaces or a scale error. A CAD file that opens cleanly and clears its neighbors can still be wrong on the car.

Use these files for research and comparison. Before fabricating, drilling or fitting anything, verify the relevant geometry against an identified original part. Never rely on this model alone for lifting, alignment, structural work, braking or suspension repairs.

[Explore the car in 3D](https://tk0130.github.io/Open-914/) · [Parts register](bom/README.md) · [Master FreeCAD](cad/master/Open914.FCStd) · [Master STEP, gzip](cad/master/Open914.step.gz) · [Lightweight STL](cad/master/Open914-preview.stl)

[![Open-914 assembly viewer with a CAD category filter](cad/master/review.png)](https://tk0130.github.io/Open-914/)

## Help us check a part

Have a 914, a loose original panel or a dimensioned drawing? **One careful measurement helps.** We welcome failed fit checks, photos with a scale, original scans and corrections to the CAD. You can contribute without CAD software.

1. Find the part in the [viewer](https://tk0130.github.io/Open-914/). Select it and choose **Report fit** to start a GitHub issue with the part ID and BOM row. You can also [open a report directly](https://github.com/TK0130/Open-914/issues/new).
2. Identify the model revision, car year, market, side, stamped number and any repairs or modifications you know of.
3. Show exactly where you measured. Include units, tool, uncertainty and the CAD value alongside the measured value. Attach a marked-up photo, drawing or scan you have permission to share.

For example, a rear quarter check could show the two points used to measure the wheel opening, the height of that measurement above the sill, and the result on each side. Leave safety-critical testing to qualified professionals. [Contribution and test guide](CONTRIBUTING.md)

## How to read the CAD categories

Choose **All CAD categories** in the 3D viewer to filter the visible geometry and parts list. Counts cover the full catalog, including alternate studies and scans. The assembly view determines which matching pieces appear together. Select **Reset** to clear the filter.

| Category | Evidence needed |
| --- | --- |
| Tested CAD | A documented physical comparison or fit test identifies the exact CAD revision, result and limits of the test. |
| Human reviewed CAD | A person has compared the revision against identified references and recorded findings and remaining discrepancies. |
| Reverse engineered CAD | A documented set of measurements from an identified physical part drives the geometry. |
| 3D Scanned CAD | A scan or geometry derived from one. Check its scale, coverage and alignment. |
| image reference CAD | Photographs or drawings guide the shape. Local dimensions and fit remain provisional. |
| Crude placeholder | An approximate model used for layout, or a part without enough evidence for another category. Most parts start here. |

A classification describes evidence for one revision. It never certifies an entire part or assembly. Automated STEP, mesh and interference checks do not count as physical testing or human review. The [evidence register](cad/master/categories.json) records assignments. Unlisted parts default to **Crude placeholder**.

The project owner marked the [rear trunk roller bushing](https://tk0130.github.io/Open-914/#roller) as **Human reviewed CAD**. The [original STEP and Printables link](Stock%20parts/Mechanical/Trunk%20Roller%20Bushing) are available for comparison. No physical fit test has been recorded.

## Explore the model

**[Review the revised 1974 body](https://tk0130.github.io/Open-914/#corrected)** in a separate 286-part assembly. It measures 4095 mm across the guards and 1039 mm between the door switch and striker features. The [rear wheel trial](https://tk0130.github.io/Open-914/#revisedwheel) clears the checked structure at four static camber settings. The overhang split and suspension console locations still need physical measurements. [See dimensions, assumptions and open checks](cad/ga/README.md#body-registration).

The complete-car view retains the [earlier interference](https://tk0130.github.io/Open-914/#wheelcheck) for comparison. The revised exterior and rear structure still need to be reconciled with the trunk floors, hood frame and remaining chassis.

The [master assembly](cad/master/README.md) opens with 1,389 solids. Hover over a part to see its name and catalog number. Six transparent panes reveal the seats. The wheels and brakes share their mounting planes, but the rear tires and rims still [intersect provisional chassis parts](cad/fitments/README.md#wheels-and-brakes). The master includes 33 hidden references and alternatives. The viewer also includes separate studies of the 24-piece oil cooler and 56-piece air cooling assembly. Both trial positions [intersect the provisional firewall](cad/ga/README.md#air-cooling). A separate [carrier and firewall study](cad/ga/README.md#engine-support) adds 38 items and lets you compare two drivetrain positions. The [rear support study](cad/ga/README.md#rear-transmission-mounts) adds 32 items. Its revised cover loses washer contact in the 123 mm trial. The [BOM](bom/README.md) tracks modeling progress separately from accuracy. Download the repository and open [BOM.html](BOM.html) locally for search and applicability filters.

| Area | Browser | CAD and evidence |
| --- | --- | --- |
| Wheels, tires and brakes | [All corners](https://tk0130.github.io/Open-914/#running) · [Front wheel](https://tk0130.github.io/Open-914/#wheel) | [Track, offset and clearance checks](cad/fitments/README.md#wheels-and-brakes) |
| Seats | [Driver seat](https://tk0130.github.io/Open-914/#driver) · [Fiberglass shell](https://tk0130.github.io/Open-914/#shell) · [Foam](https://tk0130.github.io/Open-914/#padding) · [Covers](https://tk0130.github.io/Open-914/#trimseat) | [Scan sections and teardown](cad/fitments/README.md#seat-reconstruction) |
| Front brakes and suspension | [Caliper](https://tk0130.github.io/Open-914/#caliper) · [Disc and shield](https://tk0130.github.io/Open-914/#discfit) · [Bushings](https://tk0130.github.io/Open-914/#pivots) | [Parts and static clearances](cad/axle/README.md#front-brakes-and-pivots) |
| Domed US turn signals | [Lens](https://tk0130.github.io/Open-914/#signal) · [Installed](https://tk0130.github.io/Open-914/#corner) | [Lens geometry and reference photos](cad/fitments/README.md#domed-us-indicator-lenses) |
| Cowl and air intake | [Cowl](https://tk0130.github.io/Open-914/#cowl) · [Installed close-up](https://tk0130.github.io/Open-914/#cowlfit) | [Formed ledge and estimated seal depth](cad/windshield/README.md#how-the-cowl-meets-the-glass) |
| Windshield surround | [Frame and seal](https://tk0130.github.io/Open-914/#surround) · [Upper corner](https://tk0130.github.io/Open-914/#post) | [Section checks and references](cad/windshield/README.md#windshield-surround) |
| Windshield | [Glass and trim](https://tk0130.github.io/Open-914/#windshield) · [Installed](https://tk0130.github.io/Open-914/#glassfit) | [Glass curvature and frame sections](cad/windshield/README.md) |
| Removable targa top | [Top](https://tk0130.github.io/Open-914/#targa) · [Underside](https://tk0130.github.io/Open-914/#roofunder) · [Installed](https://tk0130.github.io/Open-914/#roofline) | [Roof profile, seals and reference photos](cad/targa/README.md) |
| Front axle | [Assembly](https://tk0130.github.io/Open-914/#frontaxle) · [Left spindle](https://tk0130.github.io/Open-914/#spindle) · [Suspension](https://tk0130.github.io/Open-914/#suspension) | [Struts, torsion bars and bearing seats](cad/axle/README.md) |
| Steering | [Wheel to rack](https://tk0130.github.io/Open-914/#steering) · [Column](https://tk0130.github.io/Open-914/#column) · [Installed](https://tk0130.github.io/Open-914/#columnfit) | [Joint details and static checks](cad/axle/README.md#validation) |
| Rocker covers and longitudinals | [Covers](https://tk0130.github.io/Open-914/#rockers) · [Left](https://tk0130.github.io/Open-914/#leftsill) · [Right](https://tk0130.github.io/Open-914/#rightsill) | [Jack aperture, flanges and fasteners](cad/rockers/README.md) |
| Engine access lid | [Lid and grilles](https://tk0130.github.io/Open-914/#hatch) · [Underside](https://tk0130.github.io/Open-914/#hatchunder) · [Rain tray](https://tk0130.github.io/Open-914/#rain) | [Hinge rails, springs and grille letters](cad/tail/README.md#engine-lid) |
| Rear bumper and valance | [Exterior](https://tk0130.github.io/Open-914/#rearbumper) · [Mounts](https://tk0130.github.io/Open-914/#bumperback) | [Plate recess, guards and tow plug](cad/tail/README.md#rear-bumper) |
| Rear fenders and trunk lid | [Trunk](https://tk0130.github.io/Open-914/#trunk) · [Quarter panels](https://tk0130.github.io/Open-914/#quarters) · [Lid underside](https://tk0130.github.io/Open-914/#deck) | [Rear contours and photo comparison](cad/rear/README.md) |
| Front fenders, signals and bumper | [Nose](https://tk0130.github.io/Open-914/#nose) · [Signal](https://tk0130.github.io/Open-914/#corner) · [Bumper](https://tk0130.github.io/Open-914/#bumper) | [Front contours and photo comparison](cad/fenders/README.md) |
| GA 2.0 engine | [Engine](https://tk0130.github.io/Open-914/#engine) · [Turn the crank](https://tk0130.github.io/Open-914/#crank) · [Single cylinder](https://tk0130.github.io/Open-914/#piston) · [Head](https://tk0130.github.io/Open-914/#gahead) · [Powertrain](https://tk0130.github.io/Open-914/#powertrain) | [365 solids, measurements and assumptions](cad/ga/) · [Section](cad/ga/section.svg) |
| GA oil service | [Underside](https://tk0130.github.io/Open-914/#oilfit) · [Pump](https://tk0130.github.io/Open-914/#oilpump) · [Filter](https://tk0130.github.io/Open-914/#oilfilter) · [Strainer](https://tk0130.github.io/Open-914/#strainer) · [Sender](https://tk0130.github.io/Open-914/#sender) · [Pressure valves](https://tk0130.github.io/Open-914/#pressure) | [71-piece STEP](cad/ga/Lubrication.step) · [Pump section](cad/ga/pump.svg) · [Sources](cad/ga/README.md#oil-service-components) |
| Body registration | [Exterior](https://tk0130.github.io/Open-914/#corrected) · [Door pillars](https://tk0130.github.io/Open-914/#doorstations) · [Console](https://tk0130.github.io/Open-914/#consolefit) · [Wheelhouse](https://tk0130.github.io/Open-914/#archfit) | [FreeCAD](cad/ga/BodyFit.FCStd) · [Inspection gauge](cad/ga/ConsoleGauge.FCStd) · [Dimension sheet](cad/ga/body-fit.png) |
| Earlier rear wheel validation | [Wheel clearance](https://tk0130.github.io/Open-914/#wheelcheck) · [Rail probe](https://tk0130.github.io/Open-914/#railcheck) | [FreeCAD interference assembly](cad/ga/RearWheelCheck.FCStd) · [Wheel section](cad/ga/wheel-section.png) · [Body stations](cad/ga/body-stations.png) |
| Rear bearing carriers | [Left](https://tk0130.github.io/Open-914/#wheelends) · [Right](https://tk0130.github.io/Open-914/#endright) · [With hub](https://tk0130.github.io/Open-914/#endstack) | [Assembled corner](cad/ga/RearCorner.FCStd) · [FreeCAD](cad/ga/WheelEnds.FCStd) · [STEP](cad/ga/WheelEnds.step) · [Dimensions and checks](cad/ga/README.md#rear-bearing-carriers) |
| Rear alignment hardware | [Shim kit](https://tk0130.github.io/Open-914/#shimkit) · [Bolt and washer](https://tk0130.github.io/Open-914/#cambolt) | [FreeCAD](cad/ga/ShimKit.FCStd) · [STEP](cad/ga/ShimKit.step) · [Profile and console checks](cad/ga/README.md#rear-alignment-hardware) |
| Rear spring and mounts | [Free spring](https://tk0130.github.io/Open-914/#strut) · [Upper mount](https://tk0130.github.io/Open-914/#struthead) · [Tower fit](https://tk0130.github.io/Open-914/#strutbearing) | [FreeCAD](cad/ga/Strut.FCStd) · [STEP](cad/ga/Strut.step) · [Review](cad/ga/strut.png) |
| Cabin and registered drivetrain | [Assembly](https://tk0130.github.io/Open-914/#tubfit) · [Seat supports](https://tk0130.github.io/Open-914/#tubpan) · [Firewall ports](https://tk0130.github.io/Open-914/#tubports) · [Longitudinals](https://tk0130.github.io/Open-914/#tubsides) | [FreeCAD assembly](cad/ga/CabinDrive.FCStd) · [11 STEP parts](cad/ga/Tub.step) · [Review plate](cad/ga/tub.png) · [Evidence](cad/ga/README.md#cabin-registration) |
| Engine and gearbox mounting datums | [Assembly](https://tk0130.github.io/Open-914/#mounted) · [Compare carrier positions](https://tk0130.github.io/Open-914/#mountcompare) · [Cabin conflicts](https://tk0130.github.io/Open-914/#datumwall) | [FreeCAD assembly](cad/ga/MountedDrive.FCStd) · [43 revised STEP parts](cad/ga/Datums.step) · [Sections](cad/ga/datums.svg) · [Evidence](cad/ga/README.md#mounting-datums) |
| Rear transmission mounts | [Assembly](https://tk0130.github.io/Open-914/#transmount) · [Right hanger](https://tk0130.github.io/Open-914/#transend) · [Fork contact](https://tk0130.github.io/Open-914/#tailfit) · [Trunk clearance](https://tk0130.github.io/Open-914/#tailfloor) | [FreeCAD](cad/ga/Transmission.FCStd) · [STEP](cad/ga/Transmission.step) · [Section and contact plot](cad/ga/transmission.svg) · [Evidence](cad/ga/README.md#rear-transmission-mounts) |
| Side-shift engine support | [Carrier](https://tk0130.github.io/Open-914/#carrier) · [Drivetrain position](https://tk0130.github.io/Open-914/#mountfit) · [Firewall clearance](https://tk0130.github.io/Open-914/#wallfit) | [FreeCAD](cad/ga/Carrier.FCStd) · [STEP](cad/ga/Carrier.step) · [Mount sections](cad/ga/carrier.svg) · [123 mm registration conflict](cad/ga/README.md#engine-support) |
| GA air cooling | [On the engine](https://tk0130.github.io/Open-914/#airfit) · [Fan](https://tk0130.github.io/Open-914/#fan) · [Flaps](https://tk0130.github.io/Open-914/#flaps) · [Cylinder tins](https://tk0130.github.io/Open-914/#tin) · [Firewall conflict](https://tk0130.github.io/Open-914/#airspace) | [FreeCAD](cad/ga/Cooling.FCStd) · [STEP](cad/ga/Cooling.step) · [Section](cad/ga/cooling.svg) · [Sources and fit checks](cad/ga/README.md#air-cooling) |
| GA oil cooler | [Separate bench view](https://tk0130.github.io/Open-914/#cooler) | [Cooler STEP](cad/ga/Cooler.step) · [Firewall conflict](cad/ga/README.md#oil-cooler) |
| GA valve drive | [Cam to valves](https://tk0130.github.io/Open-914/#timing) · [Rocker arms](https://tk0130.github.io/Open-914/#rockerarms) · [Single pushrod](https://tk0130.github.io/Open-914/#follower) · [Gears](https://tk0130.github.io/Open-914/#camgears) | [126-piece STEP](cad/ga/ValveDrive.step) · [Section](cad/ga/pushrod.svg) · [Sources and assumptions](cad/ga/README.md#camshaft-to-rocker-arms) |
| GA valve gear | [Assembled head](https://tk0130.github.io/Open-914/#valves) · [Intake](https://tk0130.github.io/Open-914/#intake) · [Exhaust](https://tk0130.github.io/Open-914/#exhaust) · [Spring and keepers](https://tk0130.github.io/Open-914/#locks) | [Valve sections](cad/ga/valves.svg) · [Valve pair STEP](cad/ga/ValvePair.step) · [Sources](cad/ga/README.md#valves-and-springs) |
| Drivetrain | [Installed](https://tk0130.github.io/Open-914/#drivetrain) · [Gearbox](https://tk0130.github.io/Open-914/#transaxle) · [Clutch](https://tk0130.github.io/Open-914/#clutch) · [Half-shaft](https://tk0130.github.io/Open-914/#shaft) · [CV internals](https://tk0130.github.io/Open-914/#cvcore) · [Rear hub](https://tk0130.github.io/Open-914/#rearfit) | [Evidence and checked interfaces](cad/drive/) |
| Floor controls | [Pedals](https://tk0130.github.io/Open-914/#pedals) · [Footboards](https://tk0130.github.io/Open-914/#boards) · [Shifter](https://tk0130.github.io/Open-914/#shifter) · [Tunnel](https://tk0130.github.io/Open-914/#tunnel) · [Handbrake](https://tk0130.github.io/Open-914/#handbrake) · [Seat rails](https://tk0130.github.io/Open-914/#runners) | [Controls and seat position](cad/controls/) |
| Door hardware | [Inside release](https://tk0130.github.io/Open-914/#release) · [Window crank](https://tk0130.github.io/Open-914/#winder) · [Passenger pull](https://tk0130.github.io/Open-914/#grab) | [Handle details](cad/controls/handles.png) |
| Cabin | [Dashboard](https://tk0130.github.io/Open-914/#dashboard) · [Gauges](https://tk0130.github.io/Open-914/#instruments) · [Driver door](https://tk0130.github.io/Open-914/#doorleft) · [Passenger door](https://tk0130.github.io/Open-914/#doorright) | [Trim layers, reference photos and clearance checks](cad/cabin/) |
| Unibody joints | [Front trunk](https://tk0130.github.io/Open-914/#frontpan) · [Rear trunk](https://tk0130.github.io/Open-914/#rearpan) · [Footwell](https://tk0130.github.io/Open-914/#footwell) · [Pillars](https://tk0130.github.io/Open-914/#sillshell) | [Before and after, drawings and gap checks](cad/seams/) |
| Body and chassis | [Bare structure](https://tk0130.github.io/Open-914/#structure) · [Body](https://tk0130.github.io/Open-914/#body) | [Chassis studies](cad/review/chassis/README.md) · [Separate skin study](cad/review/outer/README.md) |
| Brakes and bearings | [Front hub](https://tk0130.github.io/Open-914/#front) · [Rear disc](https://tk0130.github.io/Open-914/#rear) | [Discs](cad/discs/README.md) · [Bearings and seal alternatives](cad/front-bearings/README.md) |

[Earlier assemblies and original project notes](docs/earlier-assemblies.md) · [Measurement record](docs/survey.md) · [Modeling method](docs/method.md)
