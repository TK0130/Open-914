# Open-914

A community CAD project for people maintaining and restoring the **1974 US Porsche 914-4**.

**Assume every part is dimensionally inaccurate until proven otherwise.** The models are reconstructions based on images, scans and available reference dimensions. Many shapes and mounting positions are estimates. Even a scan can contain distortion, missing surfaces or a scale error. A CAD file that opens cleanly and clears its neighbors can still be wrong on the car.

Use these files for research and comparison. Before fabricating, drilling or fitting anything, verify the relevant geometry against an identified original part. Never rely on this model alone for lifting, alignment, structural work, braking or suspension repairs.

[Explore the car in 3D](https://tk0130.github.io/Open-914/) · [Parts register](bom/README.md) · [Master FreeCAD](cad/master/Open914.FCStd) · [Master STEP](cad/master/Open914.step) · [Lightweight STL](cad/master/Open914-preview.stl)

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

The [master assembly](cad/master/README.md) opens with 1,024 solids. Hover over a part to see its name and catalog number. Six transparent panes reveal the seats. The wheels and brakes share their mounting planes, but the rear tires and rims still [intersect provisional chassis parts](cad/fitments/README.md#wheels-and-brakes). There are 33 additional references and alternatives in separate views. The [BOM](bom/README.md) tracks modeling progress separately from accuracy. Download the repository and open [BOM.html](BOM.html) locally for search and applicability filters.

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
| Drivetrain | [Installed](https://tk0130.github.io/Open-914/#drivetrain) · [Gearbox](https://tk0130.github.io/Open-914/#transaxle) · [Clutch](https://tk0130.github.io/Open-914/#clutch) · [Half-shaft](https://tk0130.github.io/Open-914/#shaft) · [CV internals](https://tk0130.github.io/Open-914/#cvcore) · [Rear hub](https://tk0130.github.io/Open-914/#rearfit) | [Evidence and checked interfaces](cad/drive/) |
| Floor controls | [Pedals](https://tk0130.github.io/Open-914/#pedals) · [Footboards](https://tk0130.github.io/Open-914/#boards) · [Shifter](https://tk0130.github.io/Open-914/#shifter) · [Tunnel](https://tk0130.github.io/Open-914/#tunnel) · [Handbrake](https://tk0130.github.io/Open-914/#handbrake) · [Seat rails](https://tk0130.github.io/Open-914/#runners) | [Controls and seat position](cad/controls/) |
| Door hardware | [Inside release](https://tk0130.github.io/Open-914/#release) · [Window crank](https://tk0130.github.io/Open-914/#winder) · [Passenger pull](https://tk0130.github.io/Open-914/#grab) | [Handle details](cad/controls/handles.png) |
| Cabin | [Dashboard](https://tk0130.github.io/Open-914/#dashboard) · [Gauges](https://tk0130.github.io/Open-914/#instruments) · [Driver door](https://tk0130.github.io/Open-914/#doorleft) · [Passenger door](https://tk0130.github.io/Open-914/#doorright) | [Trim layers, reference photos and clearance checks](cad/cabin/) |
| Unibody joints | [Front trunk](https://tk0130.github.io/Open-914/#frontpan) · [Rear trunk](https://tk0130.github.io/Open-914/#rearpan) · [Footwell](https://tk0130.github.io/Open-914/#footwell) · [Pillars](https://tk0130.github.io/Open-914/#sillshell) | [Before and after, drawings and gap checks](cad/seams/) |
| Body and chassis | [Bare structure](https://tk0130.github.io/Open-914/#structure) · [Body](https://tk0130.github.io/Open-914/#body) | [Chassis studies](cad/review/chassis/README.md) · [Separate skin study](cad/review/outer/README.md) |
| Brakes and bearings | [Front hub](https://tk0130.github.io/Open-914/#front) · [Rear disc](https://tk0130.github.io/Open-914/#rear) | [Discs](cad/discs/README.md) · [Bearings and seal alternatives](cad/front-bearings/README.md) |

[Earlier assemblies and original project notes](docs/earlier-assemblies.md) · [Measurement record](docs/survey.md) · [Modeling method](docs/method.md)
[Exterior guide and photo sources](cad/exterior.md) · [Exterior FreeCAD](cad/exterior.FCStd) · [Exterior STEP](cad/exterior.step) · [Roof only](cad/roof.step)

[Upper body guide and sources](cad/upper.md) · [Upper FreeCAD](cad/upper.FCStd) · [Upper STEP](cad/upper.step)

[Rear assembly preview](docs/rear.png) · [Rear FreeCAD](cad/rear.FCStd) · [Rear STEP](cad/rear.step) · [Rear module and references](cad/rear.md)

[Front module guide](cad/front.md) · [Front module · FreeCAD](cad/front.FCStd) · [Front module · STEP](cad/front.step) · [Suspension references and underside](cad/front.md)

![R09 body with the pop-up headlamps deployed](docs/raised.png)

The assembly contains **294 solids** across eight modules. R09 fits the US sealed beams, actuators, amber indicators, round markers, wraparound rear lamps and both mirrors. The convex passenger mirror was optional. The complete CAD file opens with the [headlamps closed](docs/chassis.png). The [lift study](cad/lift-checks.json) records nine sampled positions. The pivot geometry is provisional.

See the [exploded lamp](docs/headlamp.png), [lift mechanism](docs/lift.png), [front lenses](docs/signals.png), [rear lamp](docs/tail-lamp.png) and [mirror](docs/mirror.png). The [evidence guide](cad/lighting.md) distinguishes published lamp dimensions, photo estimates and areas requiring measurement.

R08 added 80 solids covering 50 catalog rows. The six clear panes include a laminated windshield, an unheated rear window and two fixed triangles. The manual scissor lifts are shown with both windows raised. See the [windshield stack](docs/windshield.png), [rear window and targa trim](docs/backlight.png), [right door assembly](docs/door-glass.png) and [regulator detail](docs/regulator.png).

R07 added 31 parts across 29 catalog rows. See the [rear view](docs/tail.png), [front and rear bumpers](docs/bumpers.png), [rocker and jack cover](docs/rockers.png) and [exploded engine lid](docs/engine.png). The modeled car has chrome bumpers, US guards, full slat horn grilles and the standard front apron.

Toggle **EngineLidModule** to expose the engine bay while leaving the side grilles installed. See the [underlying structure](docs/structure.png). Open the complete FreeCAD file and toggle **RemovableRoofModule** to remove the top. See [the shell with lids, doors and roof hidden](docs/open.png), [inside the door](docs/door.png), [both lid undersides](docs/lids.png) and [the exploded roof](docs/roof.png).

The [BOM](bom/README.md) includes links to individual modules and the combined assembly. The 1974 US front fenders are supplement items S25 and S26 pending part-number confirmation.

The upper body includes the [slotted cowl, windshield surround and A-pillars](docs/cowl.png), [targa bar and rear window seat](docs/targa.png) and [rear wheelhouses](docs/arches.png).

The [upper-body guide](cad/upper.md) separates workshop dimensions from photo-based estimates. The [exploded seat hinge](docs/seat.png) shows one of four assemblies. [Detail notes](cad/detail.md) cover the new sill stampings, removable tunnel lids, tow point, console and shock reinforcements, lamp returns and rear lid pivots.

The rear module adds rising longitudinals, inner and outer console regions, engine carrier seats, asymmetric engine shelves, the right battery support, rear shock towers and a stepped luggage pan. Bumper supports, most closure hardware and moving suspension parts remain open.

[Center module · FreeCAD](cad/center.FCStd) · [Center module · STEP](cad/center.step) · [Center dimensions](cad/README.md) · [Modeling plan](docs/method.md) · [Measurement record](docs/survey.md)

**The assemblies are estimated studies.** They are unsuitable for fabrication, lifting, drilling or alignment. The nominal inspection spans alone cannot locate suspension pickups. The register includes unavailable and unmodeled parts. The availability notes below apply to the original project listings.
**R01 is a partial, estimated chassis study.** 

## Original project notes

Soon to be open source library of mechanical parts compatible with the Porsche 914. The goal is to make it easier to work on this car and to give information on any oddball parts that may not be clearly documented elsewhere.

As I restore my porsche 914 I will be uploading any parts I design here for others to use. I do plan to monetize the models at first to recover my NRE costs but once that is done I will be open sourcing all the models.

If a part is listed, that means I have a cad model of it. Once I sell enough of each part to make it worth my time, I will post the CAD models (and continue to sell the part.)

http://www.914world.com/bbs2/index.php?showtopic=373128
