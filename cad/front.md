# Front structure · R04

[FreeCAD front module](front.FCStd) · [18-piece STEP](front.step) · [Combined chassis STEP](chassis.step) · [Part map](front-manifest.json) · [Inputs](front-dimensions.json) · [Coordinate checks](front-checks.json)

![Front compartment with wheelhouses, headlamp pockets, spare-wheel stamping, strut seats and divider](../docs/front.png)

**Study geometry only.** Use the files to plan measurements and identify parts. Dimensions, fit, strength, tolerances and load paths have not been validated on a car. Do not use these surfaces, holes or coordinates to drill, fabricate, position suspension, align, lift or repair a car.

## What the module represents

This assembly uses the [center tub coordinate frame](README.md). X increases rearward, Y toward vehicle right and Z upward. Dimensions are in mm. F01 meets the center front edge at X = −232. The combined STEP retains each named part in vehicle coordinates. The native documents contain generated solids with part IDs, source information and revision properties. Modify [front.py](front.py) and [front-dimensions.json](front-dimensions.json) to regenerate the front study.

| Key | Part and coverage | Identification and shape evidence |
|---|---|---|
| F01 | Front pan, depressed spare center, radial beads, two smaller depressions, side ribs and the raised shelf above the rack | [PET 801-05, pos. 2](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=290), 914 501 938 11. [PP337](https://www.restoration-design.com/store/product/PP337) and [PP337B](https://www.restoration-design.com/store/product/PP337B) show the repair region. PP337 references the larger pos. 1 floor. The panels overlap in coverage and cannot be counted as two installed floors. |
| F02 | Folded spare wheel hold-down bridge with a plain bore | [PP337H](https://www.restoration-design.com/store/product/PP337H), supplemental record S24. Verify thread, pad height and actual attachment. |
| F03 | Forward closing sheet, latch relief, returns and local stiffening | [PET 801-15, pos. (3)](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296), 914 502 031 12 through MY74. Ports and folds are estimates. Front bumper attachments are incomplete. See [F11–12](detail.md) for the separate towing hardware. |
| F04 | Sloping ribbed strut bulkhead separating the trunk and tank bay | PET 801-15, pos. 4, 914 501 051 10. Upper return and four formed fields approximate the visible panel. The lower seam needs measurement. |
| F05L/R | Inner walls, curved wheel tubs, upper landings and longitudinal outer edges | PET 801-15, pos. 2/(2), 914 501 033 10 and 034 10. Constant-radius arcs approximate the stampings. See [U01–06](upper.md) for the cowl and hinge posts. See [E01](exterior.md) for the outer fenders. |
| F06L/R | Hollow upper seat regions, central access openings and three adjustment slots per side | Part of the corresponding wheelhouse for tracking. Separate CAD objects allow replacement after measuring the crown. Bore, slot pattern, rake and tower axes are placeholders. No strut bearing assembly is included. |
| F07L/R | Open headlamp boxes with rear returns, service and drainage openings | PET 801-15, pos. (5), 914 502 041 11 and 042 11. Verify side-specific differences and moving headlamp clearance. |
| F08L/R | Front lower A-arm reinforcements with three simplified captive bosses each | PET 801-05, pos. 4, 914 501 057 00. [PP337A](https://www.restoration-design.com/store/product/PP337A) shows the triangular pattern. Threads and welded joints are omitted. |
| F09L/R | Reinforced saddle regions below the raised shelf | PET 801-05, pos. 11/(11), [PP335C](https://www.restoration-design.com/store/product/PP335C). The left number is 914 501 164 10. The right row has no printed number. The mirror is provisional. |
| F10L/R | Simplified cross-tube seat inserts | PET 801-05, pos. 3, 914 501 059 00. The split between F09 and F10 is a working interpretation. Verify the mounting stack and reinforcement boundaries before detailing. |

[Martin Mid Engine's bare 1972 shell](https://www.martinmidengine.com/1972-porsche-914-17l) supplied visual context for the divider, tank bay, towers and headlamp pockets. The photo is from an earlier model year. Model-year selection comes from the repository's US PET. Repair-panel photographs and the [Restoration Design catalog, pp. 23–24](https://www.restoration-design.com/pdf/RestorationDesign-Catalogue.pdf#page=23) inform proportions and feature layout only. Images are not redistributed here.

## How to interpret the suspension references

![Underside of the trunk with the front and rearward suspension mounting regions highlighted](../docs/underbody.png)

The [factory workshop manual, group 8](https://www.ifixit.com/Document/aAOKKbQxSVbGeMVx/Group-8-Body.pdf), sheets 18.1-2/2 and 18.1-3/1, lists separate body and underbody checks. Letters repeat between sheets. The hidden **Checks** group contains nine line segments. The exported STEP contains solids only.

| Check | Nominal | Interpretation |
|---|---:|---|
| Body a | 1,277 | Inner fender edges at the front. Used for the forward outer wall planes. |
| Body b | 776 | Between headlamp compartments. The proxy runs between the inner pocket walls. Finished weatherstrip flanges remain to be measured. |
| Body c, d | 1,380 and 1,074 | Opening width and centerline length. Shown as reference lines only. [U01](upper.md) uses these plan dimensions for the hood channel. Its height remains estimated. |
| Underbody h | 726 | Cross-tube mounting centers. Symmetry sets Y to ±363. |
| Underbody b | 473 per side | From the assumed bead to the modeled transverse-tube seat. Seat height is estimated. |
| Underbody a | 895 per side | From the assumed bead to the gauge bolt head with 104 mm projection. Bolt axis assumed vertical. This distance does not terminate on the bare sheet. |

For each underbody distance, the solver uses the negative X solution of ΔX² = distance² − ΔY² − ΔZ². The front cabin locating recesses serve as **unverified proxies** for the form-bead centers. The two attachment heights, front attachment transverse spacing, nose position and shell orientation remain inferred. The equations ensure internal consistency. They cannot independently determine a suspension point in 3D. Body e (1,724) and underbody g (590) are retained as unassigned checks until their endpoints can be identified on the actual shell. No suspension hardware, kinematics, loads or wheel clearance have been validated.

## Next measurement pass

1. Locate the form beads and both front floor recesses separately. Photograph each with a scale. Confirm whether the reference features coincide. Measure both diagonals and all four target heights in one coordinate system.
2. Capture the headlamp seal edges, trunk flange corners, longitudinal transitions, shelf rise and spare depression. Register the upper strut seat centers, normals, hole profiles and adjustment limits on both sides.
3. Confirm the attachment stack, boss spacing, reinforcements, local gauge and seams. Check wheel travel and steering clearance against measured components. Keep left and right measurements separate.
4. Use [the measurement record](../docs/survey.md) to document references and discrepancies before updating the dimensions. The transverse support, control arms, struts, fuel tank and stabilizer mounts are future work.

## Reproduce

With the checked-in center file, run the FreeCAD command below to generate the native front document and module STEP. Use [the R09 generator](lighting.md) last to export the combined chassis. Rebuild the center first if its inputs change or if the center preview mesh is absent. See [the center instructions](README.md) for prerequisites.

```powershell
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/center.py
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/front.py
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/rear.py
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/upper.py
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/exterior.py
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/trim.py
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/glazing.py
& 'C:\Program Files\FreeCAD 1.1\bin\python.exe' cad/lighting.py
python scripts/preview.py front
python scripts/preview.py underbody
python scripts/preview.py chassis
python scripts/tracker.py
python scripts/verify.py
```

The front generator checks each solid, all front-to-front and front-to-center candidate pairs for common volume over 0.01 mm³, and all nine constructed spans. STEP checks cover name retention, validity, count and reimported component volumes and centroids. These are numerical quality checks. Seam gaps, missing returns and real-world interferences can remain.
