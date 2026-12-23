# R15 · Right battery tray support

[Orbit the review model](review.html) · [FreeCAD](R15.FCStd) · [STEP](R15.step) · [Source](support.py)

![Three views of the R15 candidate](review.png)

This is a single welded support under the battery tray in the right engine bay. The [US parts catalog](../../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=298) lists 914 501 073 10 at 801-15, item 23. The register has P298-55 and the GRV finish at P298-56. R16, the tray itself, is a different part. This review does not replace the previous R15 in the rear or combined assembly. The local origin is the virtual corner where the long upper bend meets the deep cheek. The model has no measured transform to the car.

## What to inspect

* The exterior view shows the taper of the web, the fold at its foot and the four small piercings. The long side wall has a formed circular opening. The reverse view shows its recessed face and the difference in depth between the two walls.
* The flange along the long edge carries a single hole. The three upper flanges and the fit of the lower foot against the car need checking together. The candidate excludes welds, a separate nut, paint and the tray.
* Open the HTML file locally in a WebGL browser. Drag to rotate, scroll to zoom, or select one of five views. The mesh comes from the same solid as the STEP. The views are fixed snapshots of this revision.

## Scale and evidence

[Partworks](https://partworks.de/Battery-support-plate-for-PORSCHE-914-91450107310GRV) and [Classic Parts](https://classicparts.eu/porsche-914-batterieauflage-stuetze) list 260, 200 and 120 mm, with different axis assignments. They may share supplier data. I used 260 mm across the widest pair of flange tips as the single scale assumption. The resulting model spans 260.0 × 167.0 × 170.3 mm in its local axes. The two smaller dimensions differ materially from the listings. Neither listing identifies measurement datums. Do not use those dimensions or this model to order, cut, drill or weld parts.

The estimated steel gauge is 0.98 mm after scaling. At an assumed density of 7.85 g/cm³ the solid's 51.20 cm³ gives about 402 g, consistent with Classic Parts' rounded 0.4 kg. Gauge and scale both affect mass. This comparison cannot validate either independently.

| Feature | CAD, mm | Evidence and limits |
|---|---:|---|
| Side opening | Ø66.9 | Clear edge inside a formed annulus. The lip rises 4.3 mm. Both dimensions are estimates from oblique views. |
| Upper bore | Ø12.2 | Hole in the long flange. Its actual center and relationship to the tray need measurement. |
| Web holes | 4 × Ø4 | Projected from the [GRV photograph](https://b3cf687fb16d8807c019-0ed8db0a46e14049c19fe7e32639e097.ssl.cf2.rackcdn.com/R91450107310GRV.jpg). The black replacement pressing has a plain web. The [1974 1.8 restoration](https://www.martinmidengine.com/1974-porsche-914-18l-zambezi-green) shows two lower holes with the upper area partly obscured. Check the pattern on the target car. |
| Nine bend regions | varying radii | Tangent, constant-thickness circular bends and relieved corners approximate draw transitions. Corner stretching, small edge radii and die marks are unresolved. |

I combined the [JP/Dansk replacement form](https://914rubber.com/battery-tray-support) with the GRV web piercings for this candidate. The [Restoration Design pressing](https://www.restoration-design.com/store/product/PP317) offers a further check of the overall shape. These parts can differ from an original 1974 stamping.

## Photo comparison

[fit.py](fit.py) fits a perspective camera per view and a common set of landmarks using a robust least-squares loss. The input coordinates use a 1,000 pixel square with the origin at the upper left. The 180-unit web edge fixes the arbitrary scale for fitting. I used the resulting landmarks to construct planar sheet faces and adjusted the flange profiles with additional edge observations. The final solid is scaled only once, after the folds. The web holes are then cut in millimetres.

The GRV web was rectified separately. The four virtual corners on the 720 × 515 image were (355,72), (669,134), (266,417) and (535,290) in upper-left, upper-right, lower-left and lower-right order. The projected hole centers in the model are (47.5,13.5), (124,13.5), (30,64) and (75,51) measured along the upper edge and down the inclined web. Their uncertainty is several millimetres. These coordinates document the reconstruction only.

[compare.py](compare.py) projects the finished tessellation using the [saved cameras](cameras.json). The diagnostic divides the area shared by both masks by their union. It uses a simple near-white background threshold. Labels, shadows, the four added holes and self-occlusion affect the result. These are fit views, so overlap gives no independent dimensional accuracy or tolerance.

| Local file in reference-local | Source | Mask overlap |
|---|---|---:|
| r15v0.jpg | [Exterior](https://cfrouting.zoeysite.com/cdn-cgi/image/format%3Dauto%2Cquality%3D85%2Cfit%3Dscale-down/https%3A/s3.amazonaws.com/zcom-media/sites/a0iE000000GY4ZFIA1/media/catalog/product/9/1/914-501-073-10_1_1.jpg) | 0.933 |
| r15v2.jpg | [Oblique](https://cfrouting.zoeysite.com/cdn-cgi/image/fit%3Dscale-down%2Cwidth%3D1200%2Cformat%3Dauto%2Cquality%3D85/https%3A/s3.amazonaws.com/zcom-media/sites/a0iE000000GY4ZFIA1/media/catalog/product/9/1/914-501-073-10_3_1.jpg) | 0.924 |
| r15v3.jpg | [Interior](https://cfrouting.zoeysite.com/cdn-cgi/image/fit%3Dscale-down%2Cwidth%3D1200%2Cformat%3Dauto%2Cquality%3D70/https%3A/s3.amazonaws.com/zcom-media/sites/a0iE000000GY4ZFIA1/media/catalog/product/9/1/914-501-073-10_2_1.jpg) | 0.950 |
| r15a.jpg | [Opposite orientation](https://classicparts.eu/media/image/product/2066008/lg/porsche-914-batterieauflage-stuetze.jpg) | 0.965 |
| r15v1.jpg | [Flange view](https://cfrouting.zoeysite.com/cdn-cgi/image/fit%3Dscale-down%2Cwidth%3D1200%2Cformat%3Dauto%2Cquality%3D70/https%3A/s3.amazonaws.com/zcom-media/sites/a0iE000000GY4ZFIA1/media/catalog/product/9/1/914-501-073-10_4_1.jpg) | 0.911 |

## Rebuild and check

From the repository root, run `cad/review/R15/support.py` using FreeCAD 1.1's Python. This regenerates the native solid, STEP and a temporary mesh. The generator checks for overlapping sheet sections and checks solid count, validity, volume, centroid, span and bores after reopening both formats. The FCStd properties report derived dimensions. Edit the generator to change the geometry.

The optional fit uses NumPy and SciPy. The optional photo comparison uses NumPy, Pillow, the generated mesh and the five locally named reference photos. The source photographs are not bundled. For physical verification, prioritize the actual distance between opposite flange tips, then measure the perpendicular drop from the tray seat to the front toe, the return depths, the gauge at a free edge, the bore and the web pattern on an undamaged part.
