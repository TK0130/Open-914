# R04 · Rear structure

[Rear FreeCAD document](rear.FCStd) · [Rear STEP](rear.step) · [Combined STEP](chassis.step) · [Combined native file](chassis.FCStd) · [Hinge cups, hardware and formed details](detail.md) · [Member map](rear-manifest.json) · [Dimensions](rear-dimensions.json) · [Check endpoints](rear-checks.json)

![Rear trunk and engine compartment](../docs/rear.png)

The rear module uses the same centerline, front floor locating reference and nominal cabin floor plane as the [center tub](README.md). X increases rearward, Y to the car's right, Z upward. Lengths are in mm. The paired boxes begin at the rear cut of the center longitudinals. The center and rear parts of these service assemblies share PET positions. The tracker links shared positions to the combined STEP.

**Use as a survey model only.** No shell has been measured for this revision. Gauge, section transitions, overlaps, hole patterns, tower geometry, clearance and load capacity are unverified. Never position pivots, drill, weld, lift, align or order structural parts from this geometry.

## Identification and references

| Members | Construction | Reference and open issues |
|---|---|---|
| R01 | Upper engine firewall with folded header and four recessed fields | [US PET 801-15, item 10](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296). See [U07–10](upper.md) for the targa crown and rear window surround. |
| R02, R03 | Two-level luggage floor, inclined step, stamped ribs, circular drain lands and front wall | [US PET 801-10, item (10)](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=293) lists 914 507 015 10 for the US through MY74. [PP335](https://www.restoration-design.com/store/product/PP335) is a repair region with a different supplier cross-reference. The cut boundary remains open. |
| R04 | Rear cross panel, light apertures, lock opening and lower pressings | PET 801-20, item 3 and [PP334](https://www.restoration-design.com/store/product/PP334). Check rear bumper attachment stack and lamp flange depth on a US shell. |
| R05 | Ribbed heat shield under trunk | PET 801-10, item 17. Attachment tabs, air clearance and exhaust envelope need a survey. |
| R06 L/R | Open-ended hollow longitudinal sections, rising webs, corrugations and access openings | PET 801-10, item 1. [PP351](https://www.restoration-design.com/store/product/PP351) and [PP331](https://www.restoration-design.com/store/product/PP331) show the change in height and stamped skins. Nested doublers and original seam positions are unresolved. |
| R07, R08 L/R | Inner console with pivot sleeve, triangular cheek and gussets, plus outer pad with three bosses | PET 801-10, item 2 and [PP318](https://www.restoration-design.com/store/product/PP318). [Passenger-side repair photographs](https://zyyz.com/motorsport/project_914_03_02.htm) distinguish inner and outer sections. The body-side pad is an interface proxy. The removable bearing carrier, shims and trailing arm are separate future models. |
| R09 L/R | Engine carrier brackets with side webs and mounting bores | PET 801-10, item 3. The separate [side-shift support](ga/README.md#engine-support) compares the hardware to these pockets. Check the original bores and plate offset before using either study. |
| R10, R11 L/R | Asymmetric engine shelves and seal channels | [PP319L](https://www.restoration-design.com/store/product/PP319L), [PP319R](https://www.restoration-design.com/store/product/PP319R) and [PP350](https://www.restoration-design.com/store/product/PP350). Supplier side labels and cross-references differ from PET. The register uses vehicle sides from PET and treats the shelf as a region of the assembly. |
| R12 L/R | Tapered shock tower study with crown, opening and reinforcement | PET 801-10, item 15. Model extends the reinforcement into a provisional tower. Top seat inclination, underside relief and rail continuity need measurement. |
| R13, R14 L/R | Trunk sides, gutters and engine side closures | PET 801-15, item 13. The 73-on US baffle entries are provisionally associated with GA. Verify the EC panel suffix. [U14–16](upper.md) extend the wheel tubs. See [E02](exterior.md) for the outer quarters. |
| R15, R16 | Right battery pedestal, cutout, raised floor, folded tray lips and holes | PET 801-15, items 23 and 22. [PP317](https://www.restoration-design.com/store/product/PP317) and [PP316](https://www.restoration-design.com/store/product/PP316). Verify clamp location and clearance to the engine lid. |

The [Martin Mid Engine 1972 restoration](https://www.martinmidengine.com/1972-porsche-914-17l) informed relative placement and sheet shapes only. The [2019 repair catalog](https://www.restoration-design.com/pdf/RestorationDesign-Catalogue.pdf#page=23) identifies photographed repair parts. No third-party photos are included.

![Inboard view of the right console and longitudinal](../docs/consoles.png)

## Reference geometry

[Workshop manual, group 8](https://www.ifixit.com/Document/aAOKKbQxSVbGeMVx/Group-8-Body.pdf), sheet 18.1-2/3, figs. 16–18 gives q = 778 from the tail flange to the forward vertical floor feature, r = 1,359 across the opening and s = 1,588 diagonally across the seal seat. These are different endpoints. Applying s and r to a rectangular, level opening yields a projected fore-aft span of about 822 mm. The model offsets the front seal lip from the floor wall accordingly. The rear station X = 2,740 and lip Z = 612 are assumptions. The four check lines are hidden by default in FreeCAD and excluded from STEP.

Underbody c = 846 is a gauge-head distance with 182 mm projection per sheet 18.1-3/1. It is deliberately unassigned. Locate the actual form bead, gauge axis and outer attachment before applying it. Measure left and right pivot centers and axes, outer shim planes and bolt patterns, tower seats and carrier mounts in one frame. Verify the engine seal and rear glass profiles on an undamaged shell. Use [the survey form](../docs/survey.md).

## Build order

Use FreeCAD 1.1's Python for each generator, then a Python environment with the [preview dependencies](../scripts/requirements.txt) and Node for the tracker checks. Run from the repository root. The last generator reads the saved front, center, rear, upper, exterior, trim and glazing documents and exports the combined STEP and FreeCAD assembly. Each generator replaces its own outputs.

```powershell
$fc = 'C:\Program Files\FreeCAD 1.1\bin\python.exe'
& $fc cad/center.py
& $fc cad/front.py
& $fc cad/rear.py
& $fc cad/upper.py
& $fc cad/exterior.py
& $fc cad/trim.py
& $fc cad/glazing.py
& $fc cad/lighting.py
foreach ($view in 'center','front','underbody','rear','consoles','seat','upper','cowl','targa','arches','structure','exterior','door','lids','roof','open','chassis','tail','engine','bumpers','rockers','windshield','backlight','door-glass','regulator','raised','headlamp','lift','signals','tail-lamp','mirror') { python scripts/preview.py $view }
python scripts/tracker.py
python scripts/verify.py
```

The generator checks positive solid volumes, pairwise common volume above 0.01 mm³, and the STEP reimport against the native part names, volumes and centers of mass. These tests check digital consistency only. They do not establish a load path, welding access or as-built tolerances.
