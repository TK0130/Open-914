# Removable rocker covers · 1974 US 914-4

[FreeCAD assembly](Rockers.FCStd) · [STEP assembly](Rockers.step) · [Both covers](https://tk0130.github.io/Open-914/#rockers) · [Left longitudinal](https://tk0130.github.io/Open-914/#leftsill) · [Right longitudinal](https://tk0130.github.io/Open-914/#rightsill)

![Left rocker separated from its longitudinal, jack receiver and cap, both loose panels and three sets of hardware](review.png)

The separate assembly contains 33 solids per side. Each side has a cover, a jack cap, two mating sheet-metal parts and 29 hardware components. The installed views add the existing inner longitudinal C06, jack tube C08 and reinforcement C09. Use **Explode** to separate the parts. The offsets are for inspection only.

**Fit is unverified.** The covers, caps, spacers and expansion rivets are image reference CAD. The mating sheet metal and other hardware remain crude placeholders. All dimensions below describe the model in millimetres. Do not use them as drill coordinates, jack ratings or production dimensions.

## How the covers were reconstructed

The [loose pair](https://i.ebayimg.com/images/g/L2gAAOxyHIlTbrHR/s-l1600.jpg) and [second angle](https://i.ebayimg.com/images/g/Ly0AAOxyHIlTbrHN/s-l1600.jpg) show the broad outer face, sloping ends, shallow scallops, three bottom holes, jack recess and narrow rear return. Compare the [replacement outer cover](https://www.design911.co.uk/p/door-sill-outer-cover-porsche-914/) and the [installed black rocker](https://davidsclassiccars.com/images/full/documented-with-maintenance-records-and-original-window-sticker-3.jpg). Reproduction parts and restored cars can differ from factory sheet metal.

The earlier assembly started both panels at X 70.8 and trimmed the original long blanks at X 1572. That left a gap at the front and removed a lower mounting hole. B11L and B11R now span X −155 to 1570, using the existing fenders as endpoints. Each cover has a 1 mm folded section, dropped top shelf, raised end ledges, lower lip with five drainage scallops and a tapered depression around a 38 × 38 opening. The ends clear the lower A-pillar and jack support. The right and left covers share a mirrored section. Verify any production differences between sides.

The [jack plug photos](https://pmbperformance.com/products/rocker-panel-jack-hole-plug-for-porsche-914-all-years) show the hollow square socket, ribs and shallow face marking. B12L and B12R retain the earlier hollow socket and webs and add the interrupted face detail. The cap opening follows the existing tube centre at X 1225.8, Z 76. On this model that is about 80% of the cover length from the front. The apparent position varies in the loose-panel photos. Measure it on the car before changing the welded receiver or cutting a panel.

## What holds each panel in place

The [catalog rows](../../bom/README.md) on plate 801-20 supply the part numbers, counts and nominal screw sizes. A [mounting discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/1159-mounting-rocker-panels.html) describes the fastener directions on a replacement panel. [Expansion rivets](https://914rubber.com/expansion-rivets-black-or-clear) and [end spacers](https://914rubber.com/spacer-for-rocker-panel-and-valance) provide additional references.

| Location | Parts per side | Catalog position | Assumed X stations |
|---|---|---|---|
| [Upper edge](https://tk0130.github.io/Open-914/#sillpin) | Six black rivets, each with a split sleeve and a drive pin | 11 | 135, 326, 517, 708, 899, 1090 |
| [Wheel openings](https://tk0130.github.io/Open-914/#sillend) | Two sets of 4.2 × 19 tapping screw, washer, spacer and speed nut | 12–15 | −111, 1511 |
| [Lower return](https://tk0130.github.io/Open-914/#sillbase) | Three sets of M6 × 12 screw, flat washer and toothed washer | 16–18 | 61, 609, 1122 |

C10 now has six aligned rivet holes. C07 has three lower clearance holes. The old chassis study is preserved. The pin and sleeve share one assembly number. Washer rows P302-30 and P302-37 represent one finish selection each. Alternative finishes are left out of the assembled count. Screw threads, lower captive anchors, deformation and retention forces are omitted. A 1 mm allowance between each end spacer and washer represents a body tab that still needs to be modeled and measured.

## Checks and remaining measurements

* [Closed-position checks](check.json) cover 174 candidate pairs on both sides. Touching bounds within 0.0001 mm are treated as zero overlap. The other candidate pairs use a solid intersection. No positive common volume was found.
* With each cap removed, a 22.225 mm square passes through the modeled opening, reinforcement and tube. This is a geometric access check only. Inspect the [receiver](https://tk0130.github.io/Open-914/#jackpoint) separately.
* The shortest cover-to-tire distances are 55.3 mm front and 57.1 mm rear with the wheels straight in the current pose. Steering, suspension travel and body flex are untested. The [existing rear wheel conflicts](../fitments/README.md#wheels-and-brakes) involve other structural parts.
* To [report a measurement](https://github.com/TK0130/Open-914/issues/new), include the side, model year, original or reproduction status and measuring tool. The most useful checks are the distance from each wheel-arch end to the jack centre, the six rivet centres, the three screw centres, the return depth at each end and a traced cross section at the door midpoint.

## Rebuild

Run from the checkout root with the [master prerequisites](../master/README.md). The existing master metadata supplies the names and colors of reused components. The native export reopens the saved document and checks each STEP solid.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/rockers/cover.py
& $fc cad/rockers/mounts.py
& $fc cad/rockers/save.py
```

Follow the [master build](../master/README.md) to install the assembly, run the checks and make the viewer meshes. To regenerate this sheet after tessellation, use Blender 3.5 and Python with Pillow and Windows fonts.

```powershell
& $fc cad/rockers/check.py
blender --background --factory-startup --python-exit-code 1 --python cad/rockers/studio.py -- Cover Back Explode Receiver End Bolt Rivet
python cad/rockers/board.py
```
