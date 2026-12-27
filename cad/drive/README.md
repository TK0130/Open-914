# 1974 US 914-4 | Manual drivetrain

[Inspect in 3D](https://tk0130.github.io/Open-914/#drivetrain) · [FreeCAD](Drivetrain.FCStd) · [STEP](Drivetrain.step) · [210 occurrences](parts.json) · [Modeling progress](../../bom/README.md)

**Image reference CAD.** This study covers the manual clutch, external side-shift gearbox, open differential carrier, output flanges, both half-shafts and wheel ends. It uses a common four-cylinder layout for the US 1.8 and 2.0. The master pairs this assembly with a separate [GA 2.0 engine and flywheel](../ga/). The fork and cable actuation, gearbox internals, ring and pinion, differential gears and bearings, trailing arms and vehicle mounts still need work. The [arm study](../ga/README.md#trailing-arms) records outstanding console and rail conflicts. A [separate rear carrier study](../ga/README.md#rear-bearing-carriers) adds the bearing seats, retainer plates and hardware. These solids do not transmit torque or simulate suspension travel.

**Fit issue to resolve first.** The estimated output width from an earlier factory section is roughly 11 mm greater than this model’s 236 mm between metal faces. Check the actual gearbox and installed axle lengths before using the assembly for any fit decision.

![Drivetrain with gearbox, clutch, half-shaft and wheel-end detail](review.png)

The [mounted drivetrain study](../ga/README.md#mounting-datums) retains the bell face at X 1744 and output at X 1940. It revises the carrier and rail locations and uses the later fork study. [Review the assembly](https://tk0130.github.io/Open-914/#mounted) or [download the 705-piece comparison](../ga/MountedDrive.FCStd). Body fit remains open.

## Axial section

![CAD sections through the right output, joints and rear wheel bearing](section.svg)

The [dimension report](interfaces.json) comes from the saved solid boundaries. This section cuts through the centers of a pair of CV balls. At the rear wheel bearing, the balls in the other row are staggered out of the section plane. The disc and wheel are hidden. The complete assembly includes the rear disc and its fasteners.

## Datums and evidence

Coordinates are mm in the master frame. X increases aft, Y points toward the passenger side and Z points up. The axle line comes from the [existing wheel study](../fitments/), at X 1940 and Z 150. We placed both joint axes on that line for a static comparison. A physical car may have different plunge, offset and articulation on each side.

| Feature | Evidence and interpretation |
|---|---|
| Wheel interface | The [rear disc study](../discs/) sets the four wheel holes on a 130 pitch circle, the two retaining screw axes at radius 70 and the 90 center bore. The 72.5 height disc puts the inner hat face at absolute Y 726.0. The new hub stops at 725.9. The fastener clearances use cylindrical envelopes without thread flanks. |
| Output position | The [factory service section, PDF page 75](https://bowlsby.net/914/Classic/zMan_1970-71_ServiceInformation.pdf#page=75) shows the early transmission in longitudinal section. In a 1130 × 835 crop covering 11.5–92% of page width and 43.5–90% of its height, the output flange spans about 158 pixels transversely across its diameter and the faces are about 376 pixels apart along the axle. Correcting for the crop's different horizontal and vertical scales and using a 94 mm joint gives roughly 247 mm between ends. The installed model uses 237 mm between the two inboard joint faces (±118.5). A 0.5 gasket allowance puts the modeled metal output faces at ±118.0. The roughly 11 mm discrepancy between the image estimate and the modeled metal span remains unresolved. These image estimates need measurements on a 1974 case. |
| Shaft length | [Replacement shaft listings for 914 332 009 03](https://www.autodoc.parts/car-parts/oem/91433200903) include a 515 length and 94 joint diameter. The model interprets 515 as the span across both outer race faces on each shaft, placing the outer joint at absolute Y 633.5. The listing does not establish installed plunge, the original bar length or the datum convention. |
| CV hardware | [PET 501-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241), items 20–33, specifies four M8 × 45 screws, two 10 × 20 pins and two paired plates per joint. [Replacement boots](https://partworks.de/4x-CV-joint-boot-for-PORSCHE-911-2-0-F-912-914-2-0-90133229311) suggest a 78 pitch circle, 8.6 screw clearance and 21/94 diameters. The molded boot and metal cap follow the [four-cylinder assembly](https://www.autoatlanta.com/products/cv-boot-with-flange-914). The boot and band remain details of the parent axle because the PET individual replacement rows are marked for the six. |
| Spline counts | The [axle discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/710273-cv-joint-spline-count-compatible-oe-pn-914-332-029-03-a-print.html) distinguishes a 33-spline four-cylinder pattern from some 25-spline replacement assemblies. Count an actual bar before matching. The wheel interface uses the [37-spline four-cylinder configuration](https://patrickmotorsports.com/collections/patrick-motorsports-parts-kits/products/dri91433106507pms). Only the spline count is taken from the conversion listing. This model retains four lugs. All tooth shapes here are approximate straight-sided profiles. |
| Rear bearing | [Published envelope](https://www.mecatechnic.com/en-GB/p/rear-wheel-bearing-for-porsche-914_RS90515) of 42 bore, 75 OD and 37 width. PET lists alternatives for item 10. The study tracks 999 053 034 00 and does not resolve production substitutions. Groove profiles, 14 balls per row, seals, spacing and the turned fits are estimates. Bearing cages and the trailing-arm retaining plates are absent. |

## Gearbox and clutch

The separate [rear mounting study](../ga/README.md#rear-transmission-mounts) revises the fork direction and spacing. Use [the trial cover](https://tk0130.github.io/Open-914/#fork) for review of the mounting slots. The installed TailCase still has the earlier outboard-facing slots.

[Case](https://tk0130.github.io/Open-914/#transaxle) · [Output flanges and carrier](https://tk0130.github.io/Open-914/#diff) · [Clutch stack](https://tk0130.github.io/Open-914/#clutch)

![Bell housing, rear cover and exploded castings](case.png)

The [WEVO identification photographs on page 6](https://356-5speed.com/wp-content/uploads/2018/07/wevo-356-5-speed-manual_180426.pdf#page=6) distinguish the later side-shift casting by the recessed external shift ball, ribs and open mounting slots. Use the early factory section only for the central layout. The approximate ratio of the bell-face distance to the output flange diameter is 335/158, giving about 199 mm. The model uses a 196 mm setback from the axle. The input centerline is 66 mm higher by assumption. Neither coordinate is a factory installation dimension.

[Case and side cover](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=179), [rear cover](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=183), [side selector](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=193) and [open differential](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=196) establish the component breakdown. The body is hollow with reinforcement webs, an offset starter pocket, bored bosses, a removable intermediate plate and slotted tail supports. The output seal is 45 × 68 × 10 and the selector seal is 15 × 24 × 7 per PET. The open carrier has 12 clearance holes corresponding to the listed ring-gear fasteners. The casting sections, hardware spacing, bearing seats and shaft heights need direct measurement.

[PET 301-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=175) and the [Sachs specification](https://www.mecatechnic.com/en-GB/p/sachs-clutch-disc-for-porsche-914-1970-1976_RS13391) support a 215 plate and 24-tooth center. [PET 301-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=177) shows the guide and release bearing. The two drilled facings, carrier, pressure ring, perforated cover and diaphragm are separate. The input member ends at the forward gearbox wall. A [builder's 914/901 measurements](https://grassrootsmotorsports.com/forum/build-projects-and-project-cars/71-fiat-850-spider-a-sub-liter-beater/66920/page8/) put the pilot 5 mm beyond the bell face and the resting release bearing 62.25 mm inside it. Those values drive this study. The gearbox year, wear and gauge method are unknown. The 48.25 mm released position reported there is outside this static model. Disc thickness, spring fingers, lift, splines and pilot fit remain provisional.

## Axles and hubs

[Left axle](https://tk0130.github.io/Open-914/#shaft) · [CV joint](https://tk0130.github.io/Open-914/#cvjoint) · [Cage](https://tk0130.github.io/Open-914/#cvcore) · [Hub](https://tk0130.github.io/Open-914/#rearhub) · [Bearing](https://tk0130.github.io/Open-914/#rearbearing) · [Disc fit](https://tk0130.github.io/Open-914/#rearfit)

![Exploded constant velocity joint and rear bearing](joints.png)

Each joint contains an outer race, six balls, windowed cage, inner star, spring washer, circlip, two seals, boot, end cap and mounting hardware. The [Type 1 and 914 comparison](https://www.thesamba.com/vw/forum/viewtopic.php?p=7487404) provides a starting point for the assumed 32 joint width and 15.75 balls. The five-degree alternating tracks, cage windows and ball pitch are a static reconstruction. They do not define conjugate tracks, joint travel, preload or assembly instructions. The rear stub uses the catalog's 4 × 40 cotter shown before bending. Nut, split pin, dust seals and bearing components remain independently selectable. Hover labels for subcomponents can identify their parent assembly.

### Wheel-end fit review

[Right-hand alternative in FreeCAD](RearAxleFit.FCStd) · [STEP](RearAxleFit.step) · [Dimensions, sources and checks](../catalog/README.md#rear-wheel-bearing-and-axle-hardware) · [Contact areas in mm²](axle-seats.json)

![Trial nut and stub thread section with cotter clearance](../catalog/axle-section.svg)

![Threaded stub axle, relieved clamping plate and hub journal](axle-fit.png)

The 42 mm journal now seats against both inner races. The races meet at absolute Y 679.75 and seat between the stub shoulder at 661.25 and the hub shoulder at 698.25. The 3.4 washer spans 730 to 733.4. The hole through the M20 × 1.5 thread remains at 747. These are nominal model stations. Actual interference, bearing preload and thread phase require measurements.

The 44-part review assembly uses the alternate bearing and low castle nut in place of the installed variants. Its inboard race contacts the stub over only 25.23 mm². Confirm the shoulder and corner radii before inferring that this surface can carry load. The assembly omits the disc and retainer screws to expose the bearing interfaces.

All four CV joints retain their shaft and flange datums. The paired plates have a relieved underside at the boot neck and a separate head-side chamfer. The seated screw length reaches 8.10 past the receiving face. The smooth receiving bores cannot establish thread engagement or safe bolt length.

## Verification and next measurements

[Mesh closure and area](checks.json) · [Installed interference](interference.json) · [Static gaps in mm](dimensions.json) · [Adaptive STEP checks](exchange.json)

The installed check compares each new solid with its neighbors, including the existing disc screws, rear rims and body. The 1,210 checked pairs returned zero common solid volume at the recorded precision. The gap audit includes 52 required contacts across the two wheel ends and four CV joints. The two wheel hubs sit 0.10 mm from the inner disc faces. Each shaft has 0.50 mm between the CV race and its mating metal flange for the gasket. The static gaps serve to locate interfaces for review. They are not manufacturing tolerances. The separate [rear tire and wheel conflicts](../fitments/README.md#wheels-and-brakes) remain open.

Four parts need adaptive integration because ordinary STEP mass calculations differ across trimmed surfaces. The exchange report compares the native and reopened boundaries in both directions and recalculates volumes and centroids with OCP. STEP may split or merge periodic edges. Independent checks require boundary and centroid errors below 0.001 mm and volume difference below 0.1 mm³. These limits check file conversion only.

To improve this study, measure the bell face to differential axis, both output faces against the case center plane, the distance between CV faces at ride height, the bare axle spline diameters and the hub's bearing shoulders. Include the gearbox code, the axle type, the measurement tools and any replacement history in a [fit report](https://github.com/TK0130/Open-914/issues/new).

Rebuild from the repository root using the [master guide](../master/README.md). The section and interface inputs live in [layout.py](layout.py), [gear.py](gear.py), [clutch.py](clutch.py), [shafts.py](shafts.py) and [hubs.py](hubs.py). Run the drive assembly before the master, then the installed check and adaptive exchange checks. Regenerate the alternate corner with [axle_fit.py](../catalog/axle_fit.py) after rebuilding the hardware, bearing and wheel ends. The [fit checks](../catalog/axle_check.py), [nut section](../catalog/axle_section.py) and [CV section](../catalog/cv_section.py) use FreeCAD Python. For the section, run `cad/drive/sections.py` in FreeCAD Python and `python cad/drive/drawing.py`. For the sheets, run Blender 3.5 with `--background --python cad/cabin/studio.py -- Drive Box Joint Star WheelEnd Stack Shaft Tail Hub Casting`, then `python cad/drive/board.py` with Pillow.
