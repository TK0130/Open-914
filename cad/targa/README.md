# Late removable targa top

[Top](https://tk0130.github.io/Open-914/#targa) · [Underside](https://tk0130.github.io/Open-914/#roofunder) · [Installed with glass and bar](https://tk0130.github.io/Open-914/#roofline) · [FreeCAD](Targa.FCStd) · [STEP](Targa.step)

**All nine parts are image reference CAD.** No original roof has been measured or scanned for this revision. Do not use these files as hole templates, tooling surfaces or proof that a seal fits. The [master](../master/README.md) uses this assembly. The earlier [roof study](../roof.step) remains available for comparison.

[![Previous and revised panels, underside, exploded assembly and profile](review.png)](https://tk0130.github.io/Open-914/#roofunder)

## What changed

The old roof ended near the front of the roll bar. Its centerline stayed level along the length of the car. The new shell extends over the bar, bends in both directions and turns down in two steps above each window. Two hollow cross rails carry four flat mounting pads. The recessed liner clears the pads. The rear gasket now travels with the top and turns forward at each side.

The [workshop supplement on roof changes](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=97) distinguishes the later rails and seals from the earlier assembly at chassis 473 29 26222. The [seal notes](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=98) describe an extra window lip and a wider contact covering at the rear. The [PET illustration 811-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=367) and [parts list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=368) identify the components.

| Key | PET position and number | Modeled detail and limits |
| --- | --- | --- |
| E10 | 1 · 914 563 901 11 | Crown, drip edges, bows, latch pads, fastener recesses and central wedge seat. Wall thickness, radii and drilling centers are estimates. |
| E11 | 2 · 914 563 321 13 | Curved lining with cutouts at the four pads. The tracked listing covers EC. Confirm applicability on GA cars. |
| G39 | 14 · 914 563 077 11 | Hollow rear bulb, fixing web and two short returns. The number comes from the workshop supplement. The late PET row P368-57 has a substitution note and no number in the extracted number field. Flocking is omitted. |
| E14L / R | 15–16 · 914 563 203 / 204 10 | Two rear retaining strips with 13 holes in total. The center fixing is assigned to the left strip. The split and pitch are provisional. |
| E12L / R | 18 · 914 531 865 / 866 10 | Folded upper window channels with four screw seats each. The older study associated these keys with the rear strips. |
| E13L / R | 20 · 914 531 185 / 186 10 | Hollow profiles with two wiping edges. No material or deformation model. |

The [loose roof underside](https://forums.pelicanparts.com/uploads26/IMG_76571684200512.JPG) shows the narrow front rail, center pad, inset lining and long overhang behind the rear bow. The [installed corner](https://smclassiccars.com/uploads/postfotos/1974-porsche-914-20-convertible-blue-rwd-automatic-20-2.jpg) and [overhead view](https://www.heritagepartscentre.com/media/amasty/blog/uploads/2022/November/Eva_Resto_Visit/EVA_Resto_914_orange_aerial_view.jpg) guide the drip edge and coverage of the bar. Compare the [upper channel](https://www.fvd.net/en-us/shop/roof-seal-attaching-rail-left-upper-914-70-76-91453186510eq-91453186510~p315930), [window seals](https://914rubber.com/targa-top-to-window-seal-set-4291) and [rear seal](https://914rubber.com/rear-targa-seal). Reference photos may show replacement parts or other years.

## Shape and fit checks

[Section samples](dimensions.json) use the tessellated shell in the car frame, in mm. X increases toward the rear. The modeled panel measures about 856 × 1,314 mm in plan, up from 682 × 1,300 mm. At the center, the highest point is near X 1,010. The surface falls approximately 12 mm at the front and 25 mm at the rear. The nominal panel wall is 4.6 mm. These are design choices.

In the [side photograph](https://barrettjacksoncdn.azureedge.net/staging/carlist/items/Fullsize/Cars/234440/234440_Side_Profile_Web.jpg), the visible roof runs from about pixel 445 to 636. The wheel centers span 584 pixels. Scaling by the model's 2,450 mm wheelbase projects the old roof to 163 pixels and the new one to 204 pixels. **The revised roof still reads about 13 pixels longer than the 191-pixel reference.** Perspective, lens distortion and the depth difference between wheels and roof affect that comparison. The model currently prioritizes covering the existing bar and trim. A measured front-to-rear chord would resolve this uncertainty.

![Two CAD sections through the door glass, side channel, roof and rear seal](sections.svg)

The [cut sections](sections.svg) use the same scale on both sides. The left cut crosses the right window at the high point of the roof. The right cut is 70 mm off center, clear of the central screw. Both are taken from the solids, including the existing glass, roll bar and trim.

[33 interference checks](interference.json) found no overlapping volume among the candidate pairs. [Minimum gaps](clearances.json) are local distances in the stationary model. The window lips clear the raised glass by 0.19 mm, the gasket clears its retainers by 0.05 mm and the bar covering by 0.25 mm. The front edge still sits 1.67 mm from the [revised header seal](../windshield/README.md#windshield-surround). None of this establishes contact pressure, weather tightness or latch travel.

**Still missing** are the working catches, screws, inserts, front padding and locating wedge. The shell includes seats for the hardware. To help validate it, measure the centerline chord and rise above a straightedge, width at both bows, latch-hole spacing and the distance from the rear bow to the trailing edge. Include the year, a photo of the endpoints and any evidence of repairs in a [fit report](../../CONTRIBUTING.md).

## File checks and reproduction

The native and STEP sets reopen as nine solids. The [adaptive mass audit](mass.json) flags a shell volume difference of about 0.13 mm³ in 7.12 million mm³, above the project's absolute 0.1 mm³ threshold. The [independent surface check](surfaces.json) compares all 253 shell faces in both directions. The largest sampled edge and surface differences are below 0.001 mm. These checks concern file interchange only.

From the repository root, use the [master build dependencies](../master/README.md#rebuild-and-check), Pillow and the fonts listed in [board.py](board.py). The OCP bindings can be installed in the Python environment or in `build/outer-ocp`.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/targa/panel.py
& $fc cad/targa/assembly.py export preview before audit
& $fc cad/targa/clearance.py
& $fc cad/targa/sections.py
python cad/targa/dimensions.py
blender --background --factory-startup --python-exit-code 1 --python cad/targa/studio.py -- Before After Under Stack Profile
python cad/targa/board.py
```

Then rebuild the master, including both interchange commands, before running the release checks. The complete audit reads temporary files from both exports. Only the Blender render uses a surface texture.
