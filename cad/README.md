# Center tub · R04

[Lighting and mirrors · R09](lighting.md) · [Glass and regulators · R08](glazing.md) · [Bumpers and engine lid · R07](trim.md) · [Exterior · R06](exterior.md) · [Upper body · R05](upper.md) · [Rear structure · R04](rear.md) · [Front structure and mount references · R04](front.md) · [Combined STEP](chassis.step)

![Oblique view of the 37 solid center assembly](../docs/center.png)

[Native FreeCAD model](center.FCStd) · [STEP assembly](center.step) · [Part mapping](manifest.json) · [Dimension inputs](dimensions.json)

**For layout and measurement planning only.** The center floor study is a partial reconstruction. Do not use it to cut, weld, lift, straighten, align, order replacements or locate suspension attachments. No physical car, jig or scan has been measured for this release. Geometric validity alone cannot establish strength, material, crash performance or fit.

## Coordinates and evidence

All distances are millimetres. X increases toward the rear, Y toward the vehicle's right and Z up. X = 0 is the line through the two forward floor locating recess centers. Y = 0 is the assumed symmetry plane. Z = 0 is the nominal top face of the unpressed floor. The reference network sits at the underside, Z = −1 with the current gauge. This local coordinate system has no measured transformation to either axle.

The [Porsche workshop manual, volume 7, group 8](https://www.ifixit.com/Document/aAOKKbQxSVbGeMVx/Group-8-Body.pdf) gives body dimensions on sheet 18.1-2/3 and underbody checks on 18.1-3/1. The four inputs below are published check distances. Confirm their endpoints on the factory illustrations before taking a physical measurement.

| Reference | Nominal | Use in this model |
|---|---:|---|
| Body u, fig. 21 | 1,228 | Inner faces of cabin side members at Y = ±614 |
| Underbody e | 1,184 | Front locating centers at Y = ±592 |
| Underbody f | 1,272 | Rear locating centers at Y = ±636 |
| Underbody d | 1,760 | Opposite-corner distance, applied to both diagonals under symmetry |

Assuming a level, symmetric pair of transverse lines, the fore-aft separation is √(1,760² − ((1,184 + 1,272) / 2)²) = **1,260.80 mm**. This is a derived projection, not a separate Porsche specification. With a measured vertical offset ΔZ, subtract ΔZ² under the radical too. The four hidden check lines in FreeCAD can be toggled separately. The circular cutouts in the pans represent access or drain features. They are **not** the locating recesses. No jig holes are implied by the lines.

Every other dimension is estimated, including gauge, flange bends, fore-aft offsets, bead profiles, service holes and jack clearances. Most design inputs live in [dimensions.json](dimensions.json). Secondary profile coordinates, hole centers and rib patterns are in [center.py](center.py). The model uses nominal sharp bends and approximate formed features. It has no bend allowances or flat patterns. Opposite members are mirrored until independently surveyed. The color key belongs to the rendered preview.

## How the parts were reconstructed

Use [the catalog in this repository](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=290) for parts relationships. Use [Restoration Design's catalog](https://www.restoration-design.com/pdf/RestorationDesign-Catalogue.pdf#page=23), pp. 23–26, for repair regions and kit membership. Supplier part numbers describe repair sections that may differ from Porsche's complete service assembly. The photographs inform shape and layout only. No vendor images have been added to the repository.

| Member | Source | Features and open questions |
|---|---|---|
| C01, C02 | PET 801-05 pos. 1, [PP344](https://www.restoration-design.com/store/product/PP344), [PP345](https://www.restoration-design.com/store/product/PP345) | Front corner reliefs, pedal notch, two openings per half, transverse formed ribs. The chosen butt split approximates repair coverage. Verify overlaps, recesses and stamped contours. See F01 in the front module for the trunk region. |
| C03, C04 | PET 801-05 pos. 6 and 8, [PP355](https://www.restoration-design.com/store/product/PP355) | Open-bottom flanged tunnel and hat-section seat crossmember with raised bridge. Check shifter opening, cable conduits, seat mounts and actual section transitions. |
| C05 | PET 801-15 pos. (12), [PP326](https://www.restoration-design.com/store/product/PP326) | Lower outer wall with top return, passages and stiffening forms. R01 in the rear module supplies the upper wall. The inner wall remains open. |
| C06L/R | PET 801-10 pos. (1)/1, [PP352L](https://www.restoration-design.com/store/product/PP352L) | Passenger-cell portions only. The openings and returns are estimates. Preserve PET handedness. The supplier's number identifies a repair region. R06–08 in the rear module cover the rail continuation and consoles. |
| C07L/R | PET 801-15 pos. 18/(18), [PP301L](https://www.restoration-design.com/store/product/PP301L) | Simplified outer closures of the boxed sills. Survey the stampings, heater passage and end caps. Exterior rocker covers are separate. |
| C08L/R, C09L/R | PET 801-15 pos. 26 and 25, [PP303](https://www.restoration-design.com/store/product/PP303), [PP302](https://www.restoration-design.com/store/product/PP302) | Hollow rounded rectangular receivers and drawn support plates. Gaps are provisional. No load path, weld schedule or jack specification has been validated. |

See the [R04 detail guide](detail.md) and [interior generator](interior.py) for C10–17, the formed drains, covers, thresholds and seat hinge assemblies.

## Rebuild and inspection

Run from the repository root using a Python environment that can import FreeCAD, Part and Import. Tested with FreeCAD 1.1 on Windows.

```powershell
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/center.py
python scripts/preview.py
python scripts/tracker.py
python scripts/tracker.py --check
node scripts/test-tracker.cjs
```

The preview script requires NumPy and Pillow. The first command regenerates the native file, named STEP, manifest and an ignored preview mesh. The native objects are individual static Part features. Edit the generator and inputs for parametric changes. Manual edits to generated files will be replaced. Use **Fit all** in FreeCAD after opening. The generator requires one valid positive-volume solid per member, checks each intersecting bounding-box pair for common volume above 0.01 mm³, tests four spans, checks exported product names, reopens STEP and compares the count, individual volumes to within 0.1 mm³ and centroids to within 0.001 mm, then reopens the native document. These numerical thresholds control software checks only.

## Measurement handoff

Use [the survey form](../docs/survey.md) on an intact reference shell before refining geometry. Establish a datum transform from independent observations. Identify corrosion, previous repairs and asymmetry before accepting any measurements. The [front module](front.md) now includes wheelhouse studies. Confirm the front seams and trailing-arm console positions on a reference car. Keep structural checks independent of the modeled geometry.
