# Front wheel bearings and grease seal · 1974 US 914-4

[Interactive review](index.html) · [Section sheet](review.png) · [Exploded bearings](exploded.png) · [US PET, plate 402-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=228)

These are individual replacement-part studies in local coordinates. PET calls for one inner bearing, one outer bearing and one seal per front wheel. The two seal models represent conflicting dimensional references for one position. They are mutually exclusive. The files do not define an installed hub stack or a preload setting.

| PET row | Porsche reference | Geometry | CAD | Checks |
| --- | --- | --- | --- | --- |
| P228-06 | 311 405 625 D | Inner bearing, 21 rollers | [STEP](Inner.step) · [FreeCAD](Inner.FCStd) | [24 solids](Inner.json) |
| P228-10 | 311 405 645 | Outer bearing, 14 rollers | [STEP](Outer.step) · [FreeCAD](Outer.FCStd) | [17 solids](Outer.json) |
| P228-13 | 311 405 641 B | Seal, 38 mm contact assumption | [STEP](Seal38.step) · [FreeCAD](Seal38.FCStd) | [3 solids](Seal38.json) |
| P228-13 | 311 405 641 B | Seal, 40 mm contact assumption | [STEP](Seal40.step) · [FreeCAD](Seal40.FCStd) | [3 solids](Seal40.json) |

![CAD sections and dimensional references](review.png)

Open `index.html` from disk. Choose **Assembled** to use the explode slider or isolate a component. The section view removes a quadrant for inspection. The CAD downloads contain intact parts. The cage is highlighted in gold for contrast. The native documents contain named solids with catalog metadata. Edit the generating scripts to change dimensions.

## Bearing references and construction

The [inner 914-4 application](https://www.aasesales.com/collections/porsche-924-928/products/g5i-s54-11c-102138) and [L45449 cross-reference](https://heavy-duty.fersa.com/es/as-l-45449-10.html) identify the inner series. The [outer 914-4 application](https://www.fvd.net/en-ch/shop/front-wheel-bearing-outer-914-4-8-69-7-76-311405645~p241530) and [BR1 interchange](https://www.finditparts.com/products/206356/cr-slash-skf-br1) support the outer series. Confirm the race markings on the actual car. No 914-6 kit or six-cylinder part rows were marked as modeled.

| Timken service reference | Bore d | OD D | Cone B | Cup C | Reference width T |
| --- | ---: | ---: | ---: | ---: | ---: |
| [L45449 / L45410](https://externalassets.unilogcorp.com/ASSETS/DOCUMENTS/ITEMS/EN/Timken_L45410_20N07_Specification_Sheet.pdf#page=5) | 28.999 | 50.292 | 14.732 | 10.668 | 14.224 |
| [LM11749 / LM11710](https://externalassets.unilogcorp.com/ASSETS/DOCUMENTS/ITEMS/EN/Timken_LM11749_20024_Specification_Sheet.pdf#page=5) | 17.463 | 39.878 | 14.605 | 10.668 | 13.843 |

Dimensions in mm, rounded for display. The model converts the drawing's inch values using 25.4 mm/in. The inner and outer bores have unrounded values of 28.99918 and 17.4625 mm. These decimal places describe the conversion only. See also the [inner catalog](https://cad.timken.com/item/tapered-roller-bearings-ts-tapered-single-/tapered-roller-bearings-ts-tapered-single-imperi-2/l45449-l45410) and [outer catalog](https://cad.timken.com/item/tapered-roller-bearings-ts-tapered-single-/tapered-roller-bearings-ts-tapered-single-imperi-2/lm11749-lm11710).

The local Z axis follows the spindle. Z = 0 is the small cone face. The cup extends from B − T to B − T + C. T measures from the cup back face to the large cone face. Cage overhang makes total axial extent larger. Both models are oriented alike in their individual files.

The supplier drawings establish the boundary dimensions and roller counts. Roller axes, end radii, the rib profiles and cage rails were scaled from their vector sections. Each roller and both raceway generators converge at a common apex. The guide relief, pocket tooling clearances and edge blends are modeling assumptions. Roller crown, microscopic end relief, actual fit classes, cage retention, material properties, lubrication and loads have not been reconstructed. The slider illustrates component separation only.

![Exploded cup, cage with rollers and cone](exploded.png)

## Seal discrepancy

[914Rubber](https://914rubber.com/wheel-bearing-seal-front) lists the application. The [DPH catalog, entry 35480](https://www.mmintercom.com/upload/catalog/product/57425/dph%20-%20oil%20seals.pdf#page=55) lists 38 × 52/58 × 8.5 mm. The [disc-brake seal listing and two photographs](https://www.aircooledshop.com/TYP3Parts/FRONT-AXLE---STEERING-VW-Typ3/front-wheel-bearing-seal-disc-brake.html) give 40 × 52/58 × 8.5 mm. These references may use different conventions for the free lip and shaft. Both models retain the 52 mm land, 58 mm flange and 8.5 mm width, with Z = 0 at the flange face. The two lip diameters are competing assumptions, not confirmed production variants.

Both reconstructions include an estimated elastomer profile, a separate embedded case and a toroidal spring envelope. No spring winding or compressed rubber behavior is modeled. Measure the actual spindle running surface, hub counterbore, flange depth and the original seal markings before resolving this row. Confirm whether the supplier reports shaft diameter or relaxed lip diameter.

## Verification and limits

The build checks solid validity, representative roller tangency, race intersection volume and separation from the cage and neighboring roller. Rotational repetition makes each pocket equivalent. It reopens both formats and checks the diameters and widths. The STEP comparison also checks product labels, per-solid volume within 0.1 mm³ and centroid within 0.001 mm of the source file.

[Section data](profiles.json) come from intersecting each saved FreeCAD model with an axial plane. The dots show 30 checks per bearing on selected straight drawing segments at 20%, 50% and 80% of their lengths. The largest point-to-edge difference was below 0.001 mm for each bearing. The same drawing informed construction, so this checks transcription and section placement only. Neither these results nor the file interchange checks establish a manufacturing tolerance, serviceability or fit on a particular vehicle.

## Rebuild

Run from the repository root. FreeCAD 1.1 supplies the CAD interpreter. Blender 3.5 renders the meshes. The board script uses Python with Pillow and the Windows Segoe UI and Consolas fonts.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
$d = 'cad/front-bearings'
& $fc "$d/build_parts.py"
& $fc "$d/profiles.py"
python "$d/viewer.py"
blender --background --factory-startup --python-exit-code 1 --python "$d/studio.py" -- Inner_cut Outer_cut Seal40_cut Inner_exploded Outer_exploded
python "$d/board.py"
python scripts/tracker.py
python scripts/verify.py
```

