# 1974 US cabin fittings

[Dashboard](https://tk0130.github.io/Open-914/#dashboard) · [Instruments](https://tk0130.github.io/Open-914/#instruments) · [Carrier and controls](https://tk0130.github.io/Open-914/#dashpanel) · [Driver door](https://tk0130.github.io/Open-914/#doorleft) · [Passenger door](https://tk0130.github.io/Open-914/#doorright) · [With steering column](https://tk0130.github.io/Open-914/#cockpit)

[FreeCAD](Cabin.FCStd) · [STEP](Cabin.step) · [89 occurrences](parts.json) · [Master assembly](../master/)

**Image reference CAD.** The model represents a left-hand-drive US 914-4. It uses a 1974 black-center instrument set, the 2.0 combination gauge for a car without the optional gauge console, black trim and a radio blank. Porsche supplied other equipment combinations. These solids have not been checked against original parts for manufacture or installation.

![Dashboard, driver and passenger door assemblies rendered from the CAD](review.png)

The standalone models use the master coordinate system in millimeters. X increases rearward, positive Y points to the passenger side and Z points up. The window cranks and escutcheons shown with the doors come from the [controls study](../controls/), registered to the regulator spindles. The steering column, switches on the column and steering wheel belong to the [front axle study](../axle/). The rectangular gap beneath the instruments accommodates the column housing.

## Hardware and sources

| Group | Modeled construction | Evidence and limits |
|---|---|---|
| Dashboard, 19 solids | Formed carrier with bent flanges, switches and glovebox cutouts, demister shelf, ventilation lips, molded upper pad, knee roll, air outlets with separate vane assemblies, radio blank, ash receiver, glovebox liner, drilled door, facing, pull and slotted barrel. | [PET 809-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=357), [809-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=360) and [813-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=378) establish the breakdown. The [stripped carrier](https://zyyz.com/motorsport/images/IMG_2989.JPG), [top shelf](https://zyyz.com/motorsport/images/IMG_2991.JPG), [outlet opening](https://zyyz.com/motorsport/images/IMG_2992.JPG) and [rear of the glovebox opening](https://zyyz.com/motorsport/images/IMG_3011.JPG) show the returns, openings and sheet construction. Compare the [replacement top](https://914rubber.com/dash-top-for-914). The bends, wall thicknesses, mounting positions and concealed surfaces are estimates. |
| Controls, 23 solids | Three separate heater sliders, slotted housing and bright surround, scale strips, belt reminder lens, five sets of ferrules, pulls and caps. | [PET 813-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=375), [903-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=415) and [Erik Olsen's 1974 gallery](https://eriksolsen.com/photography/shoots/2026/07/1974-creamsicle-porshce-914-can-am-le/) including photos 102–105. Switch functions and option assignments need confirmation by chassis number. The belt indicator shares the fascia row. Wiring, control cables and internal switch mechanisms are omitted. |
| Instruments, 28 solids | Individual drawn cans with back holes, stepped rubber rings, bezels, clear lenses, dial faces with apertures, scale rings, pointers and hubs. A separate formed panel has mounting holes, a turned foot and a relief over the steering switch housing. | [PET 906-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=453), [gauge removal and rear photos](https://zyyz.com/motorsport/project_914_02_11.htm) and the [1974 US brochure, p. 3](https://xr793.com/wp-content/uploads/2020/07/1974-Porsche-914-V2.pdf#page=3). [P914 documents the 100, 115 and 100 mm case diameters](https://www.p914.org/p914_gauges_cluster.htm), [7000 rpm tachometer and 5600–5800 band](https://www.p914.org/p914_gauges_tach.htm) and [150 mph US speedometer](https://www.p914.org/p914_gauges_speed.htm). Those diameters refer to the cans. The bores, fit of the rubber, pitch, depths and bezel sections remain estimates. No movements, lamp sockets or odometer mechanisms are included. |
| Door trim, 19 solids | Pierced backing boards, upholstery, rolled beltline pads, recessed release cups, paddle levers and lock tabs. The driver's tapering storage bin has a separate ring and lid. The passenger side has a raked pocket with a rising pull and arm pad. | [PET 807-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=341), [804-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=323), [replacement panel kit](https://914rubber.com/complete-door-panel-kit) and Olsen's [driver](https://media.eriksolsen.com/_i/shoots/2026-07-06-creamsicle-1974-porsche-914-can-am-le/1974-porsche-914-can-am-le-79.jpg/1200.jpg) and [passenger](https://media.eriksolsen.com/_i/shoots/2026-07-06-creamsicle-1974-porsche-914-can-am-le/1974-porsche-914-can-am-le-80.jpg/1200.jpg) photographs. The [other 1974 passenger door](https://bringatrailer.com/listing/1974-porsche-914-144/) shows the armrest attachment area. [Close-ups of the inside release](https://carcustomonline.com/vw-bus-super-beetle-porsche-914-chrome-driver-side-inside-door-release-handle/) show the fluted upper blade and shorter lock tab on a shared vertical pin. The passenger grab follows seven sections into its upper foot. The existing spindle fixes the crank center. Panel perimeter, clip pilots, release, pull and pocket locations need templates. |

Each [BOM](../../bom/README.md) entry links to the shared STEP assembly. Where a catalog row covers an assembly, its reference is shared by the modeled layers. A hover label marked **assembly P/N** identifies the catalog parent. This does not establish a separate orderable number for that component. Printed dial labels and the woven vinyl effect are display finishes in the browser. Scale marks are connected to thin carrier rings in CAD. The switch positions and needle angles are illustrative.

![Exploded dashboard and instruments](exploded.png)

## Windshield sightlines

[Look through the windshield](https://tk0130.github.io/Open-914/#dashglass) or [remove the glass and cowl](https://tk0130.github.io/Open-914/#dashback). The [dash top photographs](https://914rubber.com/dash-top-for-914) show a continuous molded surface toward the windshield. The former sloping cut opened the hood all the way through. The [revised pad](dash.py) has a blind recess opening toward the driver, a rounded front wall, a return over the tachometer and clearance for the glass at the left A-pillar. Gauge cans and glass retain their positions. The section is inferred from images and existing CAD clearances.

The [ray test](sightlines.py) samples the three case meshes on a 3 mm grid from 15 eye positions forward of the car. Only rays passing through G01 before reaching a case count. The pad alone intercepted [all 56,647 qualifying rays](sightlines.json). The previous pad left 56,132 of the same rays open. This tests the sampled views without relying on tint, trim, cowl or shading. It does not establish factory dimensions. The [lower windshield strip study](../ga/README.md#windshield-and-instrument-hood) checks the interface at the flange.

## Fit checks

The [installed measurements](dimensions.json) give the shortest distances between the named solids, taken in the closed position. The 120 mm gauge pitch, nominal 0.9 mm plate-to-hood edge allowance and 1.2 mm carrier thickness are design choices for this study. They have no factory tolerance attached.

| Interface | Clearance in this assembly |
|---|---:|
| Removable instrument plate to padded hood | 0.90 mm |
| Instrument plate to column switch housing | 4.10 mm |
| Tachometer bezel to column switch housing | 4.09 mm |
| Upper pad to windshield | 4.69 mm |
| Glovebox door to dash carrier | 1.00 mm |
| Liner to upper shelf | 3.90 mm |
| Door coverings to existing crank escutcheons | 0.55 mm each |

[Solid intersections](interference.json) cover every bounding-box candidate involving these 89 solids in the active master. None of the 654 pairs returned common solid volume above 0.001 mm³. [Mesh checks](checks.json) cover solid validity, closed meshes and surface area agreement within 0.2%. STEP export reopens every solid and checks volume and centroid. The existing rear wheel conflicts are outside this audit. Full door swing, window regulator travel, switches, foam compression, glovebox hinges, fastener fits and crash performance remain unverified.

**Window crank clearance.** [The rotation check](measure.py) encloses each installed handle in a cylinder that contains its entire 360° sweep around the spindle. The arm, spinner and retaining screw give conservative radii of 98.85 mm on the left and 101.46 mm on the right. The nearest cabin surface is the door covering at 7.35 mm on each side. The check excludes hand clearance and movement of the regulator inside the door.

## Rebuild and improve

Run from the repository root with the [master dependencies](../master/README.md). Edit the Python generators for dimension changes. The saved FreeCAD document contains individually selectable solids. Keep the master and viewer files in sync when modifying them.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/cabin/assembly.py
& $fc cad/master/make_master.py step
& $fc cad/cabin/check.py
& $fc cad/cabin/measure.py
& $fc cad/master/tessellate.py
blender --background --factory-startup --python-exit-code 1 --python cad/cabin/sightlines.py
blender --background --factory-startup --python-exit-code 1 --python cad/cabin/studio.py -- Panel Left Right Bench Instruments
python cad/cabin/board.py
```

Continue with the packing and tests in the master guide. To improve the model, a flat scan of the instrument plate, a door card tracing with the crank center marked, or a cross section through the padded hood and windshield base would be particularly useful. [Submit a reference or fit report](../../CONTRIBUTING.md).
