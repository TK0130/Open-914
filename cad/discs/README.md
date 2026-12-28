# Disc brakes · 1974 US 914-4

[Inspect the front hub and bearings](https://tk0130.github.io/Open-914/#front) · [Inspect the rear disc and screws](https://tk0130.github.io/Open-914/#rear) · [Check results](checks.json) · [Rear pads and retaining hardware](../ga/README.md#rear-brake-hardware) · [Caliper and wheel conflict](../ga/README.md#rear-caliper-trial)

| PET row | Reference | Model | Files |
| --- | --- | --- | --- |
| [P254-18](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=254) | 411 407 075 B | Late front disc with integral bearing hub | [FreeCAD](FrontDisc.FCStd) · [STEP](FrontDisc.step) |
| [P258-06](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=258) | 914 352 401 10 | Rear disc, 72.5 mm height in master | [FreeCAD](RearDisc.FCStd) · [STEP](RearDisc.step) |
| P258-06 | Same part number | [79.5 mm height alternative](https://tk0130.github.io/Open-914/#rearalt) | [FreeCAD](RearAlt.FCStd) · [STEP](RearAlt.step) |
| P258-07 | 900 013 037 02 | M6 × 12 countersunk screw, two per rear disc | [FreeCAD](Retainer.FCStd) · [STEP](Retainer.step) |

![Section through the front rotor, rear disc and screw detail](review.png)

## Evidence and uncertainty

All dimensions are in millimeters. Local Z starts at the inboard friction plane and increases toward the wheel. Overall height includes the front cap boss. Use the scripts to edit the geometry. The individual files contain named solids.

* The [Sebro catalog, page 3](https://jenniskens.livedsl.nl/Technical/Tips/Files/Sebro%20disks_PORSCHE.pdf#page=3) gives a 281 × 11 front disc with 92.2 overall height and a 282 × 9.5 rear disc with 72.5 height. The [late front listing](https://partworks.de/1x-Bremsscheibe-fuer-PORSCHE-914-1-7-1-8-2-0-73-76-411407075B) helps distinguish the four-lug front hub from the earlier type. Both patterns use four wheel holes on a 130 pitch circle.
* The [rear listing](https://partworks.de/1x-Brake-disc-for-PORSCHE-914-1-7-1-8-2-0-91435240110) gives 79.5 for the same reference. The separate model varies the hat height by 7.0. Neither the datum convention nor a physical variant has been established. Measure the offset to the wheel mounting face before selecting a model. The 90 rear center bore and the brake envelope do not establish caliper alignment.
* [Front face](https://pmbperformance.com/cdn/shop/files/914-late-front-faceweb_1200x1200.png?v=1765559117) and [oblique view](https://www.design911.co.uk/uploads/products/8adc3747-74f2-4498-aed2-9998fd279377/411407075B-1_1.jpg) informed the stepped register, cap lip, relief and hat profile. The [bearing studies](../front-bearings/README.md) set nominal cup diameters of 50.292 and 39.878. Cup depth, fit allowance, seal position, wall sections, fillets and the wheel mounting plane are estimates. The M14 × 1.5 front threads use 12.5 tap-drill holes.
* On the [rear photo](https://b3cf687fb16d8807c019-0ed8db0a46e14049c19fe7e32639e097.ssl.cf2.rackcdn.com/R91435240110.jpg), the two opposite wheel-hole pairs define the center and two scale axes. Taking the first wheel hole as 0°, the model approximates two countersinks at −55° and 125° and two smaller holes at 45° and 225°, all at radius 70. Perspective, edge shadows and unknown manufacturing differences limit this estimate. Hole diameters, screw head profile, recess, seating depth and 90° seat are provisional. The screw shank represents the major diameter.

## Checks and limits

[rotors.py](rotors.py) reopens each native file, checks the solid and exports a STEP file with a round-trip check. It also records 51 common-volume tests. The front rotor is compared with 41 bearing components and each three-piece seal option independently. The rear disc at each height is checked against two screws. All 51 intersections report zero volume at the recorded precision. The cutaway shows the 40 mm seal for illustration. Both seal options are hidden in the default master.

The tests check digital interference only. They cannot establish bearing retention, preload, thread engagement, material strength, runout, clearances or original manufacturing tolerances. These studies are unsuitable for machining or brake service decisions without measurement and engineering validation.

## Reproduce from the repository root

Use FreeCAD 1.1, Blender 3.5 and Python with Pillow. The review sheet uses Windows Segoe UI and Consolas fonts.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
New-Item -ItemType Directory -Force build
& $fc cad/discs/rotors.py
& $fc cad/discs/illustrate.py
blender --background --factory-startup --python-exit-code 1 --python cad/front-bearings/studio.py -- Front_whole Front_cut Rear_whole Screw_whole Rear_cut
python cad/discs/board.py
```
