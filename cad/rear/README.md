# Rear fenders and trunk · 1974 US 914-4

The [current rear bumper](../tail/README.md#rear-bumper) uses this study's upper pad with additional relief for the plate and lamp pockets. RearPad and RearSet preserve the earlier profile. The Open914 checks below use the installed revision.

[Inspect the complete rear view](https://tk0130.github.io/Open-914/#trunk) · [Both quarters](https://tk0130.github.io/Open-914/#quarters) · [Lid and inner frame](https://tk0130.github.io/Open-914/#deck)

**Image reference CAD. Assume inaccurate geometry until measured.** These are study solids in the master coordinate system, with X aft, Y right and Z up in millimeters. The left quarter mirrors the right. Confirm both sides independently on an original car.

[![Old and new quarter and trunk surfaces at matching angles](review.png)](https://tk0130.github.io/Open-914/#trunk)

| Item | CAD key | FreeCAD | STEP |
| --- | --- | --- | --- |
| Driver side quarter | E02L | [Left](QuarterL.FCStd) | [Left](QuarterL.step) |
| Passenger side quarter | E02R | [Right](QuarterR.FCStd) | [Right](QuarterR.step) |
| Rear luggage lid and inner pressing | E08, E09 | [Lid](Deck.FCStd) | [Lid](Deck.step) |
| Rear bumper rubber top | B06 | [Top](RearPad.FCStd) | [Top](RearPad.step) |
| All five replacement solids | | [Rear set](RearSet.FCStd) | [Rear set](RearSet.step) |

### Contours and sources

The [rear view](https://www.beverlyhillscarclub.com/galleria_images/15342/15342_p6_l.jpg) shows the outer seams spreading toward the lamps and the narrow painted ends above the red lenses. The [three-quarter view](https://img.jamesedition.com/listing_images/2023/10/23/22/04/44/79f17d1e-6b0d-4925-b522-57b6a4d43df3/je/1100xxs.jpg) shows how the shoulder rolls into the side wall and how the lower edge rises toward the bumper. Compare the [1974 trunk opening](https://topclassiccarsforsale.com/uploads/photoalbum/1974-porsche-914-20-27797-miles-zambezi-green-ac-5-speed-center-console-ww-11.jpg) and [another rear view](https://smclassiccars.com/uploads/postfotos/1974-porsche-914-20-27797-miles-zambezi-green-ac-5-speed-center-console-ww-4.jpg). The reference cars differ in trim, racks, bumpers and possible repairs.

The quarter and lid share a guide for width and elevation. The arch rolls inward at the edge. A shallow finger recess runs out at the door cut. The shoulder rises above the axle, then descends into a radiused lamp opening. The lid has a changing transverse crown. Its inner pressing has a tapered perimeter, three openings, diagonals, hinge slots and a latch cut. The rubber top slopes toward the existing chrome shell and wraps into the lower quarters.

At X 1940 and 2730, the previous fender crest was level at 638 mm. In the revised CAD it falls from 646.1 to 609.9 mm. The lid widens from 1404.8 to 1517.6 mm between those stations. The projected gap at nine transverse sections is about 4 mm. These are [CAD measurements](profiles.json), including display tessellation error. The gap, 1 mm skin construction, folded edges, side-specific attachments, fasteners, latch and hinge locations still need physical evidence. The lamp assemblies, chrome shell, valance and supporting structure retain earlier geometry. The study excludes lid movement and seal compression.

### Wheel opening check

The [construction photograph](https://cdn.elferspot.com/wp-content/uploads/2023/08/14/1974-porsche-914-7-scaled.jpeg?class=xl) supplied the rear wheel opening trace. The [independent side view](https://barrettjacksoncdn.azureedge.net/staging/carlist/items/Fullsize/Cars/234440/234440_Side_Profile_Web.jpg) provided a second set of 16 landmarks. Both use the [existing hub picks and 2450 mm wheelbase normalization](../review/outer/traces.py). [profiles.py](profiles.py) projects the actual tessellated panel and finds the shortest distance between each pick and the lower silhouette.

| Mean distance in photo pixels | Previous | Revised |
| --- | ---: | ---: |
| Construction image | 9.813 | 0.506 |
| Independent image, 1000 × 667 | 6.769 | 1.430 |

Camera perspective, ride height, manual picks and registration limit this check. It does not establish a millimeter tolerance, transverse curvature or interchangeability. [Submit original-part measurements](../../CONTRIBUTING.md).

### Checks and regeneration

The [closed assembly check](interference.json) found zero overlaps above 0.01 mm³ in 60 bounding-box candidates. The [interchange report](curves.json) records native and STEP comparisons for the separate files, rear set and full master.

Four of 15 adaptive volume checks exceed the 0.1 mm³ comparison limit. E09 differs by 0.139 mm³ in the separate lid and rear set and 0.120 mm³ in the master. The master B06 difference is 0.122 mm³. These flags remain in the report. The largest difference is below one part per million of the affected solid's volume. The [independent surface check](surfaces.json) pairs faces by their 3D edges and samples the underlying surfaces in both directions. The samples matched within 0.001 mm across all 100 frame faces, 118 original pad faces and 137 revised master pad faces. This check excludes unsampled trim deviations. Neither check establishes real-world fit. Use the native files as the working reference.

Use FreeCAD 1.1 with NumPy, Python with Pillow, NumPy and cadquery-ocp-novtk 8.0.1.1.0, and Blender 3.5. The review sheet uses Windows fonts. Run from the repository root. See the [master guide](../master/README.md) for browser and STL generation.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/rear/rear.py wing lid frame pad
& $fc cad/rear/check.py before preview audit
& $fc cad/rear/export_rear.py
& $fc cad/master/make_master.py step
python cad/rear/mass.py
& $fc cad/rear/surfaces.py
python cad/rear/profiles.py
blender --background --factory-startup --python-exit-code 1 --python cad/rear/studio.py -- Before After OldSide Side
python cad/rear/board.py
```
