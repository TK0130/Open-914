# Front axle and steering · 1974 US 914-4

[FreeCAD](FrontAxle.FCStd) · [STEP](FrontAxle.step) · [Complete front axle](https://tk0130.github.io/Open-914/#frontaxle) · [Installed steering column](https://tk0130.github.io/Open-914/#columnfit)

![Front axle, wheel controls, spindle, steering column and joint details](review.png)

The service file contains 75 new solids and the revised front pan F01. The master also supplies the two combined hubs and rotors, their bearings, the wheels and surrounding shell. The two front wheels rotate on stub axles integral to the struts. Drive is at the rear.

**Static photo reconstruction.** Every position below is in mm in the existing model. X increases rearward, Y to the right and Z upward. The positions establish a repeatable assembly for review. Do not use them for machining, wheel alignment, steering repair or suspension fabrication. No steering sweep, bump travel, spline engagement, load, strength or fatigue calculation has been validated.

## Inspection views

| View | What to inspect |
|---|---|
| [Front suspension](https://tk0130.github.io/Open-914/#suspension) | 33 solids. Look underneath the boxed wishbones at the ball joint nuts and follow the torsion bars through the pivot tubes. |
| [Left spindle and hub](https://tk0130.github.io/Open-914/#spindle) | 54 solids including the existing brake disc and tapered roller bearings. Use Explode to see the stepped shaft, keyway, washer and clamp nut. |
| [Steering gear](https://tk0130.github.io/Open-914/#rack) | 19 solids. The clevises, pivot bushes, outer joints and retaining bands are separate parts. |
| [Wheel to tie rods](https://tk0130.github.io/Open-914/#steering) | 42 solids. Follow the steering input from the driver to the rack and compare both tie rods. |
| [Steering column](https://tk0130.github.io/Open-914/#column) | 23 solids. Inspect the flexible disc, intermediate shaft, two Cardan joints and four-hole mounting bracket. |
| [Universal joint](https://tk0130.github.io/Open-914/#universal) | The yokes and cross share the complete joint number. Rotate and explode to see the perpendicular trunnions. |
| [Wheel and controls](https://tk0130.github.io/Open-914/#handwheel) | The four-spoke wheel, horn pad, turn and wiper levers, column tube and retention details. |

## Basis for the geometry

* **Suspension.** The US catalog shows the [front axle](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=222) and the [late strut and hub](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=225). The [complete assembly](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/961170-porsche-914-front-suspension-assembly-cheap.html), [stripped wishbones](https://zyyz.com/motorsport/project_914_03_25.htm) and [restored 1973–76 struts](https://www.ebay.com/itm/375406486173) guide the forged arm, diagonal brace, hose tab and covers. The two 17.9 mm torsion bars use the catalog diameter. The [76 mm caliper spacing](https://pmbperformance.com/pages/tech-tips-tech-tips-decoding-the-vintage-porsche-strut-jungle-1965-1989) is nominal. Ear orientation, thickness and caliper offsets are inferred. Calipers are still missing.
* **Wheel ends.** The strut axis passes through the modeled hub centre at X −510 and Z 150 in side view and reaches the existing upper seat at X −455, |Y| 543, Z 556. Each spindle has 28.96 and 17.42 mm journals for the [existing bearing bores](../front-bearings/README.md). These are modeling clearances, not bearing-fit specifications. Verify shoulder radii, seal lands, runout, dust-cap depth and thread direction against the original spindle. Screw threads and spline teeth are omitted. The top support and cartridge are simplified service envelopes.
* **Steering.** See the catalog's [rack and joints](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=229), [column and wheel](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=237) and [combined switch](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=427). The [loose rack](https://i.ebayimg.com/images/g/BTEAAeSwiwppdmhD/s-l1200.jpg), [column](https://www.ebay.com/itm/364906255694) and [four-spoke reference](https://www.early911sregistry.org/forums/showthread.php?166488-FS-380mm-911-914-Steering-Wheels-and-Batwing-Horn-Button) inform the shapes. The 380 mm wheel is one assumed hard-rubber configuration. The Porsche horn-pad row P238-23 has no dedicated number. The switch housing omits ignition components and wiring. Rack teeth, stops and internal bushings are outside this study.
* **Body interfaces.** F01 now has a provisional inclined 78 mm clearance opening for the steering shaft and bellows. The earlier pan is retained in the [chassis study](../review/chassis/Structure/Structure.FCStd). The intermediate shaft uses the existing left opening in U18. The joint centres are (−161, −281, 350) and (24, −378, 468). The assembled position is an estimate. The dash carrier, bearing bracket support, coupling hardware, front pivot bushes and many mounting fasteners remain outstanding.
* **Variant choices.** Catalog plate 401-00 explicitly identifies P223-40 and P223-43 as 914-4 wishbones. The register now includes them for both four-cylinder engines and retains the 914-6 pair outside the working list. Other alternatives include the Boge insert, wedge pin, rack linkage and universal joint revisions. The selected numbers are study references pending chassis-number and part-marking confirmation.

## Validation

The [interference report](interference.json) contains 402 candidate pairs in the straight-ahead pose, including all pairs of new members whose boxes overlap and nearby active parts. It skips disjoint boxes and records contact within 0.0001 mm on a bounding axis as zero volume. Other candidates use solid intersections. No positive common volume was found. The pan change removes material, so it is checked against the new components and does not trigger a fresh audit of unrelated old panels. The [previous rear wheel conflicts](../fitments/README.md#wheels-and-brakes) remain open.

The generators reopen native and exchange files. [Adaptive integration](exchange.json) and [independent surface checks](surfaces.json) preserve the flagged results for the lower joint cross. Its volume calculations differ by about 0.302 mm³, exceeding the 0.1 mm³ comparison limit. The sampled supporting surfaces agree within 0.001 mm between files. This is a file conversion check only.

For a useful [fit report](https://github.com/TK0130/Open-914/issues/new), include the build date, part markings, measuring method and uncertainty. Priority measurements are the journal shoulders from the seal face, the signed angle between steering arm and spindle, the front and rear pivot centres, the rack centreline height and the joint centres relative to the column bracket.

## Rebuild

Run from the checkout root using the [master dependencies](../master/README.md). The component scripts write intermediate B-reps under build. Regenerate the master after the standalone export, then check the installed assembly.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/axle/corner.py
& $fc cad/axle/arms.py
& $fc cad/axle/steering.py
& $fc cad/axle/column.py
& $fc cad/axle/save.py
```

After the master and meshes are built, use Blender 3.5 and Python with Pillow and Windows fonts for the review image.

```powershell
blender --background --factory-startup --python-exit-code 1 --python cad/axle/studio.py -- Front Wheel Frame Post Stub Cross Arm Rack Leg
python cad/axle/board.py
```
