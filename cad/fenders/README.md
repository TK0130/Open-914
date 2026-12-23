# Front fenders · 1974 US 914-4

[Inspect the front assembly](https://tk0130.github.io/Open-914/#nose) · [Isolate the two wings](https://tk0130.github.io/Open-914/#wings) · [Compare CAD sections](stations.csv)

[![Matched renders before and after replacing the front fenders, plus a longitudinal comparison of fender height above the hood](review.png)](https://tk0130.github.io/Open-914/#nose)

| Item | CAD key | FreeCAD | STEP |
| --- | --- | --- | --- |
| Left front fender, driver side | E01L · S25 | [Left](FenderL.FCStd) | [Left](FenderL.step) |
| Right front fender, passenger side | E01R · S26 | [Right](FenderR.FCStd) | [Right](FenderR.step) |
| Both wings, both eyebrows, US lamps and bumper top | 15 solids | [Front set](FrontSet.FCStd) | [Front set](FrontSet.step) |
| Closed pose with hood and retractable headlamps | 389 active solids | [Master](../master/Open914.FCStd) | [Master](../master/Open914.step) |

### Shape and evidence

The previous fenders followed the hood arc across the turn signals. The replacement has a separate longitudinal crest above the hood, a concave transition from the hood shut line, a steep landing for the indicator and a rounded outer shoulder. A cubic spline net blends the nose, arch field and door end. The wheel opening follows the [earlier side-view picks](../review/outer/traces.py) and rolls inboard. The left pressing mirrors the right. X increases toward the rear, Y toward vehicle right and Z upward.

The [1974 head-on photo](https://www.marshallgoldman.com/imagetag/911/3/l/Used-1974-Porsche-914-1606256310.jpg) shows the amber lenses standing above the hood line. On the 1920 × 1279 image the right-hand lens in the picture spans approximately 155 pixels vertically. Its center is about 1,540 pixels from the other lens. Their ratio is about 0.10. The revised front projection gives 148 mm over 1,510 mm, about 0.098. This checks proportions in one projection. Perspective, camera height and the assumed lens dimensions affect the result.

The [front without the bumper](https://www.apacheautomotive.com/uploads/8/0/2/2/80224366/p2936_orig.png) shows the fixed eyebrows under the lamp covers. The [stripped wing](https://i.ebayimg.com/images/g/61gAAOSwmPhjZYpX/s-l1600.jpg) shows the marker opening, locating hole and fixing pair. The [side reference](https://cdn.elferspot.com/wp-content/uploads/2023/08/14/1974-porsche-914-7-scaled.jpeg?class=xl) informs the arch and taper. Other cars and replacement panels may differ.

### Reading the comparison

Each [station](stations.csv) cuts the display meshes at one X coordinate and records the highest Z for each part. At X −1147 the new crest is 51.6 mm above the hood center. The old crest sat 13.8 mm below it. The new difference falls to 31.8 mm at the front axle and approaches zero near the cowl. The measured quantity is a difference between modeled elevations, independent of panel gap. The comparison keeps the existing E05 hood, E06 inner stamping and E07 pop-up covers as the mating geometry.

The chosen ramp angle is 53° to horizontal. The aperture and two fixing bores follow its normal. L14–L16 move together. The side marker moves with its four-hole pattern. The two fixed brows follow the existing lid curvature. B02 extends rearward over the previously open trough. The master follows the [outer study](../review/outer/README.md) in assigning the fixed brows to P302-16/19 and moving covers to P444-24/26 provisionally.

**Fit limits.** The crest, hood return, aperture sizes, lamp tilt, side-marker land and bumper extension are photo-based estimates. The nominal 1 mm reverse construction does not define sheet gauge or all factory attachment flanges. Small model clearances of 0.24 mm at the signal and 0.32 mm at the marker avoid coincident geometry. They do not determine gasket compression. Existing cowl, front lid and headlight gaps remain approximate. Check original parts before making tooling or designing mating hardware.

### Checks and rebuild

The [intersection report](interference.json) tests the changed parts against one another and against the closed body wherever bounding boxes overlap. All 63 pairs are below 0.01 mm³. These checks exclude movement and physical fit. The [STEP checks](curves.json) compare spline poles, knots, trim edges and bounds of both hands in the individual, front set and master exports. FreeCAD's default mass calculation on the thin trimmed splines exceeded the standard threshold. Independent adaptive integration over the spline spans kept the volume difference below 0.1 mm³ and centroid difference below 0.001 mm in all six comparisons. These limits describe CAD interchange only.

Use FreeCAD 1.1 with NumPy, Blender 3.5 and a separate Python environment with NumPy, Pillow and cadquery-ocp-novtk 8.0.1.1.0 or compatible OCP bindings. The sheet uses Windows fonts. Run from the repository root. The [master instructions](../master/README.md) cover the remaining mesh and web builds.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/fenders/wing.py
& $fc cad/fenders/fit.py before preview audit
& $fc cad/fenders/export_set.py
& $fc cad/master/make_master.py step
python cad/fenders/mass.py
python cad/fenders/sections.py
blender --background --factory-startup --python-exit-code 1 --python cad/fenders/studio.py -- Before Angle Contour
python cad/fenders/board.py
```
