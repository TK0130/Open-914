# Earlier assemblies and project history

[Current CAD, accuracy policy and contributions](../README.md)

These downloads describe earlier geometry. Use the current master for the latest revisions. All geometry is provisional until verified against an original part.

### R09 · US lighting, headlamp drives and exterior mirrors

[Combined FreeCAD](../cad/chassis.FCStd) · [Combined STEP · 294 solids](../cad/chassis.step) · [Detail guide](../cad/detail.md)

[R09 geometry and evidence](../cad/lighting.md) · [Lighting FreeCAD](../cad/lighting.FCStd) · [Lighting STEP](../cad/lighting.step) · [Headlamps closed](../cad/headlights-closed.step) · [Headlamps raised](../cad/headlights-raised.step)

[R08 guide and photo sources](../cad/glazing.md) · [Glazing FreeCAD](../cad/glazing.FCStd) · [Glazing STEP](../cad/glazing.step) · [Regulators STEP](../cad/regulators.step)

[R07 guide and photo sources](../cad/trim.md) · [FreeCAD module](../cad/trim.FCStd) · [Module STEP](../cad/trim.step) · [Engine lid and grilles STEP](../cad/engine-lid.step)

[Exterior guide and photo sources](../cad/exterior.md) · [Exterior FreeCAD](../cad/exterior.FCStd) · [Exterior STEP](../cad/exterior.step) · [Roof only](../cad/roof.step)

[Upper body guide and sources](../cad/upper.md) · [Upper FreeCAD](../cad/upper.FCStd) · [Upper STEP](../cad/upper.step)

[Rear assembly preview](rear.png) · [Rear FreeCAD](../cad/rear.FCStd) · [Rear STEP](../cad/rear.step) · [Rear module and references](../cad/rear.md)

[Front module guide](../cad/front.md) · [Front module · FreeCAD](../cad/front.FCStd) · [Front module · STEP](../cad/front.step) · [Suspension references and underside](../cad/front.md)

![R09 body with the pop-up headlamps deployed](raised.png)

The assembly contains **294 solids** across eight modules. R09 fits the US sealed beams, actuators, amber indicators, round markers, wraparound rear lamps and both mirrors. The convex passenger mirror was optional. The complete CAD file opens with the [headlamps closed](chassis.png). The [lift study](../cad/lift-checks.json) records nine sampled positions. The pivot geometry is provisional.

See the [exploded lamp](headlamp.png), [lift mechanism](lift.png), [front lenses](signals.png), [rear lamp](tail-lamp.png) and [mirror](mirror.png). The [evidence guide](../cad/lighting.md) distinguishes published lamp dimensions, photo estimates and areas requiring measurement.

R08 added 80 solids covering 50 catalog rows. The six clear panes include a laminated windshield, an unheated rear window and two fixed triangles. The manual scissor lifts are shown with both windows raised. See the [windshield stack](windshield.png), [rear window and targa trim](backlight.png), [right door assembly](door-glass.png) and [regulator detail](regulator.png).

R07 added 31 parts across 29 catalog rows. See the [rear view](tail.png), [front and rear bumpers](bumpers.png), [rocker and jack cover](rockers.png) and [exploded engine lid](engine.png). The modeled car has chrome bumpers, US guards, full slat horn grilles and the standard front apron.

Toggle **EngineLidModule** to expose the engine bay while leaving the side grilles installed. See the [underlying structure](structure.png). Open the complete FreeCAD file and toggle **RemovableRoofModule** to remove the top. See [the shell with lids, doors and roof hidden](open.png), [inside the door](door.png), [both lid undersides](lids.png) and [the exploded roof](roof.png).

The [BOM](../bom/README.md) includes links to individual modules and the combined assembly. The 1974 US front fenders are supplement items S25 and S26 pending part-number confirmation.

The upper body includes the [slotted cowl, windshield surround and A-pillars](cowl.png), [targa bar and rear window seat](targa.png) and [rear wheelhouses](arches.png).

The [upper-body guide](../cad/upper.md) separates workshop dimensions from photo-based estimates. The [exploded seat hinge](seat.png) shows one of four assemblies. [Detail notes](../cad/detail.md) cover the new sill stampings, removable tunnel lids, tow point, console and shock reinforcements, lamp returns and rear lid pivots.

The rear module adds rising longitudinals, inner and outer console regions, engine carrier seats, asymmetric engine shelves, the right battery support, rear shock towers and a stepped luggage pan. Bumper supports, most closure hardware and moving suspension parts remain open.

[Center module · FreeCAD](../cad/center.FCStd) · [Center module · STEP](../cad/center.step) · [Center dimensions](../cad/README.md) · [Modeling plan](method.md) · [Measurement record](survey.md)

**The assemblies are estimated studies.** They are unsuitable for fabrication, lifting, drilling or alignment. The nominal inspection spans alone cannot locate suspension pickups. The register includes unavailable and unmodeled parts. The availability notes below apply to the original project listings.

## Original project notes

Soon to be open source library of mechanical parts compatible with the Porsche 914. The goal is to make it easier to work on this car and to give information on any oddball parts that may not be clearly documented elsewhere.

As I restore my porsche 914 I will be uploading any parts I design here for others to use. I do plan to monetize the models at first to recover my NRE costs but once that is done I will be open sourcing all the models.

If a part is listed, that means I have a cad model of it. Once I sell enough of each part to make it worth my time, I will post the CAD models (and continue to sell the part.)

[Original 914World discussion](http://www.914world.com/bbs2/index.php?showtopic=373128)
