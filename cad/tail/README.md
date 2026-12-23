# Engine access lid and rear bumper · 1974 US 914-4

Both assemblies are **image reference CAD**. Dimensions below describe this reconstruction in millimetres. A photograph can establish a visible feature or proportion, but cannot establish production tolerances or interchangeability. Check a physical car before making parts.

| Assembly | Inspect in the browser | Native | Exchange |
|---|---|---|---|
| Engine lid and fixed corner grilles · 24 solids | [Closed](https://tk0130.github.io/Open-914/#hatch) · [Underside](https://tk0130.github.io/Open-914/#hatchunder) · [Rain tray](https://tk0130.github.io/Open-914/#rain) | [Hatch.FCStd](Hatch.FCStd) | [Hatch.step](Hatch.step) |
| Rear bumper and lower valance · 6 solids | [Exterior](https://tk0130.github.io/Open-914/#rearbumper) · [Mounts](https://tk0130.github.io/Open-914/#bumperback) · [On the car](https://tk0130.github.io/Open-914/#trunk) | [Bumper.FCStd](Bumper.FCStd) | [Bumper.step](Bumper.step) |

![Engine lid from above, rain tray, frame, bumper brackets and rear exterior](review.png)

## Engine lid

The [detached lid](https://i.ebayimg.com/images/g/7aEAAOSwP5Zku38i/s-l1600.jpg), [stripped pressing](https://forums.pelicanparts.com/uploads26/lid_81738864537.jpg) and [frame behind the screen](https://i.ebayimg.com/images/g/iEkAAOSwg6VmtfwL/s-l1200.png) show the drop from the rear glass, folded returns, five unequal openings and two deep hinge rails. The [installed panel](https://images.squarespace-cdn.com/content/v1/66cf640d80a1b252209b2c4a/fe9175c7-fb3b-47b1-a1d3-f5568e31df3a/20260114_153037.jpg) helps separate the moving lid from the fixed side vents. The [tray and springs](https://i.ebayimg.com/images/g/TD4AAOSwsUtku38T/s-l1600.jpg) show the path of the bars. The viewer's explode slider separates components for inspection. It does not simulate opening.

* **B13 and B15** model a 1 mm skin, folded lips, a front grille strip, rail apertures, tray shelves and 32 louvres in the underside. The five nominal opening widths are 93, 226, 312, 226 and 93. The joined pressing is a single solid. Seams and spot welds need measurements.
* **B14 and B16–B18** separate the centre screen, fixed panels, side screens and retained piping. Diamond apertures pass through the material, with 1,207 in the centre and 80 per side. The strands are flat. Mesh twist, thickness and corner fasteners remain estimates.
* **LetterP through LetterE** follow the [installed letters](https://picture1.goo-net.com/973/9731046/J/9731046A30220903W00120.jpg) and [P914 badge dimensions](https://www.p914.org/p914_badges_letters.htm). Each face is 48 × 20 × 3 with two 10 mm pins. The 168 mm pitch is inferred from the mesh. The contours are drawn approximations. All seven use the same set reference 901 559 902 00, PET row P365-18. Check engine applicability, especially for a 2.0. The model represents the silver finish, without clips or a material specification.
* **B19–B21, SpringL, SpringR and LidHook** include the ribbed tray, centre cup, two outlets, slotted hinge leaves, two crossed 5.3 mm bars and hook. The existing tray and outlets moved 15 mm aft to align the tabs. Verify hinge axes, bar bends, preload, hole diameters, drainage and catch engagement. The receiver, hoses and travel limits remain unresolved.

## Rear bumper

The [copper 1974 2.0](https://cdn.dealeraccelerate.com/ecpch/2/1028/60398/790x1024/w/1974-porsche-914-2-0) and [red car](https://www.beverlyhillscarclub.com/galleria_images/15342/15342_p6_l.jpg) locate the tow plug on the driver's left, inboard of the guard. The [bare face](https://i.ebayimg.com/images/g/OT0AAeSwukxoeD2X/s-l1200.webp) and [angled shell](https://i.ebayimg.com/images/g/9BsAAOSwL81aTAGM/s-l1600.jpg) inform the side returns, tapered recess and top edge. These are visual references. Camera angle, restoration work and bumper options introduce uncertainty.

| Estimate from rear views | Copper car | Red car | Model |
|---|---:|---:|---:|
| Plate opening at top / projected bumper width | 189 / 427 | 244 / 545 | About 44% |
| Guard centre from body centre / projected width | 172.5 / 427 | 218 / 545 | 678 mm each side |
| Tow plug left of centre / projected width | 148 / 427 | 188 / 545 | 578 mm left |

The photo columns give pixel ratios at a displayed width of 790 pixels. The model uses the existing body width as a scale assumption. X runs rearward, Y to the right and Z upward. The plate opening is wider at its upper edge, with a rounded transition to the flat mounting face.

* **B05** includes the curved chrome face, returns, two mounting bridges and four slots. The assumed US plate pattern is 177.8 × 120.65. Check the actual mounting points and bracket spacing before drilling.
* **B06–B08** include the revised [rear pad](../rear/README.md), relief over the plate, two lamp pockets, hollow guards with bosses and studs, and a separate tow plug. Lamp bodies, studs on the rubber top and body-side attachment hardware need further work.
* **B10** uses a single left exhaust cutout. Check the installed muffler and tailpipe. The fit study does not establish exhaust clearance, impact behaviour or rubber compression.

## Verification and reproduction

The [hatch](Hatch-fit.json) and [bumper](Bumper-fit.json) checks cover 49 and 25 candidate pairs within each assembly and against nearby active parts. No common solid volume was found in the closed position. The code skips solid intersections for touching boxes with at most 0.0001 mm overlap. These checks do not prove positive clearance or physical fit.

The generators reopen native and STEP solids. The [adaptive integration report](exchange.json) retains volume differences above 0.1 mm³ for B06 and both guards, up to 2.337 mm³ per guard. The [independent surface checks](surfaces.json) compare the trimmed faces in both directions. See also [master pad checks](../rear/surfaces.json). The sampled surfaces agree within 0.001 mm between files. This comparison says nothing about accuracy against an original part.

From the repository root, with the [master build dependencies](../master/README.md), create the standalone assemblies before rebuilding the master. The scripts use the existing chassis study, rear pad and master occurrence metadata.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/tail/hatch.py
& $fc cad/tail/grille.py
& $fc cad/tail/details.py
& $fc cad/tail/rearbar.py
& $fc cad/tail/save.py Hatch
& $fc cad/tail/save.py Bumper
```

Follow the [master rebuild](../master/README.md) for installation, exchange checks, fit checks and meshes. To regenerate the review sheet from those meshes, run Blender 3.5 and Python with Pillow and Windows fonts.

```powershell
blender --background --factory-startup --python-exit-code 1 --python cad/tail/studio.py -- Lid Underside Tray Rear Inside
python cad/tail/board.py
```

A useful [fit report](https://github.com/TK0130/Open-914/issues/new) includes the model year, engine, component key, measuring tool and photos showing both endpoints. Priority dimensions are the lid diagonal, hinge centres, grille pitch, letter centres, the plate recess at top and bottom, the guard holes and a section through the bumper return.
