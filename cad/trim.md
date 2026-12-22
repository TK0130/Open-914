# R07 · Bumpers, lower panels and engine lid

[FreeCAD module](trim.FCStd) · [Module STEP](trim.step) · [Engine lid and sides STEP](engine-lid.step) · [Complete FreeCAD](chassis.FCStd) · [Part register](../bom/README.md) · [Member map](trim-manifest.json)

Open the complete file, choose **Fit all** and toggle **BumpersModule**, **RockersModule**, **EngineLidModule** or **SideGrillesModule** with the space bar. Hiding EngineLidModule leaves both fixed strips beside the engine opening in place. The standalone file drops the Module suffix. All exports use the chassis coordinates. Only the images below move parts for inspection.

This configuration uses the through-1974 metal bumpers in chrome with US rubber guards, no headlamp washers, full slat horn grilles and the standard front apron. The separate fog-lamp plates, front spoiler, painted finishes and later bumper system remain alternatives. Check the actual car before choosing parts.

## Bumpers and aprons

![Front bumper above rear bumper](../docs/bumpers.png)

[PET 802-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=303) identifies both shells, guards, upper mouldings, rear plug and aprons. [PET 810-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=364) distinguishes the two grille inserts without additional headlamps. The [1974 front view](https://www.marshallgoldman.com/used-vehicle-1974-porsche-914-c-911/) shows the slat spacing, face openings, guard proportions and lower apron. The [yellow car](https://www.classic.com/veh/1974-porsche-914-20-4742918518-WqaV6jW) helps locate the corner wraps and shows the other lamp arrangement. The [rear view](https://smclassiccars.com/porsche/699096-1974-porsche-914-20-27797-miles-zambezi-green-ac-5-speed-center-console-ww.html) shows the wide plate recess, black upper strip, outboard guards and left exhaust exit. Photographs of surviving cars may show later repairs or accessories.

| Members | Features in the model | Confirm on the car |
|---|---|---|
| B01–04 | Offset-wall bumper bends, short edge folds, cap holes, pierced hollow guards and twin grilles with eight open slots each | Face crown, corner sections, mounting pads, guard spacing and washer option |
| B05–08 | Recess with side walls and four plate slots, split-height rubber cap, stud holes, tow opening and removable plug | Recess depth and corners, tow socket side and center, bracket offsets |
| B09–10 | Turned hems, slotted upper returns, front annular pressings and beads, rear vertical ribs and left outlet relief | Apron taper, cutouts, rib pattern, lower lip and muffler envelope |

## Rocker covers

![Right sill exploded for access](../docs/rockers.png)

B11L and B11R are the removable outer skins and B12L and B12R are their plugs in [PET 801-20, items 10 and 10/1](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=302). The [replacement panel photo](https://www.heritagepartscentre.com/us/porsche/914/body-panels.html) shows the long lower fold and offset opening. The [plug photo](https://pmbperformance.com/products/rocker-panel-jack-hole-plug-for-porsche-914-all-years) informs the rounded face and release relief. B12L and B12R use P302-25. S16 cross-references that same pair and the [existing accessory listing](../Accessories/Covers%20and%20plugs/readme.md).

The six holes per upper flange follow C10. The jack aperture center comes from C08. The cover also has two holes at each end and three lower slots. The cover, structural closure C07 and sill C10 remain independently selectable. The receiver, cap retention and rocker hardware require measurement. Never use this model to choose lifting points.

## Engine compartment

![Exploded engine lid, side grilles and splash tray](../docs/engine.png)

[PET 803-05](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=316) gives the grille, piping, hinges, four-cylinder rain tray and funnels. The [detached lid photograph](https://www.ebay.com/itm/256150881700) shows the solid forward skin, aft screen and support webs. [PET 801-20](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=300) identifies the paired fixed covers.

* B13 has a folded perimeter, five openings with turned edges, two underside channels, hinge slots in the mating leaves and aligned screen fixing holes. Its rear gap uses the same projected rear luggage opening as E08.
* B14–18 separate the center screen, leading edge protection, fixed side covers, side screens and piping. The three screens use actual pierced diamonds at a coarse display pitch. Mesh gauge, pattern, free area and lettering are unresolved.
* B19–21 include a ribbed tray with mounting ears, two bored drain funnels and two hinge leaves. Hose runs, springs, seals, latch, hinge pins, fasteners and body-side brackets remain open. The model does not simulate motion, drainage or cooling.

## Rebuild and verification

[Build order](rear.md#build-order) · [Generator](trim.py) · [Study dimensions in mm](trim-dimensions.json) · [Survey record](../docs/survey.md)

Run `cad/trim.py` in FreeCAD Python before [glazing.py](glazing.py). Use `--check` to test intersections without replacing CAD, or `--mesh` for preview data only. The full build compares 31 new solids with one another and with the 131 earlier members. It checks STEP labels, count, shape validity, volumes and centroids, then reopens the native module. See [numerical limits](detail.md).

The 31 members map to 29 distinct PET rows. The plugs and funnels each use a quantity-two row. All R07 dimensions are estimates or inherited layout references. Photos informed shape only. The models omit production compound curvature, some supports and attachment details. No fit, structural, impact, airflow or fabrication validation has been performed.
