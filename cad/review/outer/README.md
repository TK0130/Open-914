# Open 914 · 1974 US exterior surface study

[3D review](index.html) · [Cross sections](sections.html) · [Before and after](comparison.png) · [FreeCAD](Outer.FCStd) · [STEP solids](Outer.step)

**Photo-based review only.** No original panel has been measured for this study. The available references do not establish original contour tolerances. Keep this set separate from the earlier chassis, trim, lighting and glazing models. Some interfaces have moved. Do not cut, drill or order tooling from these files.

![Outer panel CAD](review.png)

## Inspection

Open `index.html` locally in a browser with WebGL and DecompressionStream. Drag to orbit, scroll to zoom and use **Reflection stripes** to inspect a highlight across an arch or shoulder. The display mesh and its normals can introduce artifacts. The exported CAD contains the spline surfaces. The native file contains named static solids. Edit the Python definitions to change the sections and regenerate the solids.

The [section browser](sections.html) plots 37 transverse cuts from the native model. Use the slider or click the silhouette. Choose an overlay for a second station. The coordinate readout snaps to a sampled point. [Section STEP](sections.step) contains the 728 intersection edges. [CSV](sections.csv) gives 21,396 samples grouped by station, panel and edge. Both faces and returns are included. Avoid connecting consecutive rows across an edge change.

