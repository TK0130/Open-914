# Open-914

**[Explore the 1974 US 914-4 in 3D](https://tk0130.github.io/Open-914/)** | [GitHub STL preview](cad/master/Open914-preview.stl) | [Master FreeCAD](cad/master/Open914.FCStd) | [Master STEP](cad/master/Open914.step)

[![Open 914 assembly explorer](cad/master/review.png)](https://tk0130.github.io/Open-914/)

Search 422 components and references by name, part number or BOM row. Inspect the [new front fenders and hood](https://tk0130.github.io/Open-914/#nose), [bare chassis](https://tk0130.github.io/Open-914/#structure), [curved panel study](https://tk0130.github.io/Open-914/#skins), [front hub and bearings](https://tk0130.github.io/Open-914/#front) or [rear disc and screws](https://tk0130.github.io/Open-914/#rear).

The [master assembly](cad/master/README.md) opens with 389 solids. The four brake assemblies sit outboard for inspection. The remaining 33 entries include alternative geometry and scans. The car is still in progress and physical fit remains unverified. See the [brake disc section drawings and dimensional sources](cad/discs/README.md).

## 1974 US 914-4 · engineering register

Open the [parts and modeling register](bom/README.md) for all ten catalog groups. Download the checkout and open [BOM.html](BOM.html) locally for search, applicability filters, source pages and CAD status. Both EC 1.8 L and GA 2.0 L are included. Catalog alternatives still require confirmation against the car.

### Front bumper and fender revision

[Compare the old and new front contours](cad/fenders/README.md) · [Left STEP](cad/fenders/FenderL.step) · [Right STEP](cad/fenders/FenderR.step) · [Isolate both fenders](https://tk0130.github.io/Open-914/#wings)

Inspect the [turn signal surround](https://tk0130.github.io/Open-914/#corner) and the [seven-piece front bumper](https://tk0130.github.io/Open-914/#bumper) in the master. The curved shell, rubber cap, guards, grilles and valance also have a [standalone STEP file](cad/fenders/Bumper.step). The existing hood is the reference for the lower shut line. All contour and fit measurements remain provisional.

### Front wheel bearings and grease seal · 914-4

[Individual CAD files and reference drawings](cad/front-bearings/README.md) · [Cutaway and exploded viewer](cad/front-bearings/index.html) · [Inspection sheet](cad/front-bearings/review.png)

These standalone studies cover the two front tapered bearings and the wheel seal. The seal references disagree on contact diameter. The 38 mm and 40 mm studies are alternatives for comparison. The installed position and physical fit remain unverified.

### R09 · US lighting, headlamp drives and exterior mirrors

[Combined FreeCAD](cad/chassis.FCStd) · [Combined STEP · 294 solids](cad/chassis.step) · [Detail guide](cad/detail.md)

[R09 geometry and evidence](cad/lighting.md) · [Lighting FreeCAD](cad/lighting.FCStd) · [Lighting STEP](cad/lighting.step) · [Headlamps closed](cad/headlights-closed.step) · [Headlamps raised](cad/headlights-raised.step)

[R08 guide and photo sources](cad/glazing.md) · [Glazing FreeCAD](cad/glazing.FCStd) · [Glazing STEP](cad/glazing.step) · [Regulators STEP](cad/regulators.step)

[R07 guide and photo sources](cad/trim.md) · [FreeCAD module](cad/trim.FCStd) · [Module STEP](cad/trim.step) · [Engine lid and grilles STEP](cad/engine-lid.step)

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