Millimetres throughout. X increases aft, Y toward vehicle right and Z upward. The symmetry plane is Y = 0. The working front and rear wheel centers have X = −510 and 1940 and assumed Z = 160. This is a local review frame. Only the axle spacing is anchored to the published 2,450 mm wheelbase. The modeled overall span is about 1,649.4 mm. The [1974 dimension sheet](https://p914.org/p914_dim_74.htm) and [US brochure](https://xr793.com/wp-content/uploads/2020/07/1974-Porsche-914-V2.pdf#page=4) give a nominal 1,650 mm width. The 4,095 mm overall length includes the bumpers. Neither overall dimension establishes a local contour.

## What changed

| CAD keys | New geometry | Still estimated |
| --- | --- | --- |
| E01, E02 left and right | Separate arch traces, rolled lips, shoulder rise, lower tuck, marker and lamp openings, rear handle pocket | Fender crown sections, returns, apertures and their placements |
| E03 left and right | Curved front and rear cuts, barrel-shaped skin and handle aperture | Edge folds, waist and glass interfaces, handle clearance |
| E05, E07 pair, Brow pair, U01 | Swept hood edges, transverse crown, lamp covers and fixed fillers cut from the hood parent, curved cowl top | Corner radii, lamp envelope, cowl vents, wipers and supporting details |
| E08, B13, B16 pair | Downturned rear deck, leading engine lid skin and fixed side pieces | Engine grille perimeters, rear lamp interfaces, hinges and latches |

The left-side pieces mirror the right. The reverse surfaces use an approximate 1 mm construction offset. It is neither a uniform offset specification nor a measured gauge. A nominal 4 mm longitudinal split at the doors is informed by [workshop group 8](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=158). The actual three-dimensional gap varies. The study excludes supporting stampings, window frames, roof, sill covers, bumpers, valances and installed mechanisms.

[Panel register](panels.json) maps the 16 occurrences to existing catalog rows without changing their production status. The moving E07 pieces use P444-24 and P444-26 in this study, based on [the separate upper covers](https://www.aasesales.com/collections/porsche-914-lights-lens/products/d5m-118997). The fixed brows are provisionally mapped to P302-16 and P302-19 given [PET 801-20, item 9](https://bowlsby.net/914/Classic/zTN_Man01B.pdf#page=195) and [the six mounting grommets](https://pmbperformance.com/products/headlight-eyebrow-grommet-for-porsche-914-all-years). Check those assignments against original pieces before promoting them to the vehicle BOM.

## Reference and error record

The [construction profile](https://cdn.elferspot.com/wp-content/uploads/2023/08/14/1974-porsche-914-7-scaled.jpeg?class=xl) supplies hand-picked wheel-opening landmarks. Crop the 2560 pixel wide image from row 505 to 1450, then resize to 1450 pixels wide. The two hub centers used are (1165,329) and (289,325). The [other side view](https://barrettjacksoncdn.azureedge.net/staging/carlist/items/Fullsize/Cars/234440/234440_Side_Profile_Web.jpg) uses its native 1000 × 667 image, with hubs at (190,412) and (774,406). These cars may have different ride heights or body repairs. The latter image checks the shapes in a different projection. It is not a calibrated reference.

Other views inform the [hood sweep](https://www.ambassadorautomobileco.com/imagetag/307/19/l/Used-1974-Porsche-914-18L.jpg), [plan shape](https://www.heritagepartscentre.com/media/amasty/blog/uploads/2022/November/Eva_Resto_Visit/EVA_Resto_914_orange_aerial_view.jpg), [rear deck](https://zweck.com/images/F198680226.jpeg), [bare nose](https://www.apacheautomotive.com/uploads/8/0/2/2/80224366/p2936_orig.png), [marker pattern](https://i.ebayimg.com/images/g/61gAAOSwmPhjZYpX/s-l1600.jpg), [indicator opening](https://images.squarespace-cdn.com/content/v1/61f95edf3a460c6aed398fb5/6fa7816e-2f45-45c2-b713-cd3366ce9ee5/IMG_7508.jpeg), [finger pocket](https://www.aircoolednut.com/erkson/personal/porsche914-73/914_doorhandle%20005.jpg) and [rear corner](https://topclassiccarsforsale.com/uploads/photoalbum/1971-porsche-914-project-6.jpg). Some examples are other model years. These views inform shape only. The images are linked externally.

![Wheel opening comparison](comparison.png)

[Profile errors](profile-errors.csv) are shortest image distances from the picks to the projected lower envelope of the same-side CAD mesh, rasterized on a 0.5 mm grid. The two alignments use the hub spacing for scale. One sets height from the line between hubs. The other uses the door bottom through pixels (313,419) and (558,412). No per-arch fitting is applied to this second car.

| Second image, mean error in pixels | Earlier | Revised |
| --- | ---: | ---: |
| Front, wheel centers | 13.0 | 7.2 |
| Front, sill height | 5.8 | 1.4 |
| Rear, wheel centers | 6.8 | 1.4 |
| Rear, sill height | 6.8 | 1.8 |

The front result depends strongly on the vertical alignment. This comparison cannot separate ride height, perspective and shape error. The construction trace reuses the modeled points, so its near-zero residual only checks the reconstruction process. No equivalent independent check of the transverse crowns is available.

## CAD checks

- [Join inspection](joins.json) samples 241 positions on each of six right-hand exterior patch boundaries before trimming. Shared positions agree to numerical precision. The largest acute angle between tangent planes is 0.113° rounded up. At the two rolled lip joins the maxima are 0.075° and 0.046° rounded up. These samples do not prove exact tangent or curvature continuity.
- [Interchange checks](check.json) cover reopening the native file, 16 valid STEP solids, matching counts of edges and faces, B-spline pole and knot comparisons, 25 samples per 3D trim edge, and bounding boxes. No pair among these 16 showed more than 0.01 mm³ common volume. The previous full vehicle has not been checked against this revision.
- The default FreeCAD volume and centroid calculation exceeded the usual 0.1 mm³ or 0.001 mm comparison limits on five pieces. [Adaptive integration](integration.json) compares the saved native B-reps and STEP with a second OpenCascade build, using Gauss–Kronrod quadrature split over spline spans. All 16 passed the same thresholds in that check. These are differences between saved files, independent of physical fit.

## Evidence needed for a fit decision

Obtain a tolerance schedule or production inspection drawing for the relevant panel, including its datum and support conditions. Survey an undamaged original body on documented hard points, with separate captures of the closures in their installed position and their flanges off the car. Include scale bars, calibration and measurement uncertainty. Record both sides and the aperture and fastener centers. Register the data on the documented datums and retain independent checkpoints. Free fitting each panel separately can conceal a misplaced opening.

Intersect the surveyed surface at the same X stations, compare signed normal deviations at the crowns, lips and shut lines, and test the opening positions and gaps independently. Report deviations and uncertainty per region against the applicable limit. A single scanned car can establish a match to that example. A production tolerance claim needs the applicable specification.

## Rebuild from the repository root

Use a fresh FreeCAD 1.1 Python process for each CAD command. The STEP writer reads its p-curve setting when Part loads. The build uses the adjacent chassis helpers, catalog files and existing manifests. Blender 3.5 renders the CAD meshes. The display and comparison scripts use Python with NumPy and Pillow and the Windows Segoe UI and Consolas fonts. The independent integrator used Python 3.12 with `cadquery-ocp-novtk==8.0.1.1.0`. The profile comparison also needs the earlier `FenderR`, `QuarterR` and `DoorR` review mesh JSONs in `build`, generated by the chassis wings and doors scripts.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
$d = 'cad/review/outer'
& $fc "$d/flank.py"
& $fc "$d/closures.py"
& $fc "$d/fairness.py"
& $fc "$d/compile_panels.py" export mesh
& $fc "$d/inspect_shape.py"
& $fc "$d/sections.py"
python "$d/integrals.py"
blender --background --factory-startup --python-exit-code 1 --python "$d/studio.py" -- Front Rear Side Plan
python "$d/board.py"
python "$d/profiles.py"
python "$d/viewer.py"
```

