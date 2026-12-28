# 1974 US 914-4  |  GA 2.0 engine

[Open engine in 3D](https://tk0130.github.io/Open-914/#engine) · [Crank angle](https://tk0130.github.io/Open-914/#crank) · [Installed powertrain](https://tk0130.github.io/Open-914/#powertrain) · [FreeCAD](GA20.FCStd) · [STEP](GA20.step) · [365 occurrences](parts.json)

**Image reference CAD.** This is a partial Type 4 engine for visual review. Its casting shapes, deck stack, port geometry and installation coordinates need measurement on an identified GA engine. Do not take machining, compression, bearing, cooling or assembly specifications from these files.

[![GA engine, crank group, case section and both faces of the cylinder head](review.png)](https://tk0130.github.io/Open-914/#engine)

[Check rear wheel clearance and the spring stack](#rear-wheel-validation). [Review the cabin and mounted drivetrain](#cabin-registration) or [compare the previous mounting study](#mounting-datums).

## Inspect the assembly

| View | What to inspect |
|---|---|
| [Case halves](https://tk0130.github.io/Open-914/#gacase) | Separate the two halves to inspect the main bearing webs, lower cam tunnel, sump opening, breather tower and cylinder registers. |
| [Crank and pistons](https://tk0130.github.io/Open-914/#crank) | Move **Crank** with **Explode** at zero. The adjacent car-forward throws reach outer dead centre together while the other pair is at inner dead centre. |
| [Single cylinder](https://tk0130.github.io/Open-914/#piston) | Explode the forward right barrel to expose the three rings, relieved skirt, oil drillings, pin bosses, pin, bush, rod and bearing shells. |
| [Right bank](https://tk0130.github.io/Open-914/#gabank) · [Bare head](https://tk0130.github.io/Open-914/#gahead) | Inspect the two registers, chambers, intake face, underside exhaust openings, pushrod holes, stud rows, cover lip, gasket and wire clip. |
| [Clutch interface](https://tk0130.github.io/Open-914/#flywheel) | Check the starter rim, stepped flywheel, retaining plate, five bolts and pilot sleeve against the [previous drivetrain study](../drive/). |

![Horizontal section through the four cylinder axes](section.svg)

The [section](section.svg) comes from the closed wires cut at vehicle Z 216 mm through the saved FreeCAD solids. X increases toward the rear. Positive Y is the passenger side. F and A mean forward and aft in the car. Barrel suffixes A and B identify a local casting pattern rotated 180° on the other bank. They do not denote factory cylinder numbers.

[![Right forward piston and barrel separated for inspection](piston.png)](https://tk0130.github.io/Open-914/#piston)

## Valves and springs

[Assembled right head](https://tk0130.github.io/Open-914/#valves) · [Cylinder side](https://tk0130.github.io/Open-914/#chambers) · [Intake](https://tk0130.github.io/Open-914/#intake) · [Exhaust](https://tk0130.github.io/Open-914/#exhaust) · [Keepers](https://tk0130.github.io/Open-914/#locks) · [14-piece STEP](ValvePair.step)

[![Valve assembly and exploded parts](valves.png)](https://tk0130.github.io/Open-914/#valves)

The engine contains four intake and four exhaust assemblies. Each has seven solids. Use **Explode** on a single valve to see its seat insert, guide, coil spring, retainer and two tapered keepers. The small STEP contains the two right forward assemblies in vehicle coordinates. The two sections below cut the right aft pair through the stem axes. [Measured model dimensions](valve-dimensions.json) are in mm.

![Intake and exhaust valve sections through the actual solid models](valves.svg)

| Feature | Evidence and application |
|---|---|
| Parts and applicability | Porsche USA [113-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=90) and [113-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=91) give the guide references, order of parts, four valves of each type, eight springs, eight concave retainers and sixteen keepers. Position 16 groups successive GA serial ranges. The 006 050 through 016 000 interval includes the 1974 study. |
| 039 109 601 G intake | [Hoffmann Speedster](https://en.hoffmann-speedster.com/intake-valve-42mm-914-912e-2.0) lists 42 × 8 × 117. [AE V94551](https://www.kmotorshop.com/en/article-detail/view/62733/intake-valve-v94551-ae-039109601g-1424-032-3996) lists 41.9 × 8 × 116.8 with a 45° seat. The model uses the nominal dimensions. The [AA replacement photograph](https://aapistons.com/products/42mm-intake-valve-2-0l-porsche-914-912e) informs the margin, curved tulip and groove layout. |
| 039 109 611 L exhaust | [Design911](https://www.design911.co.uk/p/exhaust-valve-porsche-914-20l_2/) gives 36 × 9 × 117 and 45°. The [SI replacement catalog](https://sivalves.com/wp-content/uploads/2024/04/SI-2024-Catalog-V1.pdf#page=49) documents a multi-groove 9 mm stem. The model represents the exterior only. |
| Guides | [021 101 403 A replacement](https://www.coolairvw.co.uk/product/021101403a-8mm-inlet-valve-guide/) gives 12 OD and 58 length. [FVD 039 101 421](https://www.fvd.net/en/shop/valve-guide-outlet-039101421eq-039101421~p270395) lists a 55 mm envelope length. Exhaust body OD 13 is an estimate. The [later 039 101 403 image](https://sierramadrecollection.com/products/porsche-engine-valve-guide-914-912e-75-76-039-101-403) informs the lead and shoulder only. PET calls both selected rows first oversize. Confirm repair size, projection and guide fit separately. |
| 021 109 623 E spring | [CSP replacement data](https://www.csp-shop.com/en/engine/valve-spring-109-623-021e-31828a.html) gives about 34.06 OD, 24.28 ID and a load reference at 39.6 height. The model uses that height for display. The wire section follows the diameter difference. The 5½ turns, end pitch and grind follow the approximate form in PET. No rate, fatigue, preload or coil-bind calculation. |
| 021 109 641 B and 113 109 651 A | [CSP](https://www.csp-shop.com/en/engine/valve-spring-retainer-109-641-021b-24486a.html) gives a 24.1 mm pilot. The [JBugs keeper photo](https://www.jbugs.com/product/113109651A.html) shows the split and three ribs. Cone angle, rib radii and groove spacing are reconstructed. Keeper bores follow the two nominal stems. Verify the exhaust locks on an original 9 mm stem. |

The [head photos](https://aapistons.com/products/aa-2-0l-porsche-914-912e-aircooled-cylinder-head-3-stud) guide the locations of the inboard intakes and outboard exhausts. Both heads now have stepped pockets, separate insert rings, guide drillings and four spring pads. The intake flange and passage centres moved toward the cylinder to retain a wall behind the spring seats. Valve axes remain parallel to the cylinder axes as a provisional simplification. The 45 and 39 mm insert ODs are estimates. Their catalog link identifies the parent head.

The saved model leaves an intentional 0.113 mm separation at the 45° seat, 0.045 mm radial stem gap and 0.10 mm between keeper halves. These display gaps make the parts separable and do not specify service clearances. The **Crank** control only moves the lower assembly. Valve lift, cam timing, rocker geometry and piston clearance under lift are unverified. A useful next measurement is the valve axis relative to the head deck, with the stem tip, guide end and spring platform measured from the same datum.

## Camshaft to rocker arms

[Complete valve train](https://tk0130.github.io/Open-914/#timing) · [Camshaft](https://tk0130.github.io/Open-914/#camshaft) · [Gear pair](https://tk0130.github.io/Open-914/#camgears) · [Pushrods](https://tk0130.github.io/Open-914/#pushrods) · [Left rocker arms](https://tk0130.github.io/Open-914/#rockerarms) · [Installed rockers](https://tk0130.github.io/Open-914/#rockerfit) · [Valve drive STEP](ValveDrive.step)

[![Valve train, cam, rocker assembly, tube and left head](timing.png)](https://tk0130.github.io/Open-914/#timing)

The 126-piece STEP contains the 14 cam and gear components, 40 lifter and pushrod components and 72 rocker components. The browser adds the 56 existing valve parts for context. Choose [Single pushrod](https://tk0130.github.io/Open-914/#follower) and move **Explode** to see the two seal grooves and hollow rod.

**Static inspection only.** All eight valves are shown closed. The four shared lobes are turned away from opposing followers to expose the base circles. This artificial pose has no corresponding crank angle. The viewer crank control excludes the cam and valves.

![Oblique section through the right forward intake pushrod, lifter and rocker cup](pushrod.svg)

The [axis check](axis_check.py) reads the spherical faces of both rod ends and both sockets from the reopened engine. It measures the tube relative to that axis and the adjuster face relative to the valve tip. [Results for all eight rods](rocker-dimensions.json) use mm. The 0.055 radial rocker gap, 0.13 ball radius difference and 0.15 cam gap are display allowances. The section follows the two ball centres and vehicle vertical, so it cuts the lifter at an angle.

| Reference | How it was used |
|---|---|
| Porsche USA [crankshaft](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=83), [head hardware and valve drive](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=90), [bearing sets](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=141) | Plate 113-05 locates the paired arms, shaft, spring, washers, blocks, adjusters and tube seals. P092-30 is the pushrod in this plate despite the catalog wording. The cam wheel and five rivets share the cam assembly reference. Verify the actual gear grade and engine number. The six split shells use the 27.5 mm OD family. The bearing breakdown, arms and tubes retain unresolved numbers where applicable. |
| [914 workshop manual, engine chapter](https://www.scribd.com/document/968307588/Porsche-914-Owners-Workshop-Manual) | The model uses 25.00 mm cam journals, 23.97 mm lifters and 19.96 mm shafts within the listed 24.99–25.00, 23.96–23.98 and 19.95–19.97 ranges. The adjuster positions represent 0.15 intake and 0.20 exhaust cold gaps. Thread envelopes omit the helical cut. |
| [Hoffmann non-hydraulic rod](https://en.hoffmann-speedster.com/push-rod-type-4-except-hydraulic-tappet) and [VW Classic Parts 021 109 301 A](https://www.volkswagen-classic-parts.com/catalog/en_global/part/021109301A) | Listings differ at 270 and 271 mm. The study uses a nominal 270 mm envelope, 260 mm centre distance and estimated 5 mm ball radii. The axial drilling removes the extreme tips. Verify effective length between seat datums. |
| [Febi 06594](https://www.simplycarparts.co.uk/products/6594), [mechanical lifter photo](https://www.coolairvw.co.uk/product/021109309g-type4-cam-follower-lifter-mechanical/) and [208 mm replacement tube](https://www.coolairvw.co.uk/product/021109335c-type4-pushrod-tube/) | 24 × 50 nominal lifter, flat foot, neck, lateral oil hole and deep cup. The stepped tube uses 21.3 and 25.1 groove root diameters based on catalog seal sizes. These replacement images do not establish GA part suffixes, seal squeeze or oil flow. |
| [NOS inlet arm](https://www.coolairvw.co.uk/product/022109443-type4-rocker-arm-inlet/) and [Type 4 rocker set](https://germansupply.com/rocker-arm-set-type-4-engine-10mm-adjusters-early-style.html) | The relieved forging, pivot boss, offset socket and assembly order follow the photos. The 10 mm slotted adjuster and locknut follow the late pattern. Lever ratio, contact patch, pad widths, spacer preload and support locations need measurements on original parts. |
| [Camshaft photograph](https://images.ca.khaos-cdn.net/2019%20Images/2019%20Website%20Images/021109021.jpg), [wheel photograph](https://www.aircooledlegend.com/cdn/shop/products/WC-00-273.jpg?v=1631182457&width=533) and [Schleicher replacement cams](https://www.ahnendorp.com/VW-Type-4---Porsche-914-engineparts-and-machining/Camshafts-and-Supplies/Schleicher-Camshafts-117/) | Four lobes and three journals. Counting repeating rim features in the wheel image suggests 56 teeth. The 28-tooth pinion follows the 2 to 1 speed ratio. Opposite-hand ruled flanks approximate the appearance only. The tangent lobes use a trial 7.5 mm rise informed by aftermarket examples. Tooth mesh, helix, backlash, ramp shape, lift law and phase need original drawings or measurements. |

**Changes to the castings.** The study places the cam axis 98 mm below the crank and adds a gear recess. Each angled tube passage follows a separate rod from its shared lobe station to its bank's staggered rocker socket. The lower exhaust passages and pads move between the tubes. Raised shaft supports, local gasket reliefs and 16 mm deeper covers with matching bails provide room for the arms. These changes solve fit in this model. Please verify the cam centre distance, head port positions, cover depth and gasket profile on an original GA before designing mating parts.

## Oil service components

[Case underside](https://tk0130.github.io/Open-914/#oilfit) · [Oil service set](https://tk0130.github.io/Open-914/#oil) · [Pump](https://tk0130.github.io/Open-914/#oilpump) · [Gears](https://tk0130.github.io/Open-914/#pumppair) · [Filter](https://tk0130.github.io/Open-914/#oilfilter) · [Strainer](https://tk0130.github.io/Open-914/#strainer) · [Sender](https://tk0130.github.io/Open-914/#sender) · [Pressure valves](https://tk0130.github.io/Open-914/#pressure) · [71-piece STEP](Lubrication.step)

[![Oil pump, filter, sump and pressure control components](oil.png)](https://tk0130.github.io/Open-914/#oilfit)

The oil service set adds 71 installed solids across 40 catalog rows. Positions, fastener seats, threads, cover depths, sump pads and bores are reconstructed. Several pieces share a parent number. The model omits the pickup tube and its retaining hardware, internal galleries, filter media and bypass valve. The sender wire, cable clips and oil pressure switch remain open. **The model does not establish a functioning oil circuit, service clearances or sealing pressure.**

| Reference | Application and uncertainty |
|---|---|
| Porsche US catalog [111-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=76) and [114-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=95) | Pump, filter, valve and strainer order. Four M8 × 32 mounting studs, four internal M6 nuts, two M8 × 35 filter studs and two M6 × 10 cover screws. The 1.8/2.0 M8 strainer cap entry P096-25 has no confirmed number. The catalog's numbered 1.7 cap does not establish the GA number. |
| [Original Type 4 pump teardown](https://www.thesamba.com/vw/forum/viewtopic.php?t=699156), [casting](https://www.thesamba.com/vw/gallery/pix/1774369.jpg), [inside face](https://www.thesamba.com/vw/gallery/pix/1774366.jpg) and [idler](https://www.thesamba.com/vw/gallery/pix/1774378.jpg) | Two lobes on the outer casting, idler pin, four nuts, cover recesses, drive tang and nine teeth. The 24 mm gear width and the example's 0.550 inch pin and 0.552 inch bore anchor the model. The 25 mm centres and rounded flanks are estimates. The 0.0254 mm radial difference reflects that example alone. |
| [Mahle OC 28](https://www.ws-autoteile.com/en/i72832/mahle-oelfilter-oc28) | Replacement reference for 021 115 351 A. The model uses 93.2 mm maximum OD, 96 mm overall height, 62 mm seal ID and a nominal 3/4 inch interface without the 16 TPI thread. The photograph informs the rolled edge, grip band, eight inlet ports and black shell. The console shape and oil passages are provisional. |
| [Type 4 strainer](https://www.coolairvw.co.uk/product/021115175-oil-strainer/) | The 28.2 mm pickup bore, raised collar, tapered gauze and slotted rim follow the part listing. The gauze is a thin continuous shell. Lid ribs, diameter and depth are inferred. Both paper gaskets and the separate C12 × 18 seals are modeled. |
| [Original sender and cover photos](https://www.ratwell.com/technical/VDOGauges.html) | The dashboard includes a temperature gauge, so this build uses the 039 101 267 plate with angled boss, M14 sender, gasket and 039 101 275 wind cover. Pocket shape, sender projection, terminal and cable opening need measurements. Confirm which gauge and cover the car has. |
| [Main piston dimensions](https://volkswagen.steingruppe.de/detail/index/sArticle/128841), [control spring](https://www.coolairvw.co.uk/product/021115421b-type4-oil-pressure-relief-spring/) and [secondary plug location](https://www.thesamba.com/vw/forum/viewtopic.php?start=0&t=610140) | Primary 16 × 24 mm piston and 15 mm spring envelope. The B spring is a study choice. The catalog lists another revision. The M22 and M16 plugs, copper rings and secondary spring follow plate 114-00 for the selected early GA range. The smaller piston, installed lengths and both spring rates require verification. |

![Pump cross section and sampled separation](pump.svg)

The [saved-solid check](oil_check.py) measures the filter, pin, bore, strainer neck, piston, terminal clearance and cam tang. It also rotates the two gears in opposite directions in 2° increments over a 40° tooth pitch. [All 21 samples](oil-dimensions.json) have a positive gap. The gears cannot drive each other at the illustrated phase. Establish the real tooth form and centres before studying operation.

## Oil cooler

[Open cooler in 3D](https://tk0130.github.io/Open-914/#cooler) · [FreeCAD](Cooler.FCStd) · [STEP](Cooler.step) · [24 pieces](cooler.json) · [Internal checks](cooler-fit.json)

![Standalone oil cooler and stepped seals](cooler.png)

This separate study follows the Porsche [114-10 drawing](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=101), the [Cool Air replacement images](https://www.coolairvw.co.uk/product/021117021b-type4-oil-cooler/), the [AKS DASIS 046013N listing](https://www.autodoc.parts/car-parts/oem/021117021b) and [10 mm seal reference](https://www.bughaus.com/Oil_Cooler_Seals_-_021117151A.htm). It uses a 130 × 75 × 85 mm core, nine flattened passages, eight folded fin sheets, two header plates, a formed shroud, two sealing strips and two oil seals. The core dimensions come from a replacement listing. Fin spacing, header shape and mounting pattern are estimates. The flattened passages are solid envelopes. Only the two catalog rows for the cooler and seals are counted.

**Placement remains unresolved.** The [air flap discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/93504-pics-how-cooling-flaps-work.html) supports a passenger-side location. For a [trial placement](cooler-space.json), the seals meet the current fan face with the ports facing aft. The rectangular core envelope intersects C05 and R01. At Y 145, Z 216 the model gives 72.4 mm between C05 and the forward right cylinder fin, less than the assumed 75 mm stack. This is a conflict between provisional models. The cooler remains in local coordinates outside the installed master. Please measure the fan face relative to the bell, the port heights, three mounting stud centres and clearance to the firewall on an original car.

## Air cooling

[On the GA engine](https://tk0130.github.io/Open-914/#airfit) · [Cooling assembly](https://tk0130.github.io/Open-914/#cooling) · [FreeCAD](Cooling.FCStd) · [STEP](Cooling.step) · [56 occurrences](cooling.json) · [Firewall conflict](https://tk0130.github.io/Open-914/#airspace)

**The fan crosses the firewall in this trial.** The cooling files share the crank datum of GA20. Load the two files at their saved origins to reproduce the engine view. The installed master excludes the cooling study. All eight cooling presets download the separate cooling files, including when the viewer shows the engine or body for context.

[![GA cooling trial on the engine, split housing, radial fan, controls and cylinder covers](cooling.png)](https://tk0130.github.io/Open-914/#airfit)

| Inspect | Evidence and assumptions |
|---|---|
| [Impeller and pulley](https://tk0130.github.io/Open-914/#fan) | The [front and rear photos of a refurbished Type 4 wheel](https://www.aircooledshop.com/category-6/category-140/category-144/VW-021119113E.html?language=en) show four tie positions. I counted eleven blades between adjacent ties and nine webs behind the dish. The three M8 × 45 bolts and B8 × 15 washers follow [Porsche USA plate 115-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=103). The 236 mm outer diameter, 48 mm bolt circle, hub register, blade section and belt profile are estimates. The modeled M8 central bolt sits in the existing 10 mm crank drilling. Thread engagement and crank keying remain open. |
| [Fan housing](https://tk0130.github.io/Open-914/#housing) | [Front and rear photos of a 914 2.0 housing](https://www.craigslist.org/view/d/san-jose-porsche-engine-cooling-fan/sQT5yy3g4WJLed3JNJjLnS) show the asymmetric outlets, stepped intake, rib grid, case ears and split casting. The lid and eight M6 × 20 fasteners follow plate 115-00. Plenum sections, the 4 mm nominal wall and screw locations need measurements. The generator and heater connections remain open. |
| [Shaft and flaps](https://tk0130.github.io/Open-914/#flaps) | [Plate 115-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=110) and [Type 4 engine photo](https://www.ratwell.com/dotmac/Pictures/Engine2/06-AsymmetricFlaps.jpg) show a ribbed driver blade and a separate bent cooler guide. The pivot, clips, lever, clamp stack and guide are static. The return spring, guide hinge, mounting seats and hot travel still need verification. |
| [Thermostat](https://tk0130.github.io/Open-914/#thermostat) | [Ratwell’s Type 4 guide](https://www.ratwell.com/technical/Thermostats.html), [hardware photo](https://www.ratwell.com/dotmac/Pictures/Maintenance2/220-ThermostatHardware.jpg) and [installed routing](https://www.ratwell.com/dotmac/Pictures/AVP/82-Thermostat.jpg) support the 35 mm cold body, M8 × 15 bolt, M7 × 0.75 union and 469 mm cable. The script checks both tangents and the quarter-circle length. The roller radius, bellows folds, free tail, bracket position and cable tension need a GA sample. |
| [Cylinder covers](https://tk0130.github.io/Open-914/#tin) | [Plate 115-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=106) identifies 039 119 299 A on the right and 039 119 300 on the left through GA0 016 000. The [914 2.0 replacement set](https://lnengineering.com/rabys-aircooled-technology-porsche-914-2-0l-carbon-fiber-engine-tin-set/) shows the raised inlets, paired beads, plug apertures and scalloped intake openings. It is a composite replacement. The original pressing profiles, 1 mm nominal gauge, holes and returns are estimates. Lower deflectors, peripheral tin and seals remain open. |

The 30 study rows include P104-09 and P104-47 as diagram references. Their engine ranges name EC. The viewer withholds both numbers pending GA identification. The reference parts and subcomponents do not establish interchangeability or EC fit.

### Clearance and checks

[![Horizontal section of the modeled firewall, fan, housing and crankshaft](cooling.svg)](cooling.svg)

The [master comparison](cooling-space.json) tested 96 candidate pairs after bounding-box rejection across 1,389 active solids. The trial has 13 positive intersections involving the lower firewall C05, upper back panel R01, tunnel C03 and access lid C12. None involves the GA engine. The separate oil cooler remains unregistered and was excluded. Negative gaps give the axial distance by which the front of the cooling part passes the rear surface of the wall at that probe. They do not specify a repair or a translation for the drivetrain.

The [internal comparison](cooling-fit.json) found no shared solid volume above 0.001 mm³ in 137 candidate pairs. The export reopens all 56 solids. The [independent STEP audit](cooling-exchange.json) checks four parts that exceeded the first volume comparison, using trimmed-edge sampling and adaptive integration. These checks cover reproduction and a single static pose. They cannot validate factory tolerances, fan balance, running clearance, cooling performance or mounting fit.

**Measurements needed** — Please [report](../../CONTRIBUTING.md) the engine number, fan diameter, hub face to pulley lip, crankcase bell face to pulley lip and pulley-to-wall gap at the crank height on both sides. Include a side view with scale and the position of the engine support relative to the rear axle. These measurements will help distinguish body shape errors from drivetrain placement errors.

## Windshield and instrument hood

Inspect the [view through the glass](https://tk0130.github.io/Open-914/#dashglass), [bare dashboard from the same side](https://tk0130.github.io/Open-914/#dashback) or [strip alone](https://tk0130.github.io/Open-914/#dashstrip). The [82-part comparison](DashFit.FCStd) includes the cabin dashboard, cowl, windshield, flange, trim and new strip. The dashboard [STEP](../cabin/Cabin.step) and the strip [FreeCAD](DashSeal.FCStd) and [STEP](DashSeal.step) are separate. The strip is installed in the browser and comparison file only. The browser reduces the strip mesh to 84,000 triangles. All clearances use the original solids.

[PET 809-00, item 12](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=358) identifies **914 552 263 10**. The [replacement extrusion end view](https://914rubber.com/windshield-to-dash-seal) shows a crowned cap, extended lips and two rounded legs. The [carrier photo](https://zyyz.com/motorsport/images/IMG_2991.JPG) shows the shelf below the glass. [DashStrip](dash_seal.py) follows 21 sections across the existing U04 edge at 61 mm intervals. Each section follows the crown and rake of the windshield. The legs straddle the sheet below the butyl. The CAD leaves a small assembly gap for inspection. The actual jaw preload, free profile and cut length require a sample.

The [reopened solids](dash-glass.json) show 0.16 mm to U04, 0.22 mm to the pad, 1.85 mm to the butyl and 7.54 mm to glass. The seven candidate pairs have zero reported common volume. These are modeled gaps. See the [visibility test](../cabin/README.md#windshield-sightlines) for the change to the gauge hood itself.

After rebuilding the master, run `dash_seal.py` followed by `dash_seal_check.py` with the FreeCAD Python interpreter from the repository root under `cad/ga/`. Run `python cad/ga/cooler_web.py` after all the browser studies are built.

## GA fuel loop

[Fuel path](https://tk0130.github.io/Open-914/#fuelpath) · [Intake and fuel](https://tk0130.github.io/Open-914/#loopfit) · [Explode the new parts](https://tk0130.github.io/Open-914/#fuelloop) · [82-part FreeCAD comparison](LoopFit.FCStd) · [FreeCAD parts](FuelLoop.FCStd) · [STEP](FuelLoop.step)

The [1973–74 diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_Fuel_2.0L_1973-74.jpg) shows the pump feeding the right distributor, a front crossover, a separate feed for the cold-start valve and a regulator after the left distributor. The [Porsche parts list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=153) gives 210 mm and 820 mm for the two engine connections. The [generator](fuel_loop.py) retains the shelf holes, lower pipe and pump-end connection. Only the upper pressure pipe and its clip move to meet the short supply hose. The clip centre moves from (1391, 351, 387) to (1550, 375, 387) mm in vehicle coordinates.

| Feature | Basis | CAD choice |
|---|---|---|
| Injector drops | Four 3 inch legs and 90° elbows on the diagram | Four 76.2 mm swept elbows. The rail drop pitch follows the 80 mm modeled port spacing. The earlier 124 mm bench pitch was provisional. |
| Crossover | 34 inches | 863.6 mm along tangent arcs and straight sections |
| Short regulator feed | 4 to 6 inches | 140.93 mm from the left distributor |
| Cold start | 17 inches | 431.8 mm on the left rail takeoff. The earlier pressure-test plug remains on the bench only. |
| Fuel tube section | [PET 117-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=124) | 7 × 2.5 mm hose with local socket relief over the rolled ends |

[Hose lengths](fuel-lengths.json) include engagement. The [loop check](loop-check.json) records 28 local and 27 external candidate pairs with zero reported solid overlap. The 820 mm return now clears the left runner by 41.15 mm, the left aft sleeve by 64.15 mm and the distributor by 80.08 mm in this comparison. [LoopFit](LoopFit.FCStd) retains the previous air distributor for that comparison. [BreathingFit](BreathingFit.FCStd) includes the revised ports and cold-start connection.

**Image reference CAD.** Confirm the line exit stations, rail spacing, regulator bracket, clamps, socket fit, bend limits and hot clearances on a GA engine. No pressure, sealing or fuel-system safety qualification is implied. These are model checks only.

## GA exhaust joints

[Port section](https://tk0130.github.io/Open-914/#heatcut) · [Stud sleeves](https://tk0130.github.io/Open-914/#heatjoint) · [Both exchangers](https://tk0130.github.io/Open-914/#heatpair) · [Elbow sockets](https://tk0130.github.io/Open-914/#heaterduct) · [258-part fixture](https://tk0130.github.io/Open-914/#thermalfit)

[![Right port in section, both heater jackets and the two warm-air connections](thermal-review.png)](https://tk0130.github.io/Open-914/#heatcut)

**Image reference CAD. Engine integration is on hold.** The revised interfaces clear the seated assembly. Only 80–81% of each pipe's contact area on the copper ring has head material directly behind it. Both cover wires hit heater parts during the trial release. All eight trial pushrod tube removal paths still have obstructions. These results describe this fixture and the chosen paths. They cannot establish leakage or access on a real car.

### Evidence and dimensions

The [US catalogue, plate 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166) identifies 039 256 091 left and 039 256 092 right through GA 0 016 000, elbow 022 256 121, M8 nuts, 8.4 washers and M6 × 10 screws. The [seal listing](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=168) gives 039 256 251 for this application. Check the engine number before applying these references.

| Feature | Evidence | Reconstruction in mm |
| --- | --- | --- |
| Exhaust joint | [VW Classic Parts](https://www.volkswagen-classic-parts.com/catalog/de_at/part/039256251) gives 43 × 37 × 2. The [ring photograph](https://www.heritagepartscentre.com/uk/039256251-sealing-ring-heat-exchanger-to-cylinder-head.html) shows the oval outline. | Use the listed size as the outside envelope. The elliptical profile and 36 × 30 opening are estimates. The pipe end measures 41.9 × 35.9 outside and 37.3 × 31.3 inside, transitioning to a round 33.6 OD and 29.8 bore. |
| Flange and pads | A [Type 4 comparison](https://www.thesamba.com/vw/forum/viewtopic.php?p=10339194) reports about 21.5 from the pad to the installed gasket, [about 25 protrusion on the stock pipe](https://www.thesamba.com/vw/gallery/pix/2559761.jpg) and [23.5–24 on a replacement](https://www.thesamba.com/vw/gallery/pix/2559758.jpg). These are field measurements. | The pipe projects 25 above the flange. The head pads end 21.5 below the underside of the gasket, leaving 3.5 between pad and flange. Paired 17.3 OD sleeves are 19 tall with 8.7 bores. Sleeve dimensions and webs are photo estimates. The inherited 54 stud pitch needs measurement. |
| Jacket | [Installed 914 teardown](https://www.aircoolednut.com/erkson/personal/porsche914-73/914_valve_adjust.htm) and [detail](https://www.aircoolednut.com/erkson/personal/porsche914-73/914_valve_adjust%20008.jpg) show the connection near the cover. Compare the [left exchanger](https://partworks.de/Waermetauscher-fuer-PORSCHE-914-4-2-0-039256091) and [SSI replacement pair](https://www.design911.co.uk/p/exhaust-heat-exchangers--stainless-steel-porsche-914-4-72-75/). | Two crowns, a shallow valley and edge returns follow 16 cross sections between X 1454 and 2182. The waist, relief around the eyes, 1.15 nominal wall and 5 wide seam are estimates. Existing end plates and muffler stations constrain the path. |
| Warm-air connection | The [replacement elbow](https://www.heritagepartscentre.com/uk/022256121-heat-exchanger-connector-elbow.html) and [end detail](https://www.heritagepartscentre.com/media/catalog/product/0/2/022256121_1_4DEB3439-9E6A-46D1-B41D45FD4F82307F.JPG) show a reduced lip, seam and fastener hole. | A 59.6 OD spigot enters the existing 60 bore by 16. The elbow has a 56 bore, 58.2 reduced end and opposed 6.8 holes. The 36 radius bends interpolate between the current flapper and plate. The photo shows a straighter leg. Socket axes, clocking and the different left and right offsets are provisional. |

The [generator](thermal_ports.py) derives one axis for each socket, ring, pipe and saddle from the inclined tube tracks at Y ±242. The two right X stations are 1510.105 and 1643.118. The left stations are 1472.882 and 1605.895. The gasket spans Z 118 to 120. Coordinates are model datums. The sleeve relief allows about 0.09 radial clearance at the round tube. Welds, fastening hardware, gasket crush and clamp loads are outside this test.

### Interference and service results

* [Static assembly](thermal-fit.json) combines 222 retained parts from PivotFit, 16 heater and tin parts and 20 new solids. All 324 candidate pairs tested clear at a 0.001 mm³ reporting threshold. The earlier [service access study](#ga-service-access) keeps its original geometry for comparison.
* [Seal support](thermal-seats.json) intersects both bearing faces on the same plane. The pipe contacts 264.46 mm² of the 401.34 mm² ring. Only 211.88–214.30 mm² of that footprint is backed by the head. None of nine concentric test ellipses per joint has continuous support. The [25 mm section](PortSection.step) cuts through the front right joint.
* [Rocker motion](thermal-stroke.json) clears on all eight full angular sweeps. Minimum sampled separation is 0.317 mm. The conservative lower bound is 0.047 mm. This checks only the modeled motion and its obstacles.
* [Bail release](thermal-release.json) repeats 20 prescribed wire poses per bank. The [left bail](https://tk0130.github.io/Open-914/#bailleft) first hits the elbow at 26° and the jacket at 55°. The [right bail](https://tk0130.github.io/Open-914/#bailright) first hits the jacket at 60°. Excluding the detachable elbows and connecting pipes from the same pairwise results leaves the first contacts at 55° left and 60° right, both against upper jackets. Both wires reach a primary at 80°. These are sampled positions, without a spring force model.
* Each 245 mm withdrawal reuses the prior nine-stage path against 82 obstacles. Eleven solid checks per tube supplement the interval bounds. A [second pass](thermal-crossing.json) adds 17 positions per tube at 2 mm lateral increments across the copper ring. It catches both IA collisions missed by the coarse samples. The viewer marks sampled interference in red.

| Tube | Left and right trials | Observed obstruction |
| --- | --- | --- |
| IA | [L](https://tk0130.github.io/Open-914/#tubehxial) · [R](https://tk0130.github.io/Open-914/#tubehxiar) | Inner seal meets copper near 160.34 mm withdrawal, up to 2.25 mm³ in these samples. |
| IB | [L](https://tk0130.github.io/Open-914/#tubehxibl) · [R](https://tk0130.github.io/Open-914/#tubehxibr) | Head contact at 24 mm and 4.45°. |
| EA | [L](https://tk0130.github.io/Open-914/#tubehxeal) · [R](https://tk0130.github.io/Open-914/#tubehxear) | Tube and outer seal meet the head at 12 mm and 0.65°. |
| EB | [L](https://tk0130.github.io/Open-914/#tubehxebl) · [R](https://tk0130.github.io/Open-914/#tubehxebr) | Head contact at 12 mm, then inner seal against copper near 161.54 mm, up to 3.01 mm³. |

Before changing a route, measure the original head's sealing land and port opening relative to the pushrod tube bores, then record stud pitch, saddle height and the installed elbow axes. Compare the wire path with a filmed release on an original car with the heater connections removed as in the teardown.

### Files and reproduction

Download the [FreeCAD fixture](ThermalFit.FCStd), [heads and primary assemblies](PortJoints.step), [jacket halves and elbows](HeatShell.step) or [cutaway](PortSection.FCStd). Run [thermal_ports.py](thermal_ports.py), [thermal_shell.py](thermal_shell.py), [thermal_section.py](thermal_section.py) and [thermal_fit.py](thermal_fit.py) in the GA FreeCAD Python environment in that order. Run [thermal_motion.py](thermal_motion.py) with `rocker`, then `bail`, then without arguments for all tubes. Follow with [thermal_crossing.py](thermal_crossing.py) and [cooler_web.py](cooler_web.py) for the viewer. From the repository root run `python cad/fitments/exchange.py PortJoints HeatShell` with OCP for the [independent STEP comparison](thermal-exchange.json). The largest adaptive volume difference on the heads and elbows was under 0.00023 mm³. This tests the file transfer only.

## GA service access

[Flex the bail](https://tk0130.github.io/Open-914/#pivotflex) · [With heater fitted](https://tk0130.github.io/Open-914/#pivotheat) · [Both heads](https://tk0130.github.io/Open-914/#pivotfit) · [Tin and exhaust](https://tk0130.github.io/Open-914/#accessfit)

[![Seated bail, deformed wire and right inlet tube obstruction](pivot-review.png)](https://tk0130.github.io/Open-914/#pivotflex)

**Image reference CAD.** Every trial tube route has an obstruction in this assembly. The cover bail also intersects heater hardware. The installed master remains unchanged. These studies identify conflicts in the model and do not establish how the parts on a real car will move.

### Pivot and wire

The [914 valve adjustment photographs](https://www.aircoolednut.com/erkson/personal/porsche914-73/914_valve_adjust.htm) show the connection pipe and elbow removed for access. [Photo 8](https://www.aircoolednut.com/erkson/personal/porsche914-73/914_valve_adjust%20008.jpg) shows the wire passing across the pressed land and turning down beside the cover. The [replacement wire](https://www.bus-ok.de/media/image/product/14767/lg/t2-und-t3-spannbuegel-fuer-ventildeckel-typ4-motor-verglnr-021101487.jpg) shows the bent ends and two contact flats. Neither image measures the pivot depth or height. The [earlier pivot](#ga-retaining-wires) was left at the original gallery height when the cover moved. Its axis sat 46 mm above the seat line.

[PivotBox.step](PivotBox.step) and [PivotBox.FCStd](PivotBox.FCStd) include two recast heads and two wires. This alternative places the bosses on the seat line, at local Z −55 mm and absolute lateral distance 282 mm from the crank axis. It retains the estimated 5.30 mm bores and 4.90 mm wire. Both lands seat on each cover and all four pins have 0.20 mm radial clearance. [PivotFit.FCStd](PivotFit.FCStd) replaces the prior heads and bails in the 224-part fixture. The 192 comparisons with retained parts and [two internal checks](pivotbox-fit.json) show zero solid overlap. [STEP integration across spline spans](pivot-exchange.json) reduces an apparent 2.47 mm³ volume difference to less than 0.00037 mm³ per casting.

[Wire calculation](service_flex.py) · [Motion results](pivot-motion.json)

* A symmetric, planar beam approximation applies equal outward loads at the two flats. The model holds each return at the pin bend and enforces zero rotation and lateral displacement at the center. Integrating curvature along the straight construction segments gives the relative displacement at each bend. Doubling subdivisions from 64 to 128 changes the largest normalized displacement by less than 0.000007 mm per mm of imposed lift.
* Each pose rebuilds the round wire with tangent bends. Allowing up to 0.985 mm of axial pin movement preserves total centerline length. The 20 poses per bank span 0–90° downward. The largest imposed lift is 10.5 mm at 23°. This schedule was chosen to test clearance. It is not a measured force or displacement history. The linear model estimates about 0.82% peak bending strain before preload. Actual material, permanent set, local bend strain, friction and available axial float are unknown.
* Rigid rotation of the new bail by 1° still intersects the cover by 86.19 mm³. The deformed solids show no overlap with head, seal or pressing at the sampled positions. Clearance between poses remains open. The left elbow intersects the seated wire by 82.80 mm³ and also crosses the cork and cover. Both upper jackets first intersect the wire at the 55° sample. The [installed comparison](https://tk0130.github.io/Open-914/#pivotheat) retains the elbow deliberately. Red marks wire contact with heater parts.

### Eight tube trials

[TubeAccess.FCStd](TubeAccess.FCStd) contains 60 solids for inspection, including the case halves, heads, eight tubes and sixteen seals, both upper cooling tins and 30 heater and exhaust parts. The [static comparison](pivot-fit.json) against the full seated fixture reports 19 overlaps in 139 candidate pairs. The largest involve the four two-hole flanges and the revised head castings. The [earlier heat exchanger](#ga-bank-cooling-and-services) and its existing pipe ends are retained to expose this disagreement.

Each link opens an individual trial. A and B are bank-local, so their fore/aft order reverses on the left. The table gives selected [solid intersection measurements](access-witness.json) from 11 positions per tube. The first recorded contact is a sample, not the exact onset.

| Right | Left | Selected interference on both banks |
|---|---|---|
| [Front inlet](https://tk0130.github.io/Open-914/#accessiar) | [Rear inlet](https://tk0130.github.io/Open-914/#accessial) | At 24 mm pull and 4.45° tilt the tube overlaps the flange by 62.45 mm³. |
| [Front exhaust](https://tk0130.github.io/Open-914/#accessear) | [Rear exhaust](https://tk0130.github.io/Open-914/#accesseal) | At 12 mm pull and 0.65° tilt the outer ring overlaps the head by 25.46 mm³. |
| [Rear inlet](https://tk0130.github.io/Open-914/#accessibr) | [Front inlet](https://tk0130.github.io/Open-914/#accessibl) | At rest the flange intersects the tube by 0.77 mm³ and outer seal by 2.19 mm³. |
| [Rear exhaust](https://tk0130.github.io/Open-914/#accessebr) | [Front exhaust](https://tk0130.github.io/Open-914/#accessebl) | At rest the tube overlaps the flange by 3.27 mm³. The left tube also hits the heater elbow later in the trial. |

[Envelope checks](service_paths.py) apply the earlier nine-stage bench path separately to each inclined axis, mirroring tilt and sideways shift for the left bank. Each test includes 65 case, head and neighboring components plus 16 service parts. The installed tin stays in place. Pushrods, rocker assemblies, wires and covers are excluded during withdrawal. Seven cylinders enclose each tube and its two relaxed rings. A nonpositive interval bound flags a possible conflict. The [independent solid checks](service_witness.py) test the actual tube and rings against the head, two flanges and elbow. Red highlights these sampled overlaps. Alternative routes and seal deformation have not been ruled out.

**Next measurements.** On the same head, locate both hinge bores and the exhaust flange seats from the gasket plane. Record the two port centers, flange profile, stud spacing, exposed pipe length, elbow position, free bail profile and loaded wire travel. Check the underside of the gallery and exhaust bosses together before changing port alignment or cutting reliefs.

### Rebuild

Start from [ClipFit](#ga-retaining-wires) and BankService. Run [service_pivot.py](service_pivot.py), [service_fit.py](service_fit.py), [service_flex.py](service_flex.py), [service_paths.py](service_paths.py) and [service_witness.py](service_witness.py) with FreeCAD Python. The path script accepts individual tags such as `IAR` or defaults to all eight. Run `python cad/fitments/exchange.py PivotBox` with OCP. Publish `pivotbox` through [cooler_web.py](cooler_web.py) and run `python scripts/verify.py`.

## GA retaining wires

[Inspect the tube opening](https://tk0130.github.io/Open-914/#clipsection) · [Full castings](https://tk0130.github.io/Open-914/#clippull) · [Turn the valve gear](https://tk0130.github.io/Open-914/#clipwire) · [Left head](https://tk0130.github.io/Open-914/#cliphead) · [Explode the cover](https://tk0130.github.io/Open-914/#clipcover) · [Try rigid release](https://tk0130.github.io/Open-914/#clipbail) · [Both banks](https://tk0130.github.io/Open-914/#clipfit)

[![Tube opening and retaining wire studies in the browser](clip-review.png)](https://tk0130.github.io/Open-914/#clipsection)

**Image reference CAD.** The spring touches all four tube rims and all four rocker bearing slots on each bank. Both cover bails seat, but the first degree of rigid release drives the wire into the cover. The free shape, installed preload and elastic deflection need measurement. The vehicle assembly still uses the earlier engine.

[ClipFit.FCStd](ClipFit.FCStd) contains 224 parts. It replaces eight plain supports in [the previous housing study](#ga-rocker-housing) with eight slotted supports and adds four wires. [ClipSet.step](ClipSet.step) and [ClipSet.FCStd](ClipSet.FCStd) contain these twelve parts alone. [TubeSection.step](TubeSection.step) and [TubeSection.FCStd](TubeSection.FCStd) contain only the two 25 mm deep sections cut through the right forward inlet axis. The viewer adds the existing tube and its two seals.

### Part identity and reconstruction

| US catalog reference | Evidence and modeling choices |
|---|---|
| [113-05, item 5](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=92) · 021 109 339 · two springs | [Cool Air](https://www.coolairvw.co.uk/product/021109339-pushrod-tube-retaining-wire/) and the [formed wire photograph](https://www.ge-ma-classics.de/media/image/product/54001/lg/sicherungsfeder-stoesselsschutzrohr-typ4-motor-fuer-vw-bus-t2-t3-411-porsche-914.jpg) show the end hooks and offsets. The [four flats](https://www.thesamba.com/vw/gallery/pix/2614922.jpg) and [installed detail](https://www.thesamba.com/vw/gallery/pix/2614964.jpg) illustrate orientation on a [later Type 4](https://www.thesamba.com/vw/forum/viewtopic.php?t=805542). Each flat follows its own tube mouth plane. A [rough ¾ inch estimate](https://www.thesamba.com/vw/forum/viewtopic.php?p=8627729) sets 19.05 mm between theoretical bend intersections. Tangent bends shorten the straight portion. Wire diameter 1.60 mm and bend radii are estimates. |
| [113-05, item 10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=93) · 021 109 427 · eight bearings | The [914 installation discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/822939-valve-adjustment-quandry.html) places the wire in the shaft support slots. Modeled slots have 1.88 mm width and a semicircular end. The slot center is 0.14 mm inboard of the wire center to seat one side of the wire. |
| [113-00, item 18](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=90) · 021 101 487 · two bails | The [replacement pair](https://www.paruzzi.com/en/valve-cover-retaining-bails/41786) and [individual bail](https://www.bus-ok.de/media/image/product/14767/lg/t2-und-t3-spannbuegel-fuer-ventildeckel-typ4-motor-verglnr-021101487.jpg) show the inward hooks, two low lands and raised bow. The latter image spans about 1,058 pixels across the part with 16–20 pixels across the wire. Scaling to the assumed 300.9 mm span suggests 4.5–5.7 mm before perspective correction. The model uses 4.90 mm wire, 5.30 mm bores and 138 mm land spacing to fit the existing head and pressing. |

### What clears

* **Static assembly.** [202 comparisons to retained parts](clip-fit.json) and [16 within the new set](clipset-fit.json) report no solid overlap. The two lands of each bail touch the cover grooves and each pin has 0.20 mm radial clearance in the model. The [release trials](clip-bail.json) show 230.70 mm³ overlap with each cover at 1°. Every sampled nonzero rotation intersects the cover, gasket or head. Red indicates interference in the rigid trial.
* **Valve motion.** The [eight stroke checks](clip-sweep.json) include the rocker, adjuster, locknut and pushrod against each bank's stationary wire. The smallest midpoint separations are 1.544 mm for the rocker assembly and 4.873 mm for the rod. Subtracting the maximum motion over each half interval gives lower bounds of 0.0097 and 1.076 mm respectively, rounded down. The return stroke retraces the same angles. These small bounds do not establish running clearance under load.
* **Tube access.** The earlier [discrete trials](rail-service.json) hit the ledge. A [914 service account](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/298994-how-replacing-pushrod-tube-seals.html) describes partial withdrawal with tilt. The [new bench path](clip-path.json) is a CAD experiment for the right forward inlet only. Nine linked moves combine 245 mm of pull with up to 4.45° tilt and 2.55 mm of sideways offset. The openings are unchanged. The 65 fixed solids include the right case, head, cylinders, fasteners, valve components and three neighboring tubes with seals. The rocker assemblies, pushrods, retaining hardware, covers, engine tin, exhaust and vehicle are absent.
* **Path check.** Seven overlapping cylindrical envelopes enclose the complete tube and relaxed rings. Subtracting the envelopes from all three solids leaves zero residual volume. A longer cylinder covers each axial sweep. During other moves the origin and angle interpolate between endpoints. Each interval uses the midpoint distance less the maximum surface travel to either endpoint. Bounding boxes exclude distant pairs. The smallest recorded bound among the remaining pairs is 0.0264 mm. The 73 viewer positions illustrate this path. The calculation uses the full castings and continuous intervals, independent of the displayed sections. No production tolerance, seal compression or tool access is established.

**Measurements needed.** Record the bore centers relative to the machined cover rail, free and latched bail profiles, wire diameters, slot depths, mouth diameters and ledge positions on an identified GA head. A side view with a scale at each latch would help resolve how the bail clears the pressing.

### Rebuild the studies

After the [housing build](#ga-rocker-housing), run [clip_set.py](clip_set.py), [clip_fit.py](clip_fit.py), [clip_sweep.py](clip_sweep.py), [clip_bail.py](clip_bail.py), [clip_path.py](clip_path.py) and [clip_section.py](clip_section.py) in FreeCAD Python. Publish `clipset` and `tubesection` with [cooler_web.py](cooler_web.py) after generating both motion reports. Run `python scripts/verify.py` from the repository root.

## GA rocker housing

[Left bank at outer exhaust peak](https://tk0130.github.io/Open-914/#railhead) · [Explode the cover](https://tk0130.github.io/Open-914/#railbox) · [Inspect the cup](https://tk0130.github.io/Open-914/#railarm) · [Turn cylinder 1](https://tk0130.github.io/Open-914/#railcycle) · [All 220 parts](https://tk0130.github.io/Open-914/#railfit)

[![Left rocker gallery, forged exhaust arm and exploded head, cork and cover](rail-review.png)](https://tk0130.github.io/Open-914/#railhead)

**Image reference CAD.** The new cups clear the revised housing in the model. The smallest sampled gap is **0.317 mm**, less than the uncertainty in locating these parts from photographs. The [previous contact study](#ga-rocker-linkage) and the installed engine are unchanged. The 9 mm vertical offset is a fit estimate. It cannot establish production tolerances, sealing performance or running clearance.

[RailFit.FCStd](RailFit.FCStd) contains the assembled study at zero cam rise. [RailBox.step](RailBox.step) and [RailBox.FCStd](RailBox.FCStd) contain the two heads, seals and covers. [RailArms.step](RailArms.step) and [RailArms.FCStd](RailArms.FCStd) contain eight revised rockers. These 14 occurrences replace earlier studies on five existing catalog rows. [US catalog plate 113-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=90) identifies cover 021 101 471 and seal 021 101 481. This earlier assembly omits the wires. See the [retaining wire study](#ga-retaining-wires) for their trial fit.

### What the photographs establish

* **Sealing face.** The [gasket photograph](https://www.ge-ma-classics.de/media/image/product/12289/lg/ventildeckeldichtung-fuer-vw-bus-t2-t3-411-typ4-tuning.jpg) spans 1,499 by 592 pixels. Scaling the long axis to the [AJUSA 11045800 listing](https://spareto.com/products/ajusa-gasket-cylinder-head-cover/11045800) gives 110.58 mm on the short axis. The CAD uses the listed 280 × 110 × 4 mm dimensions. Across 90 band measurements, the median width is 7.85 mm and the 10th to 90th percentile range is 7.66–8.41 mm. The [outline fit](rail-trace.json) gives opposing corner pairs of 25.3–25.5 and 44.2–45.2 mm. Straightening the relaxed long edges for the clamped model gives R25.5 and R44.5 tangent bends. The rail, cork and sheet return share these centers.
* **Rocker socket.** The [NOS inlet arm](https://www.coolairvw.co.uk/product/022109443-type4-rocker-arm-inlet/) shows a short cylindrical boss with a distinct lip and rounded heel. The [front rim](https://images.ca.khaos-cdn.net/022109443.png) spans roughly 1.6 times the dark mouth along their major axes. The modeled lip and bore are 15.50 and 10.34 mm in diameter, with a 16.04 mm barrel behind the chamfer. This shape replaces the earlier taper. The exhaust profile, internal R5.13 socket, web blend and drilling remain estimates. The ball centers and valve contact law are unchanged.
* **Shaft position.** On the [AA head](https://aapistons.com/cdn/shop/products/039101351E_1.jpg?v=1756334488&width=870) and [AMC casting](https://aapistons.com/cdn/shop/products/039101351E-AMC_1.jpg?v=1756334437&width=825), fit lines to the stud roots and both outside edges, then normalize five central sections to 110 mm. The stud row appears 1.77 and 3.07 mm below center. Those points lie on different depth planes. These are replacement heads photographed obliquely. An [original 039 101 371 A pair](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/1007541-2-0-heads-complete-pair-039101371a.html) confirms orientation but cannot resolve this offset.
* **Rejected position.** Using the rounded 2.5 mm image estimate directly puts 233.53 mm³ of cork and 90.63 mm³ of pressed steel into the closed right forward intake spring. The [earlier 12 mm offset](link-sweep.json) placed the opposite wall in the path of the cups. The current trial retains the section-derived shaft at Z = −64 mm and places the entire rail at Z = −55 mm. It blends the gallery into that face over Y = 286–307 mm. The casting supports 7.60 mm of the band. The cover opening starts 7.65 mm from the outside edge.
* **Depth.** The [refinished original cover](https://www.ge-ma-classics.de/Ventildeckel-fuer-Typ4-original-pulverbeschichtet) guides the two bail lands. The 1.15 mm sheet, 46.45 mm internal depth at the flat crown and shoulder radii remain estimates. The screw and nut reach 38.31 mm from the seating plane at most across 12 poses, with at least 8.14 mm to the cover. The closest cup point instead faces the lower wall just 1.76 mm beyond the cover seating plane. See the [closest points in crank coordinates](rail-detail.json).

### Independent checks

| Check | Result |
|---|---|
| [Closed assembly](rail-fit.json) | All 442 candidate pairs against the revised parts have zero shared volume. Per bank, 5,290 of 5,458 mm² of cork bear on the casting and 5,323 mm² on the pressing. A continuous 7.25 mm test strip has full support on both faces of the right gasket. |
| [Rocker travel](rail-sweep.json) | Across all eight arms, the smallest sampled separation is 0.317 mm at EB peak on either bank. Each interval subtracts the furthest point's maximum travel from the midpoint separation. The lowest conservative bound is 0.047 mm. These cover all modeled rocker angles between base and peak in the 720° cycle. |
| [Spring and retainer](rail-limits.json) | A coaxial R17.1 envelope extending from 0.1 mm above the seat to the closed tip clears the cork by 0.244 mm and the pressing by 1.305 mm. The 0.1 mm start excludes intended seating. This check omits spring bow. |
| [Rod, valve and piston](rail-check.json) | Rechecked at the original operating phases. The 0.13 mm radial ball allowance and the earlier dished piston results are unchanged. |
| [Tube access](https://tk0130.github.io/Open-914/#railpull) | In the [nine trials](rail-service.json), 19 mm pull at 1° now clears. At 22 mm and 5° the relaxed outer ring still intersects the casting. Later clear poses do not demonstrate continuous withdrawal. |
| [STEP exchange](rail-exchange.json) | Standard integration reported a 2.47 mm³ difference per head. Independent integration across spline spans reduced this to 0.00038 mm³ or less. Sampled edge deviations are below 0.001 mm. |

**Measurements needed.** With a shaft installed on a known GA casting, record its centerline relative to the top and bottom of the machined seal land, the depth of each pedestal below that plane, and the inside cover section near the outer exhaust socket. Include the cup outside diameter, ball center to shaft distance and compressed gasket thickness. These values would directly test the two narrow margins.

### Rebuild

Run [rail_trace.py](rail_trace.py) on the linked 1600 × 1200 gasket image. The head picks use a crop origin of (115, 300) at the linked resolutions. After the [linkage build](#ga-rocker-linkage), use FreeCAD Python to run [rail_box.py](rail_box.py) once with no argument and once with `arms`, then [rail_fit.py](rail_fit.py), [rail_limits.py](rail_limits.py) and [rail_detail.py](rail_detail.py). Run [rail_motion.py](rail_motion.py) separately with no argument, `sweep` and `service`. The motion code aliases the replacement keys in memory to reuse the same checks. Run `python cad/fitments/exchange.py RailBox RailArms` with OCP, then publish both mesh sets through [cooler_web.py](cooler_web.py).

## GA rocker linkage

[Turn cylinder 1 through 720°](https://tk0130.github.io/Open-914/#linkcycle) · [Left head](https://tk0130.github.io/Open-914/#linkhead) · [Explode 220 parts](https://tk0130.github.io/Open-914/#linkfit) · [Tube trials](https://tk0130.github.io/Open-914/#linkpull)

[![Left bank with cover removed, cylinder 1 at peak inlet lift and the right inlet tube interference](link-review.png)](https://tk0130.github.io/Open-914/#linkcycle)

**Image reference CAD. The moving cups strike the cover.** The installed vehicle retains its previous engine. In the two motion views, red marks a rocker whose nearest sampled angle has a recorded interference with the cork or cover. Set Explode to zero. Compare 465° with the base circle at 0°. The cylinder 1 view adds two followers for motion and hides the casting, tubes and cover.

* [LinkFit.FCStd](LinkFit.FCStd) combines the [inclined assembly](#ga-inclined-valves) with [four rocker sets](https://tk0130.github.io/Open-914/#linkarms) at zero rise. The bails are omitted. [LinkGear.step](LinkGear.step) and [LinkGear.FCStd](LinkGear.FCStd) contain the 36 new occurrences alone. Six existing [catalog rows](../../BOM.html) cover the arms, screws, locknuts, thrust washers and spacing springs.
* The [NOS inlet](https://www.coolairvw.co.uk/product/022109443-type4-rocker-arm-inlet/) and [assembled set](https://germansupply.com/rocker-arm-set-type-4-engine-10mm-adjusters-early-style.html) inform the relieved web, pivot boss, offset cup and washer order. For the selected GA range through GA0 016 000, see [US catalog page 93](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=93). Rows P093-22 and P093-29 have no dedicated number in the register.
* Volkswagen Classic Parts lists [022 109 451](https://www.volkswagen-classic-parts.com/catalog/en_de/part/022109451) at M10 × 1 and 25 mm long and [028 109 453](https://www.volkswagen-classic-parts.com/catalog/de_de/part/028109453?c=61795&ct=2&epis=029&f=bulli&g=t2&sc=61800) at 16 × 16 × 4 mm overall. The 14 mm flats, R12 screw tip, spot face, oil passage and forging sections are estimates. Threads use plain envelopes.
* The [half-lift alignment discussion](https://shoptalkforums.com/viewtopic.php?t=3532) motivates aiming each screw parallel to its valve at half the calculated net lift. This is a modeling assumption. The 12.5° valve axes, shaft at |Y| = 318 and Z = −64 mm, cup at Z = −91 mm, 260 mm ball spacing and [common cam law](cycle.py) remain provisional. The ball and socket share centers with 0.13 mm radial allowance. The solver omits loaded offsets, oil films, spring bow and deflection.

### Contact and clearance

1. [Static fit](link-fit.json) found no shared volume in 170 additional bounding-box pairs after spot-facing the adjuster bosses. The [STEP reimport](link-exchange.json) returned 36 valid solids. The largest absolute change in calculated volume was 0.00272 mm³.
2. The [motion solver](link_motion.py) evaluates 2,881 crank positions per station at 0.25° spacing. The [events](link-events.json) use 0.15 mm inlet and 0.20 mm exhaust cold lash. Peak lifts are 10.078–10.112 mm inlet and 9.151–9.263 mm exhaust. The largest computed contact displacement on the stem is 1.73 mm. The viewer interpolates [one-degree samples](link-traces.json).
3. The [disc envelope](link-stroke.json) extends to 10.25 mm because the new inlet lift exceeds the previous 10 mm check. It clears the barrels and castings. At the refined minimum crown-plane angles, the [dished piston checks](link-check.json) give at least 2.20 mm inlet and 3.86 mm exhaust. At rest, opening, peak and closing, the smallest sampled rod-to-tube and retainer-to-guide gaps are 1.89 and 9.33 mm. These are model results without safety factors.
4. The [housing sweep](link-sweep.json) checks both banks from zero to peak rocker rotation. It subdivides intervals using the maximum point speed and stops refining an interval when contact is found. Negative bounds are inconclusive clearance bounds, not penetration depths. [Seventeen angles per right-hand arm](link-contact.json) separate gasket, cover and casting contact. The viewer uses mirrored results for the other bank. Peak cover overlaps are 1.755 mm³ (IA), 0.337 mm³ (IB), 0.00041 mm³ (EA, near numerical tolerance) and **10.066 mm³ (EB)**. The EB cup also overlaps the cork by 2.854 mm³ at 11/16 of peak rotation.
5. [Lowering the cover and cork](link-rail.json) by 1 mm gives 0.182 mm minimum clearance across 12 right-bank poses at zero, 11/16 and full rotation. Gasket support on the unchanged head falls from 100% to 90.34%. Lowering them 2 or 3 mm reduces support to 80.69% or 71.03%. These offsets are sensitivity tests only. Measure the shaft, cup, gasket opening and inside cover depth from the same casting before moving the sealing land.

### Tube access

The [208 mm tube](https://www.coolairvw.co.uk/product/021109335c-type4-pushrod-tube/) and [914 service discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/298994-how-replacing-pushrod-tube-seals.html) inform the [nine independent poses](link-service.json) of the forward right inlet tube. With the rod and rocker hardware removed, translate along the original axis, then rotate about engine X at the recorded station. The test checks the rigid tube and relaxed seals against the case, head, barrels and head fasteners, skipping disjoint boxes. At 15 mm and 0.7° they clear. The metal contacts the head at the 19 mm sample. At 30 mm and 7° the tube and outer seal overlap the casting by 16.41 and 28.28 mm³. Both 70 mm at 5° and 104 mm at 4° clear in isolation. A continuous path remains unproven. No seal deformation, surrounding vehicle or tool access is included.

### Reproduce the study

Build the [inclined assembly](#ga-inclined-valves) first. Run [link_motion.py](link_motion.py), then use the project's FreeCAD Python for [link_gear.py](link_gear.py), [link_fit.py](link_fit.py), [link_exchange.py](link_exchange.py), [link_check.py](link_check.py), [link_stroke.py](link_stroke.py), [link_sweep.py](link_sweep.py), [link_contact.py](link_contact.py), [link_rail.py](link_rail.py) and [link_service.py](link_service.py). Run [cooler_web.py](cooler_web.py) with the generated meshes available. The complete viewer and BOM checks are in [master](../master/README.md).

## GA inclined valves

[Inspect the assembly](https://tk0130.github.io/Open-914/#slopefit) · [Turn cylinder 1 through 720°](https://tk0130.github.io/Open-914/#slopecycle) · [Check the tube ledge](https://tk0130.github.io/Open-914/#slopepull) · [Download 184 parts in FreeCAD](InclinedFit.FCStd)

[![Inclined head, cylinder 1 at 465 degrees and tube lips touching the lower return](inclined-review.png)](https://tk0130.github.io/Open-914/#slopehead)

**Image reference CAD.** The lower shaft position and downward valve inclination eliminate the spring and retainer clashes found in the [earlier trial](#ga-head-stud-grid). The car and running engine retain their earlier geometry. This separate assembly has the valves closed. It omits the rocker arms, adjusting screws, shaft spacers and cover bails. The rods end at estimated cup centers. A straight pull still catches the casting.

### Evidence and assumptions

A [transverse section of a Type 4](https://www.thesamba.com/vw/gallery/pix/1308284.jpg) shows the valve lines descending from the chambers toward the rocker galleries. The crank and wrist pin centers define the horizontal reference. In this 444 × 639 scan, the [two traces](inclined-trace.json) give 12.77° and 12.70° over 40 image columns per side. The [line fit](inclined_trace.py) weights dark pixels in a three-pixel strip around each manually identified line. The traces come from one drawing. Printing, scan distortion, line choice and the unspecified engine variant limit the inference. This drawing does not identify a 1974 GA machining angle.

The model uses **12.5° downward** as a trial value. [Machinists discussing VW heads](https://www.thesamba.com/vw/forum/viewtopic.php?t=296068) also report values near 9.5–10°. The [original 039 101 371 A heads](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/1007541-2-0-heads-complete-pair-039101371a.html) establish chamber and gallery orientation. The [replacement head gallery](https://aapistons.com/cdn/shop/products/039101351E_1.jpg?v=1756334488&width=870) shows rocker studs below the lower nut row. None of these photographs resolves the shaft height directly.

* At roughly 0.52 pixels/mm the valve traces pass about two pixels below the cylinder axis near the faces. The assumed centers are at Y = ±210.5 mm, Z = −4 mm relative to the crank. Both banks retain the previous 124.5 mm pitch and 50 mm stagger.
* A [Type 4 rocker measurement](https://www.thesamba.com/vw/forum/viewtopic.php?p=10158282) suggests about 35 mm perpendicular reach on the valve side and 27 mm on the cup side. The same discussion reports different effective ratios for intake and exhaust. For the first fit, hold the shaft at |Y| = 318 mm and solve Z = −4 − (318 − 210.5) tan(12.5°) − 35 / cos(12.5°). Rounding gives **Z = −64 mm**, 25 mm below the lower head studs. The 89 mm support pitch and 305.9 mm pedestal face station remain provisional. A further 27 mm drop gives a trial cup height of −91 mm.
* The [head generator](inclined_heads.py) forms rounded bearing pads before machining the inclined seat, guide, spring and port features. A 0.15 mm radial step avoids a tangent intersection in the exhaust throat. The 280 × 110 mm [gasket outline](#ga-stamped-rocker-boxes) moves down 30 mm with the cover. The casting returns behind it. These are modeling choices pending measurements.

### Parts for inspection

| View | Exchange files | Contents |
|---|---|---|
| [Left bank](https://tk0130.github.io/Open-914/#slopehead) | [Heads STEP](InclinedHeads.step) · [FreeCAD](InclinedHeads.FCStd) | Two castings with the revised gallery, lower pedestals, register bores and sealing lands. |
| [Valve sets](https://tk0130.github.io/Open-914/#slopegear) | [Gear STEP](InclinedGear.step) · [FreeCAD](InclinedGear.FCStd) | Eight sets of valves, inserts, guides, coils, retainers and split keepers. |
| [Case](https://tk0130.github.io/Open-914/#slopecase) | [Case STEP](InclinedCase.step) · [FreeCAD](InclinedCase.FCStd) | Two halves with new sockets along the revised tube axes. |
| [Pushrod tubes](https://tk0130.github.io/Open-914/#slopepull) | [Tube STEP](InclinedTubes.step) · [FreeCAD](InclinedTubes.FCStd) | Eight hollow pushrods, eight formed tubes and sixteen relaxed seals. |

### Clearance findings

1. [Static registration](inclined-fit.json) found zero shared volume in 346 cross-group pairs selected by bounding boxes. Both cork faces contact 5,633.77 mm² of head each. Bearing blocks contact 77% of their flat footprints and stud washers 88–92%. Contact area alone cannot establish load capacity.
2. [Valve travel](inclined-cycle.json) uses the [existing lift law](cycle.py) as an input. A 17.1 mm radius envelope from each spring seat to the closed valve tip covers the nominal coil and retainer through axial travel. Its smallest modeled margins are **8.24 mm to the shaft assemblies** and **3.09 mm to the head fasteners**. The solid retainer check at closed, half and peak lift gives at least 11.36 mm to the shaft. This assumes axial motion without spring bow, lash changes or deflection. The browser compresses the active turns for illustration.
3. The [disc sweep](inclined-stroke.json) checks a full-radius valve head through 10 mm of axial travel against each casting and cylinder barrel. The actual valves also clear the inserts, guides and castings at half and peak lift. The smallest sampled retainer-to-guide gap is 9.61 mm.
4. [Piston checks](inclined-piston.json) compare the innermost point of each inclined valve with the crown plane every 0.25° through 720°. After local refinement, the smallest plane gaps are **2.13 mm inlet** and **3.65 mm exhaust**. At those angles the dished piston solids give 2.14 and 3.76 mm respectively. The sampled angles are estimates of the limiting poses. No mechanical safety factor is implied.
5. [Tube checks](inclined-service.json) show that the 31.02 mm envelope clears the fasteners by at least 27.73 mm with the rocker sets removed. A straight through-bore would cut the gasket seat. With the land preserved, all eight metal lips intersect the lower return in the sampled 28.4–31.6 mm pulls. The relaxed seals also intersect at 31.0–34.1 mm. A [914 service discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/298994-how-replacing-pushrod-tube-seals.html) describes partially withdrawing and tilting the tubes. An angled path has yet to be demonstrated in this model.

**Measurements needed next.** On one identified GA casting, record a guide mandrel relative to the cylinder register, the valve-face centers, both pedestal faces and the installed shaft centerline from the same datum. Record the tube socket and gasket edge in that section. The [rocker linkage study](#ga-rocker-linkage) tests these positions and an angled pull.

### Rebuild and check

Run [inclined_trace.py](inclined_trace.py) with a local copy of the linked scan. In the project FreeCAD environment run [inclined_axes.py](inclined_axes.py), [inclined_heads.py](inclined_heads.py), [inclined_gear.py](inclined_gear.py), [inclined_fit.py](inclined_fit.py), [inclined_cycle.py](inclined_cycle.py), [inclined_piston.py](inclined_piston.py), [inclined_stroke.py](inclined_stroke.py) and [inclined_service.py](inclined_service.py). The checks reuse BankService, PortHeads, GridBarrels, HeadFix, ShaftBench and PressedBox. The head export includes the trim curves on the underlying surfaces. Run `python cad/fitments/exchange.py InclinedCase InclinedHeads InclinedGear InclinedTubes` with OCP for the [independent STEP audit](inclined-exchange.json). [cooler_web.py](cooler_web.py) publishes the meshes and service positions.

## GA head stud grid

[Inspect 124 parts](https://tk0130.github.io/Open-914/#gridfit) · [FreeCAD assembly](GridFit.FCStd) · [Right bank](https://tk0130.github.io/Open-914/#gridmount) · [Shaft conflict](https://tk0130.github.io/Open-914/#gridlimit) · [Pull the tubes](https://tk0130.github.io/Open-914/#gridpull)

[![Assembled GA case and cylinders, trial rocker pads and a red shaft intersecting the spring retainers](grid-review.png)](https://tk0130.github.io/Open-914/#gridfit)

**Image reference CAD.** The revised grid is a static comparison. The 720° engine and vehicle retain their previous head hardware. A higher rocker shaft clears the head nuts but intersects the valve gear. No allowance for heat, running clearance, gasket compression or manufacturing tolerance has been established.

| Inspection | Geometry and source |
|---|---|
| [Crankcase](https://tk0130.github.io/Open-914/#gridcore) · [STEP](GridCase.step) · [FreeCAD](GridCase.FCStd) | The case drillings, head through holes and studs use one [shared pattern](head_grid.py) per bank. The [previous bank registration](#ga-cylinder-bank-registration) supplies the provisional 124.5 mm pitch and 50 mm stagger. |
| [Cylinder slots](https://tk0130.github.io/Open-914/#griddeck) · [STEP](GridBarrels.step) · [FreeCAD](GridBarrels.FCStd) | A [Type 4 builder's measurements](https://shoptalkforums.com/viewtopic.php?t=62791) give 96 × 78 mm spacing and one lower stud per cylinder displaced 4 mm outward. Both lower fin passages have round ends and 4 mm of additional length so each casting fits either station. The slot diameter remains an estimate. |
| [Head hardware](https://tk0130.github.io/Open-914/#gridfix) · [STEP](HeadFix.step) · [FreeCAD](HeadFix.FCStd) | [PET stud lengths](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=79) give 172.5 and 221.5 mm. The [021 101 457 replacement](https://www.paruzzi.com/en/cylinder-head-nuts-m10/1597) measures 15 mm across flats and 10.06 mm high. [PET](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=90) specifies A10.5. The [replacement washer](https://www.paruzzi.com/en/washers-m10/4599) supplies the assumed 21 mm OD and 2 mm thickness. Stud engagement, hex orientation and chamfers need measurement. Threads are nominal envelopes. |
| [Head casting](https://tk0130.github.io/Open-914/#gridmount) · [STEP](GridHeads.step) · [FreeCAD](GridHeads.FCStd) | The [gallery photograph](https://aapistons.com/cdn/shop/products/039101351E-AMC_1.jpg?v=1756334437&width=825) guides the rounded pedestal roots, machined pad faces and adjacent recesses. The model adds stepped stud passages, nut seat leads and blind pilot ends. The absolute washer planes at 241 and 290 mm from the engine centerline are estimates. |

### How the offset was chosen

The [listing for two original 039 101 371 A heads](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/1007541-2-0-heads-complete-pair-039101371a.html) shows [both decks](https://uploads.tapatalk-cdn.com/20180911/b64034d008961bd3bec768ef94139de6.jpg). In each bank's local XZ coordinates the upper holes are at X = ±14.25 and ±110.25 mm, Z = +39 mm. The lower row at Z = −39 mm keeps the inner pair and moves the outer holes to X = ±114.25 mm. Each layout was independently projected onto the eight picked centers of each deck.

The [RMS image residual](grid-photo.json) fell from 0.81 to 0.48 pixels on the first original head, 0.70 to 0.52 on the second and 0.86 to 0.56 on a [replacement deck](https://aapistons.com/cdn/shop/products/039101351E-AMC_2.jpg?v=1756334437&width=825). The [calculation](grid_photo.py) compares two patterns. Perspective, casting depth and manual picks limit the result. These small pixel differences cannot establish dimensional tolerance.

### Mounting and service checks

* [At the previous shaft height](grid-service.json), the 89 mm fixture creates 16 stud-to-nut or stud-to-washer overlaps. The original slim stud model still has four. The [trial casting](grid_heads.py) places the pad row 19 mm above the lower stud centers, combining an 11.4 mm pocket radius with a 7.6 mm block half-width. This raises the shaft 9 mm to Z = −20 mm. This height tests a constraint and has no factory dimension behind it.
* [Static checks](grid-fit.json) found zero shared volume in 152 cross-group pairs selected by bounding boxes. All 16 nut faces seat on their washers. Only 83–92% of each washer's flat face and 62–68% of each bearing block footprint have support. The raised shafts intersect all eight retainers and six springs when the [previous engine](PortFit.FCStd) is at 360°. These valve parts are excluded from GridFit. The red comparison view adds one cylinder's springs, retainers and valves.
* The [720° check](grid-cycle.json) follows one point 0.1 mm inside each retainer rim every degree using the existing lift law. The [section test](grid_cycle.py) places that point inside its shaft at 609 of 720 inlet positions and 622–624 exhaust positions per valve. These are lower bounds on overlapping samples. A point outside the shaft cannot clear the entire retainer. The 360° solid intersections above provide an independent cross-check.
* [Vertical limits](grid-limits.json) explain why a small height adjustment is inconclusive. At the right inner stud, the two radii at Y = 291 mm total 15.5 mm and their lateral offset is 3.5 mm. Clearing that washer requires Z ≥ −23.900 mm. A [vertical section](grid_limits.py) just outside the shaft oil hole at X = 66.3, Y = 317.35 mm requires Z ≤ −23.909 mm to clear the closed inlet retainer. These constraints miss by about 0.009 mm in the model, far below the uncertainty of the source dimensions. Measure the shaft axis, valve inclination, retainer profile, washer OD and pedestal height together on an assembled head before moving the timed mechanism.
* A [31.02 mm gauge](grid-gauge.json) clears each bare casting radially by 0.14 mm and the nearest stud by 0.34 mm. The installed position and 65 and 75 mm pulls clear the revised fasteners. [Intermediate positions](grid-travel.json) reveal metal contact on all four exhaust tubes. The first pair contacts at sampled pulls from 15 to 30 mm, the other from 20 to 37.01 mm. At 25 mm the relaxed outer seals also overlap. The [calculation](grid_travel.py) bounds clearance using the nearest point on each fastener to the tube axis, then tests the turned tube and toroidal seals at selected translations. The intake paths have at least 1.10 mm radial margin to the hardware. Negative bounds alone do not prove a collision. Ring elasticity and angled removal are outside this check.

### Reproduction

Run [grid_photo.py](grid_photo.py) with NumPy. Build [head_grid.py](head_grid.py), [grid_core.py](grid_core.py) and [grid_heads.py](grid_heads.py) in the project FreeCAD environment. With the earlier BankRods, ShaftBench, BankService, PortHeads and PortFit documents present, run [grid_fit.py](grid_fit.py), [grid_service.py](grid_service.py), [grid_gauge.py](grid_gauge.py), [grid_travel.py](grid_travel.py), [grid_limits.py](grid_limits.py) and [grid_cycle.py](grid_cycle.py). Run `python cad/fitments/exchange.py GridCase GridBarrels GridHeads HeadFix` with OCP for the [STEP comparison](grid-exchange.json). Publish the four mesh groups with [cooler_web.py](cooler_web.py).

## GA head passages

[Complete car with head trial](https://tk0130.github.io/Open-914/#portcar) · [Turn the engine](https://tk0130.github.io/Open-914/#portfit) · [Cylinder head](https://tk0130.github.io/Open-914/#porthead) · [Valve guides](https://tk0130.github.io/Open-914/#portguides) · [Withdraw tubes](https://tk0130.github.io/Open-914/#portpull) · [Shaft sets](https://tk0130.github.io/Open-914/#shaftbench) · [Stud conflict](https://tk0130.github.io/Open-914/#shaftclash)

[![Revised head and guide fit, partial tube withdrawal and rocker stud comparison](port-review.png)](https://tk0130.github.io/Open-914/#portpull)

**Image reference CAD.** The new bores address the close outer pushrod approach. The remaining problem is the relative position of the lower head hardware and rocker supports. On both banks, straight withdrawal of each exhaust tube intersects a head nut. The proposed rocker studs also intersect the washers and nuts. These are conflicts in the model. Do not use the current dimensions to drill a head.

[PortHeads.step](PortHeads.step) contains the two heads and eight guides. [PortFit.FCStd](PortFit.FCStd) incorporates them in the 582-part engine at cylinder 1 overlap. The browser places the same variants in the [parked car](https://tk0130.github.io/Open-914/#portcar). It retains the previous rocker mounts. The conflicting [ShaftBench.step](ShaftBench.step) and [ShaftBench.FCStd](ShaftBench.FCStd) are separate 36-piece inspection sets. The [earlier engine](https://tk0130.github.io/Open-914/#boxfit) provides a direct comparison.

### Tube passages and seal support

The [three-stud 914 replacement head photograph](https://aapistons.com/cdn/shop/products/039101351E_1.jpg?v=1756334488&width=870) shows four broad openings breaking into the lower gallery edge. The [Type 4 service discussion](https://forums.pelicanparts.com/home/forum/porsche-forums/porsche-914-914-6-technical-forum/385673-914-4-adjustable-collapsible-pushrod-tubes) describes sliding the tubes through the head. The previous 19.6 mm neck trapped even the 28.2 mm formed tube lip. [Port heads](port_heads.py) continue the existing 31.3 mm socket along each independent tube axis. This trial diameter follows the existing seal envelope. Verify the bore on an original casting.

* [Bare casting checks](port-fit.json) sweep a 31.02 mm diameter cylinder along the path of the uncompressed outer ring. Each passage clears the gauge by 0.14 mm radially. The opening takes some material from the gasket seat. Each head now backs about 5,482 mm² of cork. A 3 mm continuous band from 1 to 4 mm inside the perimeter is supported. Confirm actual contact width with a gasket impression.
* [Withdrawal checks](port-pull.json) translate the actual tubes with both seals by 0, 65 and 75 mm. At 65 mm the two exhaust tubes on each bank intersect the modeled nuts by 0.86 and 4.11 mm³. The inlets clear the tested fasteners at all three positions. The viewer uses these exact offsets and highlights the affected tubes in red. This discrete check omits seal distortion, tilting and the rest of the removal path.
* [Cycle measurements](port-motion.json) cover all eight motions under the [previous timing assumptions](#ga-valve-motion). The 264 sampled positions bound 128 intervals across the eight rocker strokes. The smallest conservative gap bound is 0.062 mm. The sampled minima are 0.550 mm to the head, 2.914 mm to the cover and 2.716 mm to the cork. [Nearest points](port-witness.json) distinguish the rocker from the rod. [Rod-only measurements](port-rods.json) put both outer exhaust rods 5.822 mm from their heads at peak lift, up from 0.065 mm. This measures the rod alone. The closest part of the whole moving group is now a rocker. [Contact checks](port-check.json) include the revised guide ends, valve lift and piston approaches.

### Guide selection

The [US catalog, plate 113-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=90) selects 021 101 403 A for inlet through GA0 016 000 and 039 101 421 for 914 2.0 exhaust. These rows describe service guides. Confirm the actual casting and previous repairs.

| Guide | OD × nominal stem × length | Source and interpretation |
|---|---|---|
| Inlet | 12.11 × 8 × 58 mm | [Cool Air VW first oversize listing](https://www.coolairvw.co.uk/product/021101403a11-exhaust-valve-guide-1st-oversize-type-4-engines-1211mm/) specifies all three dimensions. |
| Exhaust | 15.11 × 9 × 55 mm | [CSP's 914 2.0 listing](https://www.csp-shop.com/en/csp/valve-guides-exhaust-101-417-039-16213a.html) supplies the OD and stem. [FVD](https://www.fvd.net/en/shop/valve-guide-outlet-039101421eq-039101421~p270395) supplies the length. CSP labels its size STD. PET calls the service row first oversize. Verify the actual fit class. |

The new shoulders seat on the spring platforms. Chamfers, reliefs, parallel axes and 18.5 mm projection above the platforms are provisional. The CAD leaves 0.05 mm radial display clearance at the register and 0.045 mm at the stem. Neither gap is an installation tolerance.

### Shaft spacing and the lower head fasteners

The [photographic calculation](shaft_position.py) uses four collinear stud roots at (284,596), (493,533), (570,509) and (748,456) pixels in the 870-pixel reference above. For equal shaft pairs spaced one 124.5 mm cylinder pitch apart, the stud pitch is 124.5 × √(AB × CD / (AC × BD)), using image distances along the row. This cross ratio removes perspective along one line. The estimate is 88.83 mm. Moving each coordinate by ±2 pixels gives 86.64–91.05 mm across the corner cases. That sensitivity excludes lens distortion, casting differences and errors in the assumed cylinder pitch.

[Photographs of a used pair identified as 039 101 371 A](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/1007541-2-0-heads-complete-pair-039101371a.html) provide a separate check. The [rocker side](https://uploads.tapatalk-cdn.com/20180911/ffbd6ffbf220cc2e48db4358af5a4e73.jpg) shows four through openings adjacent to the lower gasket edge. On the right casting the approximate projecting stud centers (595,337), (720,338), (769,338) and (897,339) give about 90 mm with the same ratio. The view is oblique and the studs may differ in projection. On the [combustion side](https://uploads.tapatalk-cdn.com/20180911/b64034d008961bd3bec768ef94139de6.jpg), a separate row of head bolt centers on the left casting at (139,460), (269,383), (306,361) and (424,290) gives about 96 mm. Both images are 992 × 744 pixels. These observations support keeping the 96 mm head bolt pitch distinct from the trial rocker pitch. They do not locate either row vertically or establish the recess depth.

[ShaftBench](shaft_bench.py) uses 89 mm between holes, centers the pairs on the cylinder stations and keeps the 19.96 mm journals, oil cross-drillings and previous shaft height. [The NOS stud photograph](https://www.ge-ma-classics.de/Stehbolzen-Kipphebelwelle-Typ4-Motor-VW-Bus-T2-T3-411-412-NOS) shows the relieved shank and unequal ends. [Dream Machine](https://www.dream-machine.fr/en/goujon-pour-fixation-de-la-rampe-de-culbuteurs-sur-culasse-moteur-type-4-1700-1800-2000-53-mm.html) gives 53 mm overall, M10 in the head and M7 at the nut. [Folkevogn](https://www.folkevogn.no/unknowncategory/bolt-vippeverk-t4-172000-021101397) lists 54 mm. The trial uses 53 mm and smooth thread envelopes. Thread lengths, bearing width, shaft ends and the pad height need measurement.

[The shaft comparison](shaft-position.json) finds 16 overlaps in 156 candidate pairs. All eight proposed studs meet one lower washer and nut each. The comparison deliberately omits the old casting pedestals because those are drilled on the previous 78 mm pattern. Before changing the crankcase or head bolt grid, measure the two rows from a common deck and register datum on an identified original GA head. Record the nut seat depth, tube bore centers at both ends, rocker stud spacing, shaft height and guide projection.

### Reproduction

From the [stamped cover configuration](#ga-stamped-rocker-boxes), run `port_heads.py`, `shaft_bench.py`, `shaft_position.py`, `port_pull.py`, `port_fit.py`, `port_motion.py`, `port_rods.py` and `port_assembly.py` in the FreeCAD environment. Run `cad/fitments/exchange.py PortHeads` with the project OCP installation for the [independent STEP check](port-exchange.json). Publish `portheads` and `shaftbench` with [cooler_web.py](cooler_web.py).

## GA stamped rocker boxes

[Complete car with revised engine](https://tk0130.github.io/Open-914/#boxcar) · [Turn the crank through 720°](https://tk0130.github.io/Open-914/#boxfit) · [Cylinder 1](https://tk0130.github.io/Open-914/#boxstroke) · [Covers and bails](https://tk0130.github.io/Open-914/#boxpress) · [Gasket seats](https://tk0130.github.io/Open-914/#boxseat) · [Rocker cups](https://tk0130.github.io/Open-914/#boxarms)

[![Pressed covers and cork, offset rocker cups and assembled valve gear](box-review.png)](https://tk0130.github.io/Open-914/#boxstroke)

**Image reference CAD.** The revised cups clear the covers and cork through the modeled cycle. **In this earlier version, only 0.065 mm separates each outer exhaust pushrod from its head at peak lift.** See the [subsequent head trial](#ga-head-passages) for the through bores. Verify the outer exhaust pushrod passages, the shaft-to-gasket offset and the installed valve lift on a GA head before using this geometry to make parts. The clearance estimate excludes elastic deflection, heat, wear, production variation and gasket compression.

Open [BoxFit.FCStd](BoxFit.FCStd) for the 582-piece engine study at cylinder 1 overlap. [BoxDrive.FCStd](BoxDrive.FCStd) registers the engine in the 1,220-piece drivetrain and surrounding structure at cylinder 4 firing TDC. The [1,918-part car](https://tk0130.github.io/Open-914/#boxcar) adds the remaining vehicle parts in the browser. The [previous car](https://tk0130.github.io/Open-914/#service) and [earlier interference study](https://tk0130.github.io/Open-914/#covertravel) remain available for comparison. These variants share BOM rows and do not increase the number of parts required to build the car.

### Reference geometry

* [Porsche PET 113-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=90) identifies the 021 101 471 cover, 021 101 481 gasket and 021 101 487 clamp. In the [refinished original cover](https://www.ge-ma-classics.de/Ventildeckel-fuer-Typ4-original-pulverbeschichtet) the two raised lands are about 49% of the face width apart. The [photograph](https://www.ge-ma-classics.de/media/image/product/13109/lg/ventildeckel-fuer-typ4-original-pulverbeschichtet.jpg) gives about 555 pixels between centers over a 1,131-pixel flange span. [PressedBox.step](PressedBox.step) uses 138 mm spacing, hollow lands with transverse wire grooves, a rolled outer return and a formed wire bail for each bank. The 1.15 mm sheet, draw depth and bend radii are estimates. The bail is shown without spring loading.
* [AJUSA 11045800](https://spareto.com/products/ajusa-gasket-cylinder-head-cover/11045800) lists 280 × 110 × 4 mm. [Volkswagen Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_de/part/021101481?c=62063&ct=2&epis=034&f=type-4&g=vw-411-412) lists 275 × 130 × 4 mm for a CU/CV application. The AJUSA aspect ratio better matches the pictured outline. The model uses those nominal external dimensions with an estimated 8 mm continuous cork band and diagonally opposite R20 and R39 corners. Neither listing establishes a tolerance for the GA head.
* The [three-stud replacement head](https://aapistons.com/products/aa-2-0l-porsche-914-912e-aircooled-cylinder-head-3-stud) shows the spring row, shaft posts and lower pushrod entries. [RimHeads.step](RimHeads.step) blends the existing casting to the revised seal face, centered 22 mm below the crank axis in this trial. Both banks support a continuous 6 mm wide band on both faces of the uncompressed cork. Per bank, the head supports 5,634 mm² and the cover supports 5,498 mm².
* The [NOS VW inlet rocker](https://www.coolairvw.co.uk/product/022109443-type4-rocker-arm-inlet/) and [used 10 mm adjuster set](https://germansupply.com/rocker-arm-set-type-4-engine-10mm-adjusters-early-style.html) guide the offset web, short tapered cup, shoulder and projecting rim in [CupArms.step](CupArms.step). The 260 mm pushrod centers, 19.96 mm shaft and modeled 10 mm adjusters carry over. The R5.13 socket around an R5 tip leaves a deliberate 0.13 mm radial gap. The web sections, reliefs and oil drilling are estimates. The reference rocker's VW number is not assigned to the PET rows.

### Clearance checks

The [kinematics](#ga-valve-motion) retain the previous timing and lift assumptions. [Solid contact checks](box-check.json) repeat the eight closest piston approaches and the opening, peak and closing contacts. [At overlap](box-fit.json) none of the 588 candidate pairs involving a revised part exceeded 0.001 mm³ of overlap. [Additional checks](box-train.json) compare the forged arms with the valve, keepers, retainer, locknut and adjuster at rest, on the flank and at peak.

| Interface | Smallest sampled gap |
|---|---:|
| Outer exhaust rocker to cover | 2.914 mm |
| Outer exhaust rocker to cork | 2.716 mm |
| Outer exhaust pushrod to head | 0.065 mm |
| Inlet valve to piston | 6.489 mm |
| Exhaust valve to piston | 7.381 mm |

The closest head points at peak exhaust lift lie about 11.4 mm inboard of the gasket face. Relative to the crank datum, the right point is (123.0, 296.6, −67.2) mm and the left point is (−123.0, −296.6, −67.2) mm. Check the lower edge of each passage here. The 0.065 mm result is smaller than the uncertainty in the photo reconstruction.

[Box motion](box-motion.json) includes 288 positions for the eight rocker, adjuster, nut and pushrod groups. For each interval, the test subtracts the maximum estimated travel from the midpoint gap. It subdivides until the lower bound exceeds 0.001 mm. The 140 accepted intervals cover zero to full lift. The modeled closing path retraces the opening path. The smallest bound across the tested box interfaces is 0.021 mm. [Moving valves and retainers](box-valves.json) have a separate 64-interval check. [Closest points](box-witness.json) identify the moving part at each minimum and give XYZ relative to the crank datum. These checks describe rigid bodies with the stated speed bounds. They do not certify a running engine.

### Vehicle registration and reproduction

The [first installation](box-context.json) exposed five flywheel bolts out of phase with the crank and the thermostat wire crossing the forward left barrel. Parking at 180° aligns the flywheel. The [installed thermostat photograph](https://www.ratwell.com/dotmac/Pictures/AVP/82-Thermostat.jpg) and [installation notes](https://www.ratwell.com/technical/Thermostats.html) guide the [alternate pulley and cable](BoxCable.step). The trial moves the pulley from X −122 to −137.25 mm relative to the crank datum, routes the 469 mm cable tangentially to the other side of the pinch screw and leaves 1.213 mm to the barrel. Verify the pulley boss and full thermostat travel on a real engine.

The [intermediate check](box-drive-check.json) caught the pump tang crossing the cam slot. Rotating the driver with the cam and the idler in the opposite direction gives 0.130 mm at the slot and 0.141 mm between pump wheels. The [67 parked interface checks](box-installed.json) found no overlap above 0.001 mm³. This is a static installation check. The full-cycle tests apply to the valve gear.

Starting with the [bank and timing studies](#ga-valve-motion), run `pressed_box.py`, `cup_arms.py`, `rim_heads.py`, `box_fit.py`, `box_check.py`, `box_sweep.py`, `box_witness.py` and `box_valves.py` in the project FreeCAD environment. Then run `box_context.py`, `box_cable.py`, `box_interface.py`, `box_phase.py` and `box_drive.py` in order. Publish the four part groups with [cooler_web.py](cooler_web.py). The [right head STEP audit](box-exchange.json) records the adaptive volume and boundary comparison.

## GA valve motion

[720° engine cycle](https://tk0130.github.io/Open-914/#valvecycle) · [Cylinder 1](https://tk0130.github.io/Open-914/#valveone) · [Timing gears and followers](https://tk0130.github.io/Open-914/#camphase) · [Rocker and cover](https://tk0130.github.io/Open-914/#covertravel)

[![Cam lobes, piston at closest intake approach and rocker cup crossing the cover lip](cycle-review.png)](https://tk0130.github.io/Open-914/#covertravel)

**Earlier configuration.** See the [revised rocker boxes](#ga-stamped-rocker-boxes) for the new covers and clearance checks. The original test predicts clearance between the piston crowns and all eight valves. It also predicts interference between **all eight rocker cups and the lower cover lips** at peak lift. The full car and [static service assembly](#ga-bank-cooling-and-services) remain unchanged. Use this trial to plan measurements. The lobe shape, installed valve depth, spring geometry, rocker contact and piston dish need physical verification before machining or assembly.

Open [ValveCycle.FCStd](ValveCycle.FCStd) for the 200-piece mechanism at cylinder 1 overlap, [CycleCover.FCStd](CycleCover.FCStd) for the nine-piece interference check at peak inlet lift, or [CycleCam.step](CycleCam.step) for the trial cam alone. In the browser, use the crank slider or jump to an event. **Firing TDC** sets the reference for the compression stroke at 0° and **Overlap** is one crank turn later. Values always refer to the assembled positions, even when parts are exploded.

### Timing evidence and assumptions

* The [914 workshop manual, chapter 1](https://www.scribd.com/document/968307588/Porsche-914-Owners-Workshop-Manual) gives the 1–4–3–2 firing order, flat tappets, 2.0 valve head diameters of 42 and 36 mm, 0.15 and 0.20 mm cold gaps, and the timing events below. The [Porsche 912E technical data, page 9](https://www.lonestar912.org/912%20Tech%20Data/912E%20Workshop%20Manual%20Screen%20Optimized.pdf#page=9) explicitly gives the matching events at 1 mm checking clearance. Applying that checking method to this GA is an assumption. The 1 mm setting replaces the running gap for the timing check only.
* [Web Cam 00-142 replacement listing](https://germansupply.com/web-cam-stock-camshaft-for-type-4-solid-lifters.html) supplies 0.393 and 0.368 inch valve lifts. These set the estimated gross peaks. The [discussion of replacement cam differences](https://www.thesamba.com/vw/forum/viewtopic.php?postorder=desc&t=757976) is one reason to keep those figures separate from original GA data. No catalog duration or original ramp profile is assumed.
* Cylinder 1 is left aft, 4 right forward, 3 right aft and 2 left forward. The firing phases are 0°, 180°, 360° and 540°. The [crank model](#ga-cylinder-bank-registration) starts with the forward pistons at TDC, so this study adds a half-turn. The crank and cam turn in opposite directions at 2:1. Gear tooth profiles and backlash are still approximate.

### Results in the current geometry

| Quantity | Inlet | Exhaust |
|---|---:|---:|
| Target opening at checking clearance | 12° before TDC | 43° before BDC |
| Target closing at checking clearance | 42° after BDC | 4° after TDC |
| Peak after firing TDC | 465° | 250.5° |
| Follower rise | 7.83 mm | 7.19 mm |
| Maximum rocker travel | 16.27° | 15.01–15.05° |
| Peak lift with cold clearance | 9.82–9.83 mm | 9.13–9.15 mm |
| Closest piston approach across four cylinders | 6.49 mm | 7.38 mm |
| Location relative to overlap TDC | about 8° after | about 7° before |

The [timing report](cycle-events.json) separates checking events from cold operation. All checking events fall within 0.13° of the **input targets**. This measures how well the reconstruction matches its constraints. It does not establish factory accuracy.

[Cycle calculations](cycle.py) sweep 0–720° at 0.25° intervals per distinct rocker geometry and refine each minimum. The 71 mm stroke, 131 mm connecting rod, 35.2 mm pin height and 210.5 mm valve face station come from the existing model. The annular crown sits under part of each valve face. [FreeCAD checks](cycle-check.json) independently measure the saved solids at the predicted minima for all eight pairs. They also test the cam, flat follower, 260 mm ball-center rod, rocker cup and adjuster at both checking events and peak lift. The 0.13 mm radial socket gaps are intentional modeling allowances. Minimum pushrod-to-tube clearance at peak is only 0.51 mm.

The [cam generator](cycle_cam.py) builds each lobe from the envelope of flat tappet planes. The support distance above the modeled 14.65 mm base is proportional to (1 − u²)³(1 + u²) within the fitted half-width and zero outside. Both opposing followers share a lobe. The symmetric rise and return fit the mean of the two rocker layouts. Contact stays within 10.32 mm of the follower axis in the sampled profile. The [browser traces](cycle-traces.json) interpolate one-degree samples. The largest lift difference between the slider and the continuous model at half-degree positions is 0.0037 mm or less. FreeCAD rewinds each compressed spring with fixed end pitches. The browser shortens its active span visually.

### Cover interference and next measurements

[Solid checks](cycle-fit.json) found no overlap above 0.001 mm³ in 370 candidate pairs in the uncovered overlap snapshot. The separate [cover checks](cycle-cover.json) bracket first contact on the opening flank for every rocker. At maximum lift, predicted overlap with the covers ranges from 14.99 to 40.38 mm³. Four cups also touch the gasket. On cylinder 1, exhaust contact begins around 166.3° and inlet contact around 377.7° after firing TDC. The viewer marks these intervals in red using the symmetric return assumption. The warning is disabled while exploded.

Measure lower-lip depth relative to the rocker shaft, gasket cutout positions and the outside radius of each cup. Record actual lift at the retainer and lobe rise with a degree wheel and dial indicator, including both sides of overlap. Check cold deck height and installed valve depth before drawing any conclusion about running clearance. The comparison omits thermal growth, elastic deflection, valve float, wear and oil-film behavior.

To regenerate, run `cycle.py`, then use the project FreeCAD environment for `cycle_cam.py`, `cycle_check.py snapshot`, `cycle_check.py`, `cycle_fit.py` and `cycle_cover.py`. Publish `cyclecam` with [cooler_web.py](cooler_web.py) after the checks finish.

## GA bank cooling and services

[582-part FreeCAD assembly](BankService.FCStd) · [Inspect in the browser](https://tk0130.github.io/Open-914/#bankservice) · [Clearances and contact areas](bank-service-check.json) · [Pair checks](bank-service-fit.json)

[![Cooling covers, exploded exhaust pushrod, fuel and pressure lines](bank-service-review.png)](https://tk0130.github.io/Open-914/#bankservice)

**Image reference CAD.** This separate study resolves the seven static conflicts found when fitting the earlier covers and heater duct to the [revised banks](#ga-cylinder-bank-registration). The 50 mm bank stagger and 124.5 mm pitch remain estimates. The complete vehicle retains the previous engine until original parts can establish the bank locations, tin contours and hose paths.

### Cooling covers and left heater branch

[Inspect the tin](https://tk0130.github.io/Open-914/#revisedtin) · [Inspect the heater](https://tk0130.github.io/Open-914/#bankheater) · [Four STEP solids](BankCooling.step)

[PET 115-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=106) identifies right cover 039 119 299 A and left cover 039 119 300 through GA0 016 000. The [2.0 plug locations](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/873423-starter-solenoid-help.html) and [overhead photograph](https://i.servimg.com/u/f57/18/60/65/10/im000217.jpg) guide the openings. The 1 mm covers follow the three-stud intake flanges and inclined plugs. Each of the four plug seals seats on 173.79 mm² of sheet. The left cover clears the flap shaft by 1.30 mm. A curved cutout on the right clears the flywheel flange by 2.00 mm.

[PET 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166) and the [heater installation reference](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/236738-q-about-heater-system.html) distinguish left guide 022 256 501 A from pipe 022 256 331. Moving the modeled socket 33 mm toward the fan (X 1383 to 1350) leaves 6.75 mm between pipe and head and 6.76 mm between guide and carrier. The right branch stays in place. All three test gauges pass through the modeled junctions. The rear shift rod stays at least 6.19 mm from the left duct hardware in 15 sampled poses. Intermediate positions, mount deflection and thermal expansion remain unchecked.

### Pushrods and ignition

[Valve gear](https://tk0130.github.io/Open-914/#bankvalves) · [Single pushrod](https://tk0130.github.io/Open-914/#bankrod) · [40 STEP solids](BankRods.step) · [Ignition routing](https://tk0130.github.io/Open-914/#bankwires) · [Four leads](BankLeads.step)

[Hoffmann](https://en.hoffmann-speedster.com/push-rod-type-4-except-hydraulic-tappet) and [VW Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_global/part/021109301A) list 270 and 271 mm respectively. This study retains a nominal 270 mm envelope with 5 mm ball radii. The oil drilling removes the tips. All eight rods measure 260 mm between centers and meet both socket centers at the reference position. The cam followers stay fixed. Each rod gets its own tube, inner and outer seals and revised rocker cup. Verify rocker sweep and adjustment on a running-geometry fixture before using these dimensions.

The [ignition catalog](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=395) identifies the lead and cap parts. The distributor stays fixed while the plug ends follow their respective heads. The [wire paths](bank-wire-lengths.json) measure 1159.5, 664.5, 642.4 and 440.4 mm in cylinder order. These are modeled centerlines only. Actual slack, retention clips and terminal insertion require inspection.

### Fuel and manifold pressure

[Inspect the routing](https://tk0130.github.io/Open-914/#bankfuel) · [Five STEP solids](BankFuel.step) · [Developed lengths](bank-fuel-lengths.json)

The [1973–74 fuel diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_Fuel_2.0L_1973-74.jpg), [PET fuel parts](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=153) and [late 1974 vacuum diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_B.jpg) guide the connections. The crossover follows a 34 inch path and the cold-start feed follows a 17 inch path. The supply measures 210 mm. The 166.53 mm rail-to-regulator path comes from the modeled endpoints. The existing regulator and return stay fixed. The 24 inch pressure signal line clears the right rail by 4.49 mm and the supply hose by 2.49 mm. Check hose motion, clamps, bends and hot surfaces on the car before choosing replacement lengths.

### Reproducing the checks

Run [bank_cooling.py](bank_cooling.py), [bank_rods.py](bank_rods.py), [bank_leads.py](bank_leads.py) and [bank_fuel.py](bank_fuel.py) in the project FreeCAD environment. Then run [bank_service.py](bank_service.py) and [bank_service_check.py](bank_service_check.py). The assembly adds 53 new solids and 306 existing components to the 223-part bank study. Beyond the 629 original bank comparisons, 1,790 bounding-box candidate pairs produced no common volume above 0.001 mm³. The [right cover STEP comparison](bank-service-exchange.json) records the independent integration and boundary checks. These comparisons test the digital models only.

## GA cylinder bank registration

[223-part FreeCAD study](BankFit.FCStd) · [Assembled view](https://tk0130.github.io/Open-914/#bankfit) · [Overhead view](https://tk0130.github.io/Open-914/#banklayout) · [Crank rotation](https://tk0130.github.io/Open-914/#bankcrank) · [Cylinder](https://tk0130.github.io/Open-914/#bankbarrel) · [Induction](https://tk0130.github.io/Open-914/#bankinlet) · [Exhaust](https://tk0130.github.io/Open-914/#bankout)

[![Bank positions, stepped cylinder and intake assembly](bank-review.png)](https://tk0130.github.io/Open-914/#banklayout)

**Image reference CAD.** This trial puts the left (US driver’s) bank toward the fan and the right bank toward the flywheel. The earlier engine remains in the complete car. Seven overlaps with the original cooling covers and heater duct prevent direct substitution. The [cooling and services study](#ga-bank-cooling-and-services) fits replacement geometry around these banks. This assembly tests registration at one crank position. It cannot establish running clearances or machining dimensions.

### Evidence for bank order and spacing

The factory [case drawing](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=76) identifies the flywheel flange and two case halves. The [crank plate](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=82) identifies the flywheel and fan ends. Neither gives an axial center table. In the [overhead injection photo](https://i.servimg.com/u/f57/18/60/65/10/im000217.jpg) the fan is at the top and the left runner pair is closer to it. The [GB engine view](https://i.servimg.com/u/f91/18/60/65/10/914_m10.jpg) shows the same ordering after rotation. The [bare casting](https://www.kleinanzeigen.de/s-anzeige/vw-typ4-porsche-914-motorenrevision-basispaket-sportmotorupgrade/1556307859-280-5524) shows the bore pair toward the fan relative to the center through-bolt. These are orientation checks.

A [Type 4 spacing discussion](https://bugfans.de/Forum/viewtopic.php?t=13825) reports **124.5 mm** between adjacent cylinders, compared with the [earlier 124 mm estimate](https://www.thesamba.com/vw/forum/viewtopic.php?p=9081119). The study uses 124.5 mm. This is the pitch along one bank.

The **50 mm stagger between banks** is a separate estimate. The [71 mm replacement crank](https://www.ahnendorp.com/VW-Type-4---Porsche-914-engineparts-and-machining/Case--Crankshafts--Rods-58/Crankshaft-VW-Type-4-NEW-with-counterweights-71mm-stroke.html?language=en) has two pairs of journals at equal phase. If pitch is P and stagger is S, the outer journal span is P + S and the inner span is P − S. Assuming a common projected scale, S ≈ P × (outer − inner) / (outer + inner). The [pixel picks and results](bank-check.json) use image coordinates from the upper left.

| Reference width | Outer span | Inner span | Estimated stagger |
| --- | ---: | ---: | ---: |
| [View A, 860 px](https://www.ahnendorp.com/images/product_images/popup_images/img_5733.jpg) | 402.10 px | 165.10 px | 52.02 mm |
| [View B, 600 px](https://www.ahnendorp.com/images/product_images/original_images/img_5729.jpg) | 265.00 px | 114.35 px | 49.44 mm |

Both views show an aftermarket counterweighted crank. Perspective, obscured edges and journal depth can bias both results. The difference is not a tolerance interval. Verify pitch and stagger on a GA case by recording all four cylinder center distances from a common machined end face. Also record the center bearing plane. This trial holds that plane at vehicle X = 1558 mm.

### Rebuilt interfaces

| In vehicle coordinates, mm | Left forward | Left aft | Right forward | Right aft |
| --- | ---: | ---: | ---: | ---: |
| Earlier bore X | 1516 | 1640 | 1476 | 1600 |
| Trial bore and crankpin X | 1470.75 | 1595.25 | 1520.75 | 1645.25 |
| Intake runner X | 1493 | 1573 | 1543 | 1623 |
| Exhaust seat X | 1472.58 | 1605.72 | 1510.28 | 1643.42 |

* [Case halves and crank](BankCore.step) retain the fan-end oil tower, main bearings and flywheel datum. The rod journals, cheeks, stud pattern, barrel registers and pushrod passages follow the new stations. [Heads](BankHeads.step) retain the angled plug counterbores. The pushrod passages start at the original cam stations, so the exhaust exits move about 34 mm while the head centers move 45 mm.
* [Cylinders](BankCylinders.step) use 94 mm bores with nominal 100 and 105 mm registers. The [94 mm kit](https://aapistons.com/products/vw-94mm-type-4-cylinder-kit) and [replacement photo](https://www.aircooledlegend.com/cdn/shop/products/VW9400T4L.jpg?v=1631182357) inform the stepped fins, flats, stud channels and skirt scallops. The old 123.2 mm fin envelope intersected the flywheel housing by 0.85 mm axially. The trial uses 120 mm across the flats, 18 fins and a relieved underside. Those dimensions and the fin count need physical confirmation.
* [Air distributor](BankIntake.step) has new shoulders and four outlets. Both runners, 28 injector components, feed elbows and rails move with the heads. The [exhaust set](BankExhaust.step) reforms four primaries and both upper heater jackets. The rear flanges retain the existing hanger coordinates.
* [Measured checks](bank-check.json) recover the crankpin, piston, barrel, case and head centers from cylindrical faces. They agree at all four stations. The runner, boot and plenum axes also agree. Eleven intake probes pass and 14 planar seat checks show contact. The [static audit](bank-fit.json) found no intersection over 0.001 mm³ among 629 bounding-box candidates. The [STEP audit](bank-exchange.json) records independent integration for nine solids that exceeded the initial numerical comparison threshold.
* [Integration checks](bank-context.json) found seven overlaps in 94 candidates against earlier components. Six involve spark plug terminals, runners or gaskets at the old cooling tin. The left head also intersects the heater branch by 41.88 mm³. Resolve those interfaces, then refit pushrods, the interbank fuel hoses and plug leads. The animation illustrates the slider-crank geometry only.

Rebuild with [bank_core.py](bank_core.py), [bank_heads.py](bank_heads.py), [bank_cylinders.py](bank_cylinders.py), [bank_intake.py](bank_intake.py) and [bank_exhaust.py](bank_exhaust.py). Then run [bank_check.py](bank_check.py), [bank_measure.py](bank_measure.py) and [bank_context.py](bank_context.py). The assembly uses InductionDrive and BreatherFit as sources. Its [207 reused placements](bank-offsets.json) are X translations from those registered studies, including zero for stationary parts. The browser uses the same offsets.

## GA breather and intake fit

[192-part FreeCAD assembly](BreatherFit.FCStd) · [Browser assembly](https://tk0130.github.io/Open-914/#breatherfit) · [Filler and throttle](https://tk0130.github.io/Open-914/#oilpath) · [Crankcase](https://tk0130.github.io/Open-914/#towercase) · [Air distributor](https://tk0130.github.io/Open-914/#freshplenum) · [Bypass](https://tk0130.github.io/Open-914/#revisedair)

[![Crankcase with the forward tower, oil circuit and staggered plenum](breather-review.png)](https://tk0130.github.io/Open-914/#oilpath)

The first [filler trial](#ga-oil-filler-and-breather) placed the cap almost directly under the throttle. The revised layout puts it toward the cooling fan. This is a photo-based alternative for the US 2.0, separate from the complete car. Keep the revised case halves, air distributor and hose routes together.

### Locating the filler

The factory parts drawings show the [crankcase](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=76), [filler stack](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=98) and [intake](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=125). The [catalog listing](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=126) covers distributor 039 133 055 D for GA 006766 through 016000. The drawings establish part relationships. They do not dimension the tower location.

In the [uncovered injection system](https://i.servimg.com/u/f57/18/60/65/10/im000217.jpg) the cap is above and left of the throttle. In a [GB rebuild](https://i.servimg.com/u/f91/18/60/65/10/914_m10.jpg) the fan points right and the same relationship is visible. The GB engine is useful for orientation only. Compare the [fan end of a converted long block](https://forums.pelicanparts.com/uploads16/CIMG5870%2BMedium%2B1265996586.jpg) for the position of the casting.

| View | Cap center | Throttle center | Lateral offset / fore-aft separation |
| --- | --- | --- | --- |
| Injection photo, scaled to 740 px wide | 304, 194 | 343, 341 | 0.27 |
| GB photo, scaled to 500 px wide | 393, 243 | 164, 288 | 0.20 |
| Revised CAD, vehicle X and Y in mm | 1417, −32 | 1558, 0 | 0.23 |

Pixels are approximate, measured from the upper left. Camera angle, different heights and unknown lens distortion limit the comparison. The 141 mm fore-aft separation is a fit estimate. The new gasket center is (1417, −14, 356) mm, relative to a crank datum at (1558, 0, 216) mm with positive X toward the gearbox. Its long edge runs across the engine. The [105 × 62 × 3 mm gasket](https://www.volkswagen-classic-parts.com/catalog/en_global/part/021115487) and [65 × 130 × 65 mm replacement filler envelope](https://www.coolairvw.co.uk/product/021115317a-type4-upper-oil-filler-pipe-includes-cap-and-clip/) constrain the stack. Verify the casting, compressed gasket, bail bores and cap retention on a GA case.

**Runner offset in the first breather trial.** The [bank registration study](#ga-cylinder-bank-registration) reverses this ordering. With the fan at the top of the uncovered photo, the two boots at image left appear closer to the fan than the two at image right. The GB view suggests the same ordering after rotation. In the existing model, the negative-Y pair is centered at X = 1578 mm and the positive-Y pair at X = 1538 mm, which gives the opposite ordering. The new plenum retains the installed boot centers so that the runner, injector and head studies still assemble. Before moving them, measure the distance from the fan face to each runner axis and cylinder center on an identified GA engine. A clear fit in this trial does not validate the bank offset.

### Interfaces and checks

* [BreatherPad STEP](BreatherPad.step) contains 18 solids including the two recast halves, new opening, gasket and formed wire. The former opening is closed. The cooling flap shaft clears each side of the tower by 3.00 mm in this model.
* [BreatherIntake STEP](BreatherIntake.step) contains nine solids. The air distributor follows the staggered shoulders in the uncovered engine photo. It keeps the four existing runner axes and 45 mm throttle interface. The 1.35 mm wall, rolled seam, swages, port angles and [idle valve location](https://forums.pelicanparts.com/2580463-post2.html) are estimates. The mounting bracket still needs a measured attachment point.
* The late 1974 [hose diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_A.jpg) and [cut list](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_B.jpg) set [developed lengths](breather-lengths.json) for runs 7 through 10. The cleaner feed, bypass and crankcase vent use 12 mm ID and measure 254, 304.8 and 254 mm. The open advance vent uses 3.5 mm ID and measures 203.2 mm. Routes include engagement. The 0.12 mm radial allowance at the breather hose end represents assembly clearance in CAD. It does not predict a seal.
* The [fit report](breather-check.json) records separation for all 13 formerly intersecting pairs. The bail clears the plenum by 3.15 mm. Eleven cylindrical probes pass through the openings. The static checks cover the revised parts and local changes to the case against the previous plug trial and nearby installed parts. They do not revalidate the entire vehicle.
* A 65 mm diameter cylinder swept through the first 40 mm of vertical cap removal leaves 6.54 mm to the fuel return and 22.93 mm to the cleaner pan. This check excludes hand space, cap rotation, hose movement and engine motion.

Regenerate with [breather_pad.py](breather_pad.py), [breather_intake.py](breather_intake.py) and [breather_check.py](breather_check.py) in that order after the earlier induction, oil filler and plug studies. The comparison file reopens all 192 shapes and checks their validity and centers. For physical validation, record the pad center from the case split and fan face, its height over the crank axis, and the throttle and bypass port centers in the same frame.

## GA inclined spark plugs

[132-piece fit review](https://tk0130.github.io/Open-914/#plugreview) · [Cylinder 4](https://tk0130.github.io/Open-914/#plugbank) · [Plug detail](https://tk0130.github.io/Open-914/#sparkplug) · [Heads and covers](https://tk0130.github.io/Open-914/#plugtin) · [FreeCAD comparison](PlugReview.FCStd)

[![Cylinder head, spark plug and oil filler](plug-review.png)](https://tk0130.github.io/Open-914/#plugbank)

**Image reference CAD.** This second trial supersedes the vertical plug layout for fit review. The [earlier comparison](SparkFit.FCStd) remains available to reproduce its nine overlaps. The installed car retains the original engine until the head and induction datums are verified.

* [PlugSeats STEP](PlugSeats.step) and [FreeCAD](PlugSeats.FCStd) contain two alternate heads, two formed covers and a new path for the 820 mm fuel return. [PET 115-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=106) and the [description of the GA tin openings](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/873423-starter-solenoid-help.html) support putting the holes at the bend. The right-hand distributor opening passes through the formed bead. Its 32 mm diameter is a clearance trial.
* [SparkPlugs STEP](SparkPlugs.step) and [FreeCAD](SparkPlugs.FCStd) contain four six-piece plugs, revised connectors, oblique water caps and [four routed leads](spark-lengths.json). [PET 901-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=396) lists N 017 812 16. The [GA replacement specifications](https://www.auto-doc.ie/car-parts/spark-plug-10251/porsche/914/914-1969/122014-2-0) inform the M14 × 1.25 envelope, 19 mm reach and 20.8 mm hex. The thread is smooth. The electrode gap is a 0.7 mm modeling assumption. Confirm plug and terminal type before service.
* A [rebuild of a European 914 2.0 head](https://shoptalkforums.com/viewtopic.php?t=151469) reports approximate 9° and 45° readings from a threaded rod. The trial interprets those as fore/aft splay and an equal vertical/outboard inclination. Neither the angular convention nor the GA bore centers are factory measurements. The initial center is 70 mm fore or aft of the bank center, 210 mm outboard and 28 mm above the crank. Check the head stud offsets, chamber exposure, washer lands, socket clearance and plug removal path on an original head.

The [recheck](plug-check.json) found no shared volume above 0.001 mm³ in 166 comparison pairs and 157 external candidates. All four washers contact the model over 148.69 mm² each. Nominal static gaps are 2.55 mm at the distributor body, 12.66 mm at the cap clip and 47.10 mm between the cylinder 4 connector and the air guide. These are CAD results. The test checks the new plug assemblies, revised fuel return and material added at the former vertical holes against the surrounding vehicle. The head revisions only remove material. The [exchange audit](plug-exchange.json) records independent integration for the three STEP solids that exceeded the direct volume threshold.

## GA oil filler and breather

[Oil tower](https://tk0130.github.io/Open-914/#oilfiller) · [PCV valve](https://tk0130.github.io/Open-914/#pcv) · [Case and intake conflict](https://tk0130.github.io/Open-914/#fillerfit) · [OilFiller STEP](OilFiller.step) · [FreeCAD](OilFiller.FCStd) · [Fit comparison](FillerFit.FCStd)

[PET 114-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=98) separates the GA filler, lid, M6 lug hardware, breather, cork seal, bail and metering valve. [Volkswagen Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_global/part/021115487) gives 105 × 62 × 3 mm for gasket 021 115 487. The [021 115 317 A replacement photo and dimensions](https://www.coolairvw.co.uk/product/021115317a-type4-upper-oil-filler-pipe-includes-cap-and-clip/) supply the 65 × 130 × 65 mm envelope. The clip bends, inner cutout, baffle, valve internals, cap liner and lug locations are estimates. Hose 9 has a nominal 12 mm bore and 254 mm developed length. Its manifold end remains open.

**The first trial conflicts with the intake.** See the [revised fan-end installation](#ga-breather-and-intake-fit) for the second trial. The [47-pair check](filler-check.json) finds 929.51 mm² of gasket support on each case half and 13 intersections with the intake plenum, throttle housing and gasket. The tower uses the current pad center at vehicle XYZ (1586, 0, 356) mm. Confirm the pad relative to the fan face and crank axis, neck inclination and throttle position before changing either casting. The bail ends stop at the case faces pending pivot measurements.

## GA ventilation hoses

[Air and vapor lines](https://tk0130.github.io/Open-914/#vaporlines) · [Canister](https://tk0130.github.io/Open-914/#canister) · [Flashback arrestor](https://tk0130.github.io/Open-914/#flashback) · [VaporControl STEP](VaporControl.step) · [FreeCAD](VaporControl.FCStd)

[![Canister, head vent junction and PCV valve](vapor-review.png)](https://tk0130.github.io/Open-914/#flashback)

The two bench groups use independent local positions. [PET 201-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=147) shows alternatives. This study uses the [1H0 201 801 C service canister](https://www.heritagepartscentre.com/us/1h0201801c-activated-charcoal-canister.html) with a twin inlet end and transverse outlet. The [1974 changeover](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/67296-charcoal-canister-question.html) and [engine compartment installation](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/3863-charcoal-canister-correct-location.html) need vehicle-specific confirmation. The bed and pad volumes are illustrative. [PET 116-05 item 16](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=114) and a [description of the screened junction](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/526-flashback-valve.html) inform the head breather. The perforated disc represents a screen only.

The [late 1974 drawing](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_A.jpg) and [length table](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_B.jpg) control the [hose centerlines](vapor-lengths.json). Free ends and bends show stock length. Actual routing needs the canister bracket, fan takeoff, head vents and vapor tunnel line.

| Run | Service | ID × length, mm |
| --- | --- | --- |
| 1 | Fan to canister | 12 × 889 |
| 2 | Canister to cleaner | 12 × 635 |
| 3 | Fuel vapor coupling | 4 × 101.6 |
| 4 | Arrestor to cleaner | 12 × 355.6 |
| 5 | Left head vent | 12 × 457.2 |
| 6 | Right head vent | 12 × 762 |

Hose numbers identify stock sizes. The four-inch coupling does not establish the full tank-to-engine line. The chart and PET list different hose lengths. Match to the actual car before cutting. The tracker restores six ventilation rows whose printed 2.0 application was previously excluded by the adjacent W/EA 1.7 serial ranges.

### Rebuilding these trials

Start from the saved induction and ignition comparisons. Run the following with FreeCAD Python from the repository root.

```sh
python cad/ga/plug_seats.py
python cad/ga/spark_plugs.py
python cad/ga/plug_check.py
python cad/ga/oil_filler.py
python cad/ga/filler_check.py
python cad/ga/vapor_control.py
```

Use the OCP environment for `python cad/fitments/exchange.py PlugSeats`. Repack the four mesh sets with `cad/ga/cooler_web.py`, regenerate the tracker and run the verification and browser checks.

## GA ignition and vacuum

[Fit review](https://tk0130.github.io/Open-914/#sparkfit) · [Ignition](https://tk0130.github.io/Open-914/#ignition) · [Vacuum routing](https://tk0130.github.io/Open-914/#vacuum) · [108-part FreeCAD comparison](SparkFit.FCStd) · [Interference report](spark-check.json)

[![Exploded GA ignition distributor, pressure sensor and deceleration valve](ignition-review.png)](https://tk0130.github.io/Open-914/#distributor)

These **image reference CAD** studies cover the US 1974 GA 2.0 with D-Jetronic. The comparison overlays 97 new solids and 11 surrounding parts. Select a row below to inspect a smaller assembly. The complete car retains the previous induction geometry.

| Inspect | FreeCAD | STEP | Scope |
| --- | --- | --- | --- |
| [Distributor](https://tk0130.github.io/Open-914/#distributor) and [coil](https://tk0130.github.io/Open-914/#igncoil) | [Ignition](Ignition.FCStd) | [33 solids](Ignition.step) | Drive dog, clamp, sender, vacuum cell, rotor, cap, coil and terminal hardware |
| [High tension leads](https://tk0130.github.io/Open-914/#plugleads) | [PlugLeads](PlugLeads.FCStd) | [25 solids](PlugLeads.step) | Five cables, six terminal inserts and boots, four connectors and water caps |
| [Pressure sensor](https://tk0130.github.io/Open-914/#mps) and [deceleration valve](https://tk0130.github.io/Open-914/#decel) | [VacuumUnits](VacuumUnits.FCStd) | [31 solids](VacuumUnits.step) | Section studies including the sensor cells and valve diaphragm |
| [Vacuum lines](https://tk0130.github.io/Open-914/#vacuum) | [VacuumLines](VacuumLines.FCStd) | [8 solids](VacuumLines.step) | Six open-bore hoses and alternate intake castings with drilled ports |

### Identification and scale

* [PET 901-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=393) and the [D-Jet cross-reference](https://members.rennlist.com/pbanders/DJetParts.htm) identify distributor 039 905 205 A (Bosch 0 231 174 011) with dual unit 039 905 271. The [distributor description](https://members.rennlist.com/pbanders/distributor.htm) informs the separate injection sender and ignition levels. A [65 mm replacement cap](https://en.hoffmann-speedster.com/distributor-cap-standard-oe65mm) and [comparable 55 mm Bosch coil](https://www.autoelectricsupplies.co.uk/p/bosch-0221119027-12v-coil) give scale only. Check the original cap, coil 022 905 115 A, mount spacing and engine serial. The internal advance weights, points, wiring and coil windings remain incomplete.
* [PET page 397](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=397) calls out 62 mm for 113 035 255 A on cylinders 1 and 3. The 68 mm study for 2 and 4 uses the unnumbered alternate. [Cap order](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/122945-plug-wires-distributor-cap-wrong.html) and [cylinder orientation](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/822774-new-porsche-guy-need-plug-wire-help.html) inform the 1–4–3–2 routing to the tin openings. Actual plug axes, seat depths, cable stock, clips and the [five swept lengths](cable-lengths.json) need measurement.
* [PET 901-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=385) and the [Bosch sensor cutaway and photographs](https://members.rennlist.com/pbanders/manifold_pressure_sensor.htm) inform the 039 906 051 (0 280 100 043) housing, armature, paired aneroid cells, coil envelopes and diaphragm. [PET 117-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=125), the [overrun valve section](https://members.rennlist.com/pbanders/Decel%20Valve%20Diagram.jpg) and [exterior photograph](https://members.rennlist.com/pbanders/Decel.jpg) inform 039 133 551. The internal sections illustrate construction only. Neither calibration nor spring preload can be inferred from them.

### Late 1974 routing trial

The [routing drawing](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_A.jpg) and [hose table](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_B.jpg) set the [developed centerline lengths](vacuum-lengths.json) including engagement. The three valve connections follow the [D-Jet valve description](https://members.rennlist.com/pbanders/DJetParts.htm). Verify the two large ports against the fitted valve before service.

| Item | Connection | ID × length, mm |
| --- | --- | --- |
| 10 | Advance nipple to open vent under intake | 3.5 × 203.2 |
| 11 | Throttle retard port to vacuum cell | 4.5 × 609.6 |
| 12 | Manifold to pressure sensor | 7 × 609.6 |
| 13 | Above throttle plate to valve side inlet | 9 × 533.4 |
| 14 | Valve axial outlet to manifold | 9 × 431.8 |
| 15 | Manifold to valve control nipple | 4.5 × 457.2 |

Only this comparison substitutes VacPlenum and VacNeck for AuxGADistributor and TBHousing. The nipple diameters follow the hose chart. Port centers, hose wall sections, bends, insertion lengths, sensor and valve positions are provisional. Rows for hoses 11 and 13–15 identify the associated unit, so the viewer leaves the hose number blank. Items 7 and 8 are in [the auxiliary air study](AirControls.step). Items 1–6 and 9 now have [bench studies](#ga-ventilation-hoses). Their installation remains open.

### Fit and reproduction

The four studies passed 176 internal and 164 cross-study solid intersection checks at the 0.001 mm³ reporting threshold. The [registered comparison](spark-check.json) records 243 candidate pairs against the car. Repositioning the sensor 42 mm aft cleared the hose around the battery support in this trial. All six vacuum runs and five ignition cables clear the screened geometry. The long path for cylinder 1 skirts the air cleaner pending evidence for the original clips.

**The first comparison records nine overlaps** across four interfaces. The [inclined trial](#ga-inclined-spark-plugs) clears these pairs. The right cooling tin intersects the distributor housing, ring and shaft. The forward cap clip intersects the fuel return. The cylinder 4 connector intersects the flap guide. All four water caps overlap the sloping tin. Confirm the distributor bore, formed tin apertures, cap clocking, plug axes and rubber profiles on an original engine before changing these parts. No material was removed from the registered car. This is a static check with incomplete mounts and no allowance for vibration, heat or hose movement.

Start with the registered [induction assembly](InductionDrive.FCStd) and the master meshes. Run the following with FreeCAD Python from the repository root.

```sh
python cad/ga/ignition.py
python cad/ga/plug_leads.py
python cad/ga/vacuum_units.py
python cad/ga/vacuum_lines.py
python cad/ga/spark_check.py
```

Run `python cad/fitments/exchange.py VacuumLines` in the OCP environment for the [independent volume and centroid check](vacuum-exchange.json). Pack the browser studies with `cad/ga/cooler_web.py`, then regenerate the tracker and run the repository and browser checks.

## GA air cleaner and controls

[Complete intake](https://tk0130.github.io/Open-914/#breathing) · [Air cleaner](https://tk0130.github.io/Open-914/#airbox) · [Idle bypass](https://tk0130.github.io/Open-914/#idleair) · [Cold start](https://tk0130.github.io/Open-914/#coldstart) · [Linkage](https://tk0130.github.io/Open-914/#linkage) · [109-part comparison](BreathingFit.FCStd) · [Installed study](InductionDrive.FCStd)

The [air cleaner](AirBox.step) uses the [GA listing through 016000](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=115), [housing photos from three directions](https://www.ebay.com/itm/115535436529) and the [216 × 215 × 46 mm MANN C 2290 replacement](https://www.autohausaz.com/pn/039129620A). The cover has a tapered neck, open return, formed ribs and three hose nipples. The removable cartridge uses a separate frame and 44 folded pleats. The lower tray, inlet, latches, metal thickness, filter folds and clamps are provisional. The [40 mm coupling](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=116) registers the cover to the throttle.

[Rain tray comparison](induction-fit-check.json) records the initial overlap at the cover and both aft clips. Turning the cleaner −10° about the vertical throttle axis clears the closed rain tray by 10.37 mm at the cover. This is a packaging trial. Confirm the orientation and support feet on a car with its rain tray fitted.

The [control parts](AirControls.step) follow the [late 1974 vacuum diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_A.jpg) and its [hose table](https://bowlsby.net/914/Classic/zTN_FI_Hose_Vac_2.0L_Late1974_B.jpg). The early layout differs. The [auxiliary valve section](https://members.rennlist.com/pbanders/AAR.jpg) and [operation notes](https://members.rennlist.com/pbanders/DJetParts.htm) inform the rolled heater cup, elbow, side port and slotted shutter. The 12 × 3.3 mm hoses run 254 and 304.8 mm along their centrelines. The [cold-start valve](https://www.fuelinjectionproducts.com/products/porsche-vw-cold-start-valve-bosch-0280170015-914-vw-type-3) is an external study with a trial mounting pad and nozzle opening. No solenoid, calibrated heater or bimetal mechanism is represented. Remaining vent, deceleration, ignition and manifold pressure lines are open work.

The [102 mm return spring and pivot pin](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=121) use the holes on the earlier throttle lever. Wire gauge, coil count, hooks, trunnion and adjuster are estimates. The hooks are separate solids with small gaps at the winding ends. The unnumbered cable support is indexed with the partial accelerator cable for review. Confirm the cable version, actual bracket and spring attachment before establishing pedal travel or preload.

### Regeneration

Start with FlowDrive, IntakeFit, Injection, PumpHardware and the staged meshes. Use the environments in the [master guide](../master/README.md). Run these with FreeCAD Python from the repository root.

```text
python cad/ga/fuel_loop.py
python cad/ga/loop_check.py
python cad/ga/air_box.py
python cad/ga/air_controls.py
python cad/ga/induction_fit.py
python cad/ga/induction_assembly.py
```

Use the OCP environment for `python cad/fitments/exchange.py AirControls`. The [exchange audit](controls-exchange.json) retains the direct and independent mass comparisons. Repack the three browser studies with [cooler_web.py](cooler_web.py) and run the tracker, repository verifier and browser checks. The [1,084-part native assembly](InductionDrive.FCStd) replaces six earlier pipe, hose and clamp solids, reuses the two existing heads and adds 107 parts. The browser adds the body and other car references.

## Heater air path

[Connections in place](https://tk0130.github.io/Open-914/#flowfit) · [Explode the heater parts](https://tk0130.github.io/Open-914/#heaterflow) · [22-part comparison](FlowFit.FCStd) · [983-part drivetrain](FlowDrive.FCStd) · [FreeCAD parts](HeaterFlow.FCStd) · [STEP](HeaterFlow.step)

The [earlier trial](https://tk0130.github.io/Open-914/#branchfit) showed how a level duct fouled the carrier and terminated against a closed end plate. The [new sections](heater_flow.py) rise over the bar and turn inboard toward the fan. The engine, carrier, exhaust elbows and upper blower connections retain their previous positions. [PET 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166), the [1973–74 heater layout and branch photos](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/80853-heater-hoses.html) and [fan casting photos](https://www.thesamba.com/vw/classifieds/detail.php?id=2695892) inform the connection order, seams, lower ports and J-pipe arrangement. The photographed VW casting is a shape reference. The GA housing number remains unconfirmed.

| CAD check | Left | Right |
|---|---:|---:|
| Branch to carrier | 6.76 mm | 18.86 mm |
| Branch to exhaust elbow | 11.40 mm | 10.98 mm |
| J-pipe engagement / radial play | 13 / 0.25 mm | 13 / 0.25 mm |
| Fan seat contact | 2,009 mm² | 2,009 mm² |
| Exchanger rim contact | 194 mm² | 194 mm² |

The [fit audit](heater-flow-check.json) checks both ends of each duct and three local passage probes per side. The [16 solids](heaterflow-fit.json) pass the internal check, and 142 candidate pairs against the car show no solid overlap at the 0.001 mm³ threshold. The closest rod clearance to the left branch hardware was 6.19 mm across 15 sampled positions. The [registered assembly](flow_assembly.py) replaces the previous fan halves, end plates and J-pipes. The first trial remains available for comparison.

**Image reference CAD.** The port locations, 49.8 × 39.8 mm end windows, right casting relief, joint fits, duct sections and 1.1 mm wall are estimates. Check the lower port centres, clocking, engine number and tin clearances on a car. The probes do not establish flow rate, gas tightness, thermal clearance or clearance throughout continuous motion.

## GA induction

[Mounted comparison](https://tk0130.github.io/Open-914/#intakefit) · [Manifold pair](https://tk0130.github.io/Open-914/#induction) · [Injector retainers](https://tk0130.github.io/Open-914/#retainer) · [Throttle](https://tk0130.github.io/Open-914/#throttle) · [60-part FreeCAD study](IntakeFit.FCStd) · [Inlet STEP](Induction.step) · [Throttle STEP](Throttle.step)

**Separate fit study.** [PET 117-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=120) identifies the paired 039 133 201 B runners, four 039 133 241 sleeves and four injector retainers with B6 washers and M6 nuts. [PET 117-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=126) lists 039 133 055 D and 039 133 062 B together for GA 006766 through 016000. Verify the engine number before choosing a variant.

* [Intake model](Induction.FCStd) and [generator](induction.py). The three mounting holes and 80 mm port pitch follow the existing head model. The [gasket outline](https://914rubber.com/20-l-intake-manifold-gasket), [runner measurements](https://shoptalkforums.com/viewtopic.php?p=739483) and [replacement sleeve dimensions](https://www2.cip1.com/vwc-039-133-241-set/) inform the port lands, 39.7 mm outside diameter and 39.84 mm sleeve bore. Reported bores differ. The model uses 36 mm. The 61 mm bend radius, inclined injector pockets, plenum seam and retainer ear offsets need measurement.
* [Throttle model](Throttle.FCStd) and [generator](throttle.py). A [2.0 comparison](https://shoptalkforums.com/viewtopic.php?t=143072) supports a flat mount and nominal 45 mm throttle. The [rebuild photographs and measurements](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/1036101-throttle-valve-housing-rebuild-replace.html) show a different 022 133 067 A unit. They inform the bell, switch, lever and spring proportions only. The trial uses a 44.9 mm disc and a 45.1 mm throat. The spindle and blade clear the housing in ten sampled positions from 0° to 90°. The external stops, return spring ends, idle circuit, switch internals and gasket thickness remain unverified.
* [Fit results](intake-check.json). Each injector is moved as a seven-piece unit from the [fuel bench](InjectionFit.FCStd). All four inner seats bear on their pockets and all four retainers bear on their cushions. Both head gaskets clear the cylinder tins. This earlier trial showed **three overlaps** with the original 820 mm regulator hose, at the left runner, left aft sleeve and distributor. The [revised fuel loop](#ga-fuel-loop) resolves those overlaps and uses separate distributor models. The bench rail pitch is provisional.

### Rebuild these studies

Start from the existing HangerDrive, HeatGuides and Injection models and staged meshes. Use the environments from the [master guide](../master/README.md). Run the first block with FreeCAD Python and the second with the OCP and viewer dependencies.

```text
python cad/ga/heater_flow.py
python cad/ga/flow_check.py
python cad/ga/flow_assembly.py
python cad/ga/induction.py
python cad/ga/throttle.py
python cad/ga/intake_check.py
```

```text
python cad/fitments/exchange.py HeaterFlow
python cad/fitments/exchange.py Induction
python cad/fitments/exchange.py Throttle
python cad/ga/cooler_web.py
python scripts/tracker.py
python scripts/verify.py
```

The [fan](flow-exchange.json), [inlet](induction-exchange.json) and [throttle](throttle-exchange.json) audits retain the raw STEP mass differences and independent adaptive integration results. These checks establish file consistency only.

## GA injectors and regulator

[Fuel bench](https://tk0130.github.io/Open-914/#injection) · [One injector](https://tk0130.github.io/Open-914/#injector) · [Regulator](https://tk0130.github.io/Open-914/#fuelreg) · [40-piece FreeCAD comparison](InjectionFit.FCStd) · [36 new solids](Injection.FCStd) · [STEP](Injection.step)

**Image reference CAD.** The [generator](injection.py) uses the GA 2.0 D-Jet configuration. The [Porsche illustration](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=120) and [parts list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=123) distinguish the four GA 039 906 031 injectors through GA 016000 from EC and GC variants. The [Bosch 0 280 150 019 side view](https://www.injectorplanet.com/products/bosch-0280150019-porsche-039906031) informs the stepped case, nozzle, groove, green angled socket and hose nipple. The two terminals share the injector number. Internal windings, valve travel, electrical plug and retaining plate are outside this study.

| Feature | Dimensional basis | Still needed |
| --- | --- | --- |
| Inner seat 311 133 261 A | [Replacement dimensions](https://9zwo8.com/en/products/4x-valve-bearing-inner-gasket-injector-311133261a) of 8.5 mm bore, 13.6 mm OD and 5.1 mm height | Compression, material and installed section |
| Outer seat 311 133 263 | [VW Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_de/part/311133263?ct=2&epis=034&f=type-4&g=vw-411-412) lists a 32 × 32 × 8 mm envelope | The 21 mm bore and edge profiles are estimates |
| Regulator PCG 133 030 A | [D-Jet cross-reference](https://members.rennlist.com/pbanders/DJetParts.htm) identifies Bosch 0 280 160 001. Three [DS 11194 replacement views](https://www.ds.ind.br/pt/produtos/regulador-de-pressao/11194) show the pressed shells, rolled joint, radial inlet, mounting stem and socket adjuster. [PET item 7](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=121) and items 28 and 29 distinguish the unit, nut and insulator. | Original can diameters, bracket, stem thread and port projection. Internal passages stop inside the case. No pressure calibration or fuel containment is implied. |

The [bench check](injection-check.json) compares the actual STEP source solids after reopening their FreeCAD files. All four nozzle seats, housing joints, inlet lands and eight terminal roots have face contact. The 124 mm trial pitch follows the previous rails. Injector tips are aligned axially with their respective rail outlets with **24.7 mm of open space** between metal ends. This is a display spacing, unsuitable for cutting hose. The regulator is beside the bank for inspection. No hardware is located from measured engine datums. See [internal pair tests](injection-fit.json).

## Lower heater branches

[Left side](https://tk0130.github.io/Open-914/#guideleft) · [Right side](https://tk0130.github.io/Open-914/#guideright) · [Interface comparison](https://tk0130.github.io/Open-914/#branchfit) · [19-piece FreeCAD comparison](BranchFit.FCStd) · [Bench FreeCAD](HeatGuides.FCStd) · [STEP](HeatGuides.step)

**Earlier trial.** See the [revised connections](#heater-air-path) for the current car. [PET 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166) and the [heater flow illustration](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/236738-q-about-heater-system.html) show separate J-pipes and a pair of lower branches between the fan housing and heat exchangers. The [guide study](heat_guides.py) includes a flattened hollow passage, offset seams, a beaded J-pipe socket, fan aperture, service opening, formed lid, separate gasket and two AM6 × 12 oval screws per side. The 1.1 mm wall, 71 mm screw pitch, flange shape and duct stations are estimates. Each socket allows 0.25 mm radial clearance on the modeled pipe when coaxial.

The [87 × 43 × 15 mm VW listing](https://www.volkswagen-classic-parts.com/catalog/en_de/part/021256321D?ct=2&epis=034&f=type-4&g=vw-411-412), [cover photo](https://www.coolairvw.co.uk/product/021256321d-type4-heat-exchanger-air-inlet-cover-plate/) and [gasket reference](https://www.paruzzi.com/en/heat-exchanger-air-duct-inspection-cover-gasket-left/41086) constrain the pressing and two captive nuts. VW calls 021 256 321 D left. This model follows [Porsche PET page 168](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=168) for vehicle sides, using 321 D on the right and a mirrored estimate for 322 B on the left. The numbered lids apply through GA 012220. The later unnumbered alternatives remain open. The assembled cover and gasket orientation needs confirmation on a real branch. [Internal pair checks](heatguides-fit.json) report no solid overlap.

### Why the guides remain separate

The [comparison](branch-check.json) fixes each exit at the inboard land of the existing exchanger front plate, X 1452.5, Y ±245, Z 52 mm. The guide is held level for repeatability. The fan gap is the vertical distance to the first solid hit above each aperture centre. The J-pipe offset is the pipe end minus the socket mouth in vehicle XYZ. These measurements describe a failed CAD alignment trial.

| Trial | Fan gap | J-pipe offset XYZ | Carrier overlap | Heater elbow overlap |
| --- | ---: | --- | ---: | ---: |
| Left | 208.00 mm | +6, −1, +58 mm | 1,158.57 mm³ | 8.17 mm³ |
| Right | 88.23 mm | −37, +77, +108 mm | 1,032.23 mm³ | 76.12 mm³ |

A 32 × 20 mm probe at each outlet intersects all 1.5 mm of the exchanger closing plate. The modeled fan housing also lacks the required lower apertures. The [revised assembly](FlowDrive.FCStd) keeps this comparison separate and opens both plates. Survey both fan outlet footprints relative to the crank axis, the guide exit openings relative to the exhaust studs, and the two J-pipe directions to verify those castings and pressings.

### Rebuild these service studies

With the existing rail and HangerDrive models available, run these commands from the repository root. Use the master guide's Python environments and viewer dependencies.

```powershell
& $fc cad/ga/injection.py
& $fc cad/ga/heat_guides.py
& $fc cad/ga/branch_check.py
python cad/ga/cooler_web.py
python scripts/tracker.py
python scripts/verify.py
```

## D-Jet fuel distributors

[Inspect the rails](https://tk0130.github.io/Open-914/#fuelrails) · [FreeCAD](FuelRails.FCStd) · [STEP](FuelRails.step) · [Generator](fuel_rails.py) · [Solid checks](fuelrails-fit.json)

The [factory injection illustration](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=120) shows two injector drops per distributor, turned ends and one pressure tap. [Items 30–32](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=122) identify the left distributor **022 133 315 B**, **N 090 196 1** plug with sealing ring, and right distributor **022 133 321 B**. The plug is M4 × 8, represented by a smooth thread envelope. Its separate ring shares the kit row. [Item 50](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=124) lists 7 × 2.5 mm hose.

The study sweeps hollow tubes through tangent bends, opens the branch bores into the main passage and models the rolled mouths. The script tests for residual solids in the bores before export. All three candidate pairs have zero reported common volume. Run `cad/ga/fuel_rails.py` with FreeCAD Python before repacking the browser.

**Bench study only.** The 124 mm trial pitch comes from the engine model. The actual injection takeoff pitch may differ. The 8 mm OD, 6 mm bore, 19 mm bend radius, end clocking, boss and seal dimensions are estimates. The bench separation does not represent engine connections. Measure both rails, injector axes and regulator position before routing hoses. No pressure or sealing performance is inferred. See the [later installation study](#ga-fuel-loop) for revised rails.

## GA hanger and pump hardware

[Hanger and flanges](https://tk0130.github.io/Open-914/#gahanger) · [Cover studs](https://tk0130.github.io/Open-914/#coverposts) · [Revised exhaust](https://tk0130.github.io/Open-914/#newexhaust) · [Pump straps](https://tk0130.github.io/Open-914/#pumpmount) · [Hose clip](https://tk0130.github.io/Open-914/#clipdetail) · [973-part FreeCAD assembly](HangerDrive.FCStd)

**Image reference CAD.** These parts fit each other in one static model. Vehicle fit, retention, temperature limits and clearances during motion remain unverified. The assembly replaces 37 older occurrences with 64 solids covering 17 BOM rows. Six of those rows were previously unmodelled.

[![Hanger at mid-thickness, right mounting stud and pump delivery clamp](hanger.svg)](hanger.svg)

### What changed at the gearbox

The [annotated hanger comparison](https://bowlsby.net/914/Classic/zTN_Exh_MufflerHangerID.jpg) identifies bracket **B** for the 1973–74 2.0 L. Its 19¼-inch dimension runs between the **inside edges** of the muffler bolts. [PET 202-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=160) identifies bracket 039 251 067 and six M8 × 31 studs. This is the GA layout. The comparison photo shows a different hanger for the US 1.8.

| Feature | Earlier study | Revised model | Basis |
| --- | ---: | ---: | --- |
| Inside span of inner bolts | 568 mm | 488.95 mm | 19.25 × 25.4 |
| Stud centre spacing | 576 mm | 496.95 mm | Inside span plus one M8 diameter |
| Midpoint of each twin inlet, absolute Y | 334 mm | 294.475 mm | Keep the existing 46 mm inboard hole offset |
| Upper stud pitch | 148 mm | 130 mm | Photo estimate |
| Upper stud height, Z | 133 mm | 181 mm | Photo estimate with existing lower stud height |
| Front face of hanger, X | 2309 mm | 2339 mm | Trial plane 5 mm behind the existing end cover envelope |

The bracket B photo gives about 375 pixels between lower slot centres, 94 pixels between upper holes and 111 pixels of rise. Scaling the image directly gives about 125 mm upper pitch and 147 mm rise. The deck boards converge and the upper holes on the three brackets appear at different widths. The model uses 130 mm and 149 mm as estimates. No tolerance follows from the decimal places in the inch conversion. The [replacement bracket photo](https://sierramadrecollection.com/products/porsche-muffler-bracket-914-4-2-0-73-75-039-251-067) shows the return under the bridge and two pressed stiffeners. The 2 mm gauge and 6 mm bead depth need a sample.

The [side-shift housing photos](https://www.bott-parts.de/getriebe/gehaeuseteile/110/getriebedeckel-hinten-porsche-914-ab-1972-seitenschalter-wie-914.301.032.00) show the paired raised bosses and gussets. The earlier cover lacked these seats. The model keeps the fork mounting lands and uses [PET 302-05 item 11](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=183) BM 8 × 16 studs with an assumed 12 mm embedded length. Threads are represented by nominal cylinders. The transmission cover is still approximate, particularly around the speedometer drive.

The [40-solid exhaust study](HungExhaust.FCStd) ([STEP](HungExhaust.step)) moves both flange stacks aft 30 mm and inward 39.525 mm each. This is one candidate mounting plane. Each primary retains the cylinder head and jacket exit locations. Four curved inlet tubes preserve the existing muffler penetrations and tailpipe location. The original [cover conflict](https://tk0130.github.io/Open-914/#hangerfit) remains available for comparison.

**Measure before accepting this registration.** On a GA car, record the plane of both upper seats relative to the gearbox cover joint, their centre spacing and vertical drop to the two lower bolts. Photograph the inside span with a scale. The closest [model gaps](hanger-check.json) are 1.01 mm from either hook to its inner primary and 2.20 mm between inlet tubes. Neither establishes a safe hot clearance.

### Rear pump hardware

[24 solids in FreeCAD](PumpHardware.FCStd) · [STEP](PumpHardware.step) · [Pump connections](https://tk0130.github.io/Open-914/#pumpclips) · [Rear fuel circuit](https://tk0130.github.io/Open-914/#rearplumbing)

[PET 201-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=151) lists four S12/9 clips. The [999 512 055 02 photo](https://sierramadrecollection.com/products/porsche-hose-clamp-9-5mm-12mm-999-512-055-02) shows the narrow band, folded ends and slotted fastener. Each modeled clip has a 9 mm band, screw and retaining plate on a 12 mm hose. All three shapes share the clamp number. The two pump and two engine hose positions, screw dimensions and clocking are estimates. Other line supports and connections remain incomplete.

The [hardware list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=154) calls for two 2.0 L straps but lists one M5 × 35 screw and one M5 square nut. The trial uses a pair of fasteners on each strap. The BOM keeps the printed quantities. Adding a 6.4 mm washer and B6 ring moves each lower M6 nut down 3.1 mm. A 2.5 mm extension of the lower rubber-mount stud leaves 0.8 mm below the modeled nut. Verify actual thread projection and the hardware count.

### Shift travel and remaining heater connections

The [clearance report](hanger-clearance.json) replays all 15 trial positions against both revised left primary pipes. The minimum of the 60 rod and head measurements is **27.27 mm**, from the rod to the inner primary at X travel −10 mm and axial offset −4 mm. The earlier 11.40 mm rod-to-jacket check concerns a different surface. Neither includes heat growth, movement on the isolators or a calibrated shift pattern.

[PET 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166) identifies separate left and right guides 022 256 501 A and 022 256 502 A (items 24 and 25). See the [bench models](#lower-heater-branches) and [revised connections](#heater-air-path). The following are earlier minimum straight-line distances from each open J-pipe end face to nearby surfaces. They are unsuitable as hose lengths.

| Side | Open end in vehicle XYZ, mm | Fan outlet casting, mm | Heater elbow, mm |
| --- | --- | ---: | ---: |
| Left | 1397, −253, 150 | 88.06 | 39.72 |
| Right | 1354, 329, 200 | 9.49 | 14.20 |

Locate the two fan housing openings and measure the pressed guide flanges and J-pipe socket axes before closing these routes. Check the GA engine number against the lid variants listed on [PET page 168](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=168).

### Reproduce the fit checks

Start with the registered cabin, master meshes and [ConnectedDrive](ConnectedDrive.FCStd) from the previous study. Run `hung_exhaust.py` and `pump_hardware.py` with FreeCAD Python. Use the independent OCP installation for `python cad/fitments/exchange.py HungExhaust`. Run `hanger_check.py`, `pump_fitting_check.py`, `hanger_assembly.py`, `hanger_clearance.py` and `hanger_plate.py` with FreeCAD Python, then publish `hungexhaust` and `pumphardware` using `cooler_web.py`.

* The [exhaust](hungexhaust-fit.json) and [pump](pumphardware-fit.json) studies check 121 and 24 internal candidate pairs. The [housing STEP audit](hanger-exchange.json) compares trimmed boundaries and independently integrates both shapes. Adaptive volume difference is under 0.001 mm³.
* Mesh bounds shortlist nearby parts for native solid comparison. The [exhaust audit](hanger-check.json) checks 83 surrounding pairs and 27 contacts. The [pump audit](pump-fitting-check.json) checks 38 surrounding pairs and 26 contacts. No overlap above 0.001 mm³ was found in the tested pairs. This screen excludes retired alternatives and does not check every pair in the full car.
* The saved assembly is reopened to verify solid counts, volumes and centroids. The [section sheet](hanger.svg) is cut directly from the two saved studies.

## Rear connections and shift travel

[Blower](https://tk0130.github.io/Open-914/#blower) · [Fuel circuit](https://tk0130.github.io/Open-914/#fuelplumbing) · [Hanger conflict](https://tk0130.github.io/Open-914/#hangerfit) · [Shift travel](https://tk0130.github.io/Open-914/#shifttravel) · [Original socket](https://tk0130.github.io/Open-914/#shiftoriginal)

**Image reference CAD.** The [27-part study](RearConnections.FCStd) and [STEP](RearConnections.step) cover 20 catalog rows, including five previously tracked rows. The [946-part cabin and drivetrain](ConnectedDrive.FCStd) replaces the earlier tunnel return, engine shelf and socket and adds the blower and fuel connections. It omits the hanger and its four relocated fasteners. The [927-part version](ExhaustDrive.FCStd) preserves all three earlier shapes.

### Hanger registration

The [039 251 067 photograph](https://sierramadrecollection.com/products/porsche-muffler-bracket-914-4-2-0-73-75-039-251-067) and [PET 202-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=160) inform the curved stamped arms, paired ribs and slotted ends. The trial locates each hook on the current inner flange stud at Y ±288 and Z 32 mm. A 2 mm sheet moves the model washers and nuts forward by 2 mm. The two upper holes at Y ±74 and Z 133 mm are estimates.

Both arms contact the flanges, but the central pressing overlaps the gearbox cover by **5,798.52 mm³**. Measure the mounting studs, cover projection, rib section and flange offset together before resolving this conflict. The [107 static pair checks](connections-check.json) include the comparison stack in place of the original two washer and nut pairs. The five contact areas include the blower pad. The check uses candidate bounding boxes and omits the cut-only shelf from comparison with the older car. These checks cannot establish overall fit.

### Heater air and rear fuel lines

* [PET 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166), the [blower listing](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=169), a [single-outlet motor photo](https://www.ebay.com/p/1823307590) and [1973–74 routing discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/80853-heater-hoses.html) inform the left blower, left hose and capped passenger inlet. The scroll, outlet, 30-vane wheel, motor, saddle and clip are estimates. A radiused centreline fits the 55 × 460 mm hose. Both J pipes end above the trial lower ducts. The cap shares the pipe's tracker row pending identification.
* [PET 201-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=151), the [GA engine connections](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=153), the [three-port pump diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_FuelPump_1970-74.jpg) and [fuel line photos and routing notes](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/226015-fuel-line-routing.html) inform the return tee, pump branch and two sleeved shelf passages. Hose centrelines include engagement. The model uses 65 and 150 mm at the return junction and 210 and 820 mm at the engine. The holes at X 1391, Y 456 and 478 mm and the hose endpoints are trial coordinates. Rails, regulator, injectors, remaining clamps, bend limits and hot clearances need verification. Do not use this layout to route fuel on a vehicle.

### Side-shift clearance

The [ball cup photo](https://www.ebay.com/itm/151061718060) informs the relieved mouth. [JWest's adjustment instructions](https://www.jwesteng.com/shop/instructions/RennShift_web_instructions.pdf) provide context for linkage adjustment. Neither gives factory travel stops. The simulation holds the cross pin on its sliding axis, maintains pin-to-ball length and solves rear rod pitch and front tube roll for each ball centre. The selector swings about the model Y axis with a 36 mm arm.

The [15 samples](shift-motion.json) use X offsets of −10, −5, 0, 5 and 10 mm at each of three axial offsets (−4, 0 and 4 mm). The original CAD cup intersects the stem in 14 poses. The flared trial retains the 9.12 mm spherical seat radius and leaves a minimum 0.12 mm gap to the model ball and stem. Minimum sampled rod clearances are 13.70 mm at the bar and 11.40 mm at the left upper jacket. These are discrete checks of rigid parts. They do not establish cup retention, gear engagement, motion between samples or clearance under engine movement.

To reproduce, start with the preceding GA exhaust build. Run `rear_connections.py`, `connections_check.py`, `shift_motion.py` and `connections_assembly.py` with FreeCAD Python. Publish `rearconnections` with `cooler_web.py` after generating the motion data. The assembly script reopens the saved document and compares solid counts, volumes and centres of mass.

## GA exhaust and fuel filter

[Explode the exhaust](https://tk0130.github.io/Open-914/#gaexhaust) · [See it under the car](https://tk0130.github.io/Open-914/#exhaustfit) · [Inspect the filter and pump](https://tk0130.github.io/Open-914/#fuelrear) · [FreeCAD](GAExhaust.FCStd) · [STEP](GAExhaust.step) · [Installed drivetrain and cabin](ExhaustDrive.FCStd)

**Image reference CAD.** The 62 new solids cover 16 catalog rows. The [927-part installation](https://tk0130.github.io/Open-914/#exhaustdrive) adds those solids and the two existing tunnel fuel lines and their sleeves to the 861-part rear service study. The current car extends this layout with the rear connections above. Check dimensions on an identified 1974 GA car before using this study for fabrication or service.

### Exhaust layout

[PET 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166) identifies the GA exchangers as **039 256 091** and **039 256 092** through GA0 016 000. The A-suffix units belong to the later arrangement. [PET 202-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=160) identifies the GA silencer, two 039 251 261 gaskets and six M8 × 31 studs.

* [Left](https://tk0130.github.io/Open-914/#leftheat) and [right](https://tk0130.github.io/Open-914/#rightheat) jackets follow the curved twin-pipe layout in the [Partworks view](https://partworks.de/Waermetauscher-fuer-PORSCHE-914-4-2-0-039256091) and [SSI replacement photographs](https://www.design911.co.uk/p/exhaust-heat-exchangers--stainless-steel-porsche-914-4-72-75/). The two stampings separate at the seam. End plates close the jackets around the primaries. The outlet elbows meet the existing flapper housings. The blower inlets, original surface beads and attachment tabs still need documentation.
* [Four primary pipes](https://tk0130.github.io/Open-914/#primaries) use the same bank stagger and exhaust port calculation as [the cylinder heads](castings.py). Each pipe has a flange and sealing ring. The assumed 33.6 mm OD and 29.8 mm bore suit the modeled head recesses. The bends, shroud profiles, inlet axes at Y ±334 and three-hole pattern are reconstructed. Check especially the two port centres and the end-flange spacing with both exchangers mounted.
* The [silencer](https://tk0130.github.io/Open-914/#muffler) has a transverse hollow casing, folded lip, four inlet necks, two flanges and a left outlet. See the [front view of the Dansk replacement](https://patrickmotorsports.com/products/exhpcg251051d) and [Dansk 91.406 catalog](https://www.rsworkshop.ch/downloaded/pet-porsche/Porsche_Dansk_catalogue_uk.pdf#page=25). The 48 mm outlet is a replacement specification. Accessory tip length and interchangeability remain unverified. The 940 × 180 mm can envelope is estimated. The outlet follows the existing apron opening at Y −585, Z 99. Internal baffles, the gearbox hanger 039 251 067, head studs and some small hardware remain outstanding.

### Rear fuel connections

[PET 201-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=151) and the [1970–74 hose sketch](https://bowlsby.net/914/Classic/zTN_FI_Hose_FuelPump_1970-74.jpg) give the layout. The modeled inlet runs from the 10 mm tunnel pipe to the filter. The filter connects to the pump suction port with a 300 mm hose. The short return branch is 35 mm and the delivery stub is 80 mm. The [tee photo](https://outlawparts.eu/pt/conector-em-t-do-tubo-de-combustivel-plastico) informs the three ridged ends. The remaining return and pressure lines, clamps and filter restraint are absent. Port locations and hose expansion at barbs are trial geometry. Check stamped pump markings on the car.

The factory drawing shows a box-shaped filter. The [KL 11](https://tk0130.github.io/Open-914/#filteronly) is the cylindrical replacement pictured for [311 133 511 D](https://914rubber.com/fuel-filter/). Its bowl, cap and crimp share that assembly reference. The [MAHLE table](https://shrpishro.com/wp-content/uploads/2021/11/MAHLE-FILTER.pdf#page=394) and [KL 11 dimensions](https://plenty.parts/parts/mahle-original/filters/mahle-original-kl11-fuel-filter-p2070818) give 100 mm overall, 45 × 64 mm body, 51.5 mm maximum diameter and two 8 mm connections. The crimp section and nipple beads are estimated. Filter media are omitted.

### Static checks

The [internal solid check](gaexhaust-fit.json) and [registered comparison](exhaust-check.json) found no common volume above 0.001 mm³ in tested pairs. The comparison covers 121 candidate pairs and confirms 20 mating faces including all four port seals and both sides of both silencer gaskets. Selected minimum distances in the model are as follows.

| Pair | Gap in mm |
|---|---:|
| Right heater elbow to valve cover | 4.11 |
| Left / right elbow to engine bar | 11.27 / 13.50 |
| Left jacket to shift rod | 12.00 |
| Filter rim to cooling air inlet | 16.84 |
| Outlet sleeve to rear apron | 33.00 |

These results exclude thermal expansion, engine roll, shifting and suspension motion. They do not establish safe heat clearances or resolve the earlier rear wheel conflicts.

### Rebuild

With the preceding rear service study and master meshes available, run [ga_exhaust.py](ga_exhaust.py) in FreeCAD Python. Run `python cad/fitments/exchange.py GAExhaust` using the OCP environment to check the [silencer STEP boundaries and adaptive integrals](exhaust-exchange.json). Then run [exhaust_check.py](exhaust_check.py) and [exhaust_assembly.py](exhaust_assembly.py) in FreeCAD Python. Publish `gaexhaust` through [cooler_web.py](cooler_web.py).

## Rear services

[Inspect all 47 solids](https://tk0130.github.io/Open-914/#servicelayout) · [Installed drivetrain and cabin](https://tk0130.github.io/Open-914/#servicedrive) · [FreeCAD](EngineServices.FCStd) · [STEP](EngineServices.step) · [861-part installation](ServiceDrive.FCStd)

**Image reference CAD.** This is one static layout of the 1974 US GA car. The new front shift rod, slotted tunnel, pierced lower firewall and right engine shelf replace the previous solids in the browser car. The earlier [mount study](https://tk0130.github.io/Open-914/#supportdrive) and [original master](https://tk0130.github.io/Open-914/#baseline) remain available. The parts in the exchange file include three trial panels. Do not transfer these holes to a shell.

### Side shift linkage

[View from below](https://tk0130.github.io/Open-914/#shiftrod). [PET 701-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=273) separates the forward rod, joint, bushes, 12 × 45 mm dowel, rear rod, clamp head, cone screws and socket. The [loose assembly beside the carrier](https://forums.pelicanparts.com/uploads7/914%2BShift%2BLinkage1140904600.jpg) shows the fork and offset. The [2.0 bearing listing](https://www.thoro-tec.de/en/p/shift-rod-bearing-for-porsche-914) supports a 20 mm rod. The [friction ring](https://914rubber.com/transmission-friction-ring) sits in the firewall.

In vehicle coordinates the new forward tube ends at X 1119 mm, ahead of the joint pin at X 1152. The rear tube runs through Y −142, Z 35 at the bar and the nylon cup surrounds the existing selector ball at (2107, −131, 141). The assumed bend radii, joint clocking, stepped guide length and socket wall need measurement. Check the boot seats, console guide, gear positions and swept clearance before using this route for exhaust design. The boots and cover remain outstanding.

### Fuel pump

[Inspect the pump](https://tk0130.github.io/Open-914/#rearflow) or [look under the shelf](https://tk0130.github.io/Open-914/#pumpfit). [PET 201-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=151) lists 311 906 091 D, two GA clamps and two rubber hangers. The clamps have no separate number in this entry. Compare the [three-port pump photo](https://www.fuelinjectionproducts.com/products/porsche-914-reman-fuel-pump-bosch-0580463009), [1970–74 hose diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_FuelPump_1970-74.jpg) and [1974 location discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/626006-missing-fuel-filter-1974-2-0-a.html).

The 55 mm motor diameter is a trial scale from the [listed width](https://www.fvd.net/en/shop/fuel-pump-914-1970-74-311906091d~p239313). The advertised 190 mm product length is inconsistent with the photo proportions and was not imposed on the housing. The two shelf stud centres (X 1478 and 1520, Y 470), port order, strap pattern and connector clocking are estimates. The motor, head, electrical socket and three nipples share the pump assembly number. Check the stamped S/D/R marks on the pump before routing anything. The clamp screws, pressure plumbing, filter and return tee are outstanding.

### Heating

[Inspect both boxes](https://tk0130.github.io/Open-914/#flappers) and [follow the cable](https://tk0130.github.io/Open-914/#heating). The hose centre lines use the 260 mm left and 290 mm right lengths in [PET 202-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=166). The [body connection](https://914rubber.com/high-temp-connecting-hose/) and [left](https://pmbperformance.com/products/left-heater-control-box-for-porsche-914-1970-76) and [right](https://pmbperformance.com/products/right-heater-control-box-for-porsche-914-1970-76) valve photographs informed the discharge collars, vent hats and external levers. Both 60 mm bore hoses have smooth walls and an assumed 56 mm bend radius. Their body ends are open. The valve inlets still need heat exchangers.

[PET 701-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=276), the [lever photo](https://www.ebay.com/itm/183635474936) and [control cable](https://914rubber.com/1970-74-heater-lever-control-cable) inform the saddle, bent arm, red grip, twin wire runs and grommets. Both legs represent one wire pull. The attachment at the control pin is simplified. Measure lever pivot, sleeve exits, sheath stops and flap stroke before setting cable length.

### Checks and reproduction

The [internal checks](engineservices-fit.json) and [108 external comparisons](services-check.json) found no shared material above 0.001 mm³ among tested pairs. The latter screen compares new components with candidate neighbours from the registered car, late mounts and tunnel fuel lines. The three cut-only panel variants are checked internally and excluded from the external screen. Existing panel and whole-car conflicts remain separate. Model gaps are 18 mm at the carrier throat, 3.28 mm from the head to the console and 16.5 mm from the pump can to the longitudinal. The 0.12 mm running gaps at the guide and ball are design assumptions. None of these values establishes factory tolerances or clearance in motion.

With the previous support and front-circuit studies and master meshes built, run [engine_services.py](engine_services.py) with FreeCAD Python. Run `python cad/fitments/exchange.py EngineServices` with OCP to reproduce the [adaptive STEP audit](services-exchange.json) on both valve shells and the tunnel. Run [services_check.py](services_check.py) then [services_assembly.py](services_assembly.py) with FreeCAD Python and publish `engineservices` with [cooler_web.py](cooler_web.py).

## Installed engine and gearbox supports

[Complete car](https://tk0130.github.io/Open-914/#service) · [Both support stations](https://tk0130.github.io/Open-914/#powerfix) · [Engine bar and isolators](https://tk0130.github.io/Open-914/#enginebar) · [Bare bar](https://tk0130.github.io/Open-914/#barsolo) · [Transmission hangers](https://tk0130.github.io/Open-914/#gearfix) · [Right insert](https://tk0130.github.io/Open-914/#gearinsert) · [Drivetrain underside](https://tk0130.github.io/Open-914/#supportdrive)

**Image reference CAD.** The default browser car uses the [registered cabin](#cabin-registration) and late mounts. The [817-part native assembly](SupportDrive.FCStd) includes the cabin and drivetrain portion. For the 73-part support set alone use [PowerSupports.FCStd](PowerSupports.FCStd) or [PowerSupports.step](PowerSupports.step). The [earlier master](https://tk0130.github.io/Open-914/#baseline) and its exchange files retain their original placement.

| Component | Basis and modeling decisions |
|---|---|
| 914 375 161 05, side-shift carrier | [US PET 119-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=131), [whole linkage](https://forums.pelicanparts.com/uploads7/914%2BShift%2BLinkage1140904600.jpg) and [loose bar viewed across the web](https://www.ebay.com/itm/256470259123). In the 899 × 1200 product image, the eyes are roughly 1,110 pixels apart and the opening is about 70 pixels across. Scaling to the assumed 900 mm eye spacing suggests a bore near 57 mm. The new cast surround blends into both flanges and tapers from a 64 mm mouth to a 56 mm throat. The actual section, offset and shift-rod travel still need measurement. |
| 039 199 231, two inner mounts | [AASE isolator views](https://www.aasesales.com/collections/porsche-914/products/h2c-u64-10i-101138) show unequal studs. Each mount now has separate long and short stud plates and a waisted rubber core. The two M8 studs terminate on opposite sides of the cushion. Contact faces remain at Z 35 and 65 mm. Internal bonding, stiffness and loaded height are unknown. |
| 914 375 025 00, two transmission mounts | [US PET 302-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=183), [AASE](https://www.aasesales.com/products/noloc-s54-u64-691250) and the [replacement mount underside](https://pmbperformance.com/products/rubber-transmission-mount-for-porsche-914-1970-76) inform the rolled shell, opposing curved ribs, four molded recesses and chamfered M12 sleeve. The replacement photo shows a transverse envelope about as wide as the flange pitch. The trial uses 88 mm over the sides and retains 86 mm between fasteners. Replacement photos establish form only. Check the original stamping, bolt pitch and sleeve projection. |

[SupportDetails.FCStd](SupportDetails.FCStd) and [its STEP](SupportDetails.step) contain 13 replacement solids for three catalog rows. They replace nine previous occurrences. The combined assembly also carries forward 34 engine support components and 26 gearbox components. The [registration check](supports-check.json) tests the replacements against 82 candidate pairs in the retained car and checks 18 planar seats. The [internal solid check](supportdetails-fit.json) covers the replacement set. No tested common volume exceeded 0.001 mm³. Filter clearance is 3.57 mm and the through-bolt radial gap is 0.30 mm on each side. The shared fork export uses the existing trimmed-face and boundary check. Its standard mass integration differs by 27.60 mm³ even though the sampled boundary distance is below 0.000001 mm.

These are static fits. The [894 mm station difference](#mounting-datums), rail coordinates and 394 mm fork spacing still depend on photographic and drawing estimates. Before making parts, measure the eye spacing, shift passage and case offset from the same bar, then measure the two hanger centers and the loaded height on a shell referenced to both axles. No strength or vibration test has been performed.

To rebuild after the existing cabin study, run `support_details.py`, `support_check.py` and `support_assembly.py` in order with the FreeCAD Python interpreter, then publish `supportdetails` using `cooler_web.py`.

## Wiper sweep and front circuits

[Operate the blades](https://tk0130.github.io/Open-914/#sweep) · [Explode arms](https://tk0130.github.io/Open-914/#bladeparts) · [Front circuits together](https://tk0130.github.io/Open-914/#circuits) · [Air distribution](https://tk0130.github.io/Open-914/#distribution) · [Drains](https://tk0130.github.io/Open-914/#drainfit) · [Washer lines](https://tk0130.github.io/Open-914/#washroute) · [Under-tank loops](https://tk0130.github.io/Open-914/#tankloops) · [Tunnel pipes](https://tk0130.github.io/Open-914/#fuelrun)

**Image reference CAD.** [CircuitFit.FCStd](CircuitFit.FCStd) registers 43 trial solids against 145 surrounding parts. Toggle hidden references in FreeCAD to inspect the panels. [WiperSweep.FCStd](WiperSweep.FCStd) and [STEP](WiperSweep.step) contain the 12 parked wiper solids. [FrontCircuits.FCStd](FrontCircuits.FCStd) and [STEP](FrontCircuits.step) contain the other 31, including an alternative rear firewall. The installed master is unchanged. The tracker adds 24 study rows and records the firewall variant against P297-53. Assembly numbers identify the parent part where a single catalog item is split for inspection.

### Blade reach

[![Projected wiping edges at park and during travel on the inclined windshield](blade-sweep.png)](https://tk0130.github.io/Open-914/#sweep)

* [US PET 904-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=434) identifies the two handed arms, washers, nuts and blades. [Parked 1974 car](https://davidsclassiccars.com/porsche/110092-porsche-914-targa-18-l-1974-garage-find-one-owner-great-restoration-project.html) and [restoration photos](https://www.martinmidengine.com/bend-rg-732liter) inform orientation. The [350 mm blade for 914 628 311 10](https://www.dream-machine.fr/en/front-wiper-blade-black-350mm-porsche-911-914-91462831110.html) and [34.9 cm listing for the same reference](https://www.fvd.net/en-ch/shop/wiper-blade-black-metal-left-right-91462831110eq-91462831110~p293835) supersede the previous 340 mm replacement pair. The [left](https://www.finditparts.com/products/10703826/uro-parts-91462831310) and [right](https://www.zoro.com/uro-parts-wiper-arm-uro-wiper-arm-91462831410-91462831410/i/G4036500/) replacement listings give 400 mm overall. They do not specify the effective spindle-to-adapter distances. The [installed reference](https://www.europeancollectibles.com/vehicles/1249/1974-porsche-914-2-0) informs the staggered park.
* [Sections of the reopened solids](screen-stations.json) give 689 mm between the center ledge returns and 1,171 mm across the upper opening at inclined station 670. These reproduce the two [body drawing dimensions](../windshield/README.md#windshield-surround) used to construct the frame. They constrain the opening only. The projected center span of the glass itself is 732 mm. The 34° rake and quartic crown remain assumptions, so the glass surface is unchanged.
* [Layout](sweep_layout.py) takes the existing 364 mm spindle spacing and [crank solution](wipe_path.py). Each spring channel hinges about a transverse pin. The adapter center tracks 29 mm above the [glass graph](../windshield/shape914.py) along the inclined plane normal. The carrier pitches toward the chord between tip heights. The projection preserves the parked profile of the rubber below the spine with a nominal 0.4 mm numerical offset. The browser and [mesh audit](blade_motion.py) apply the same deformation. The STEP model is static. Spring load, rubber compression, adapter articulation and streaking are outside this test.
* **Coverage needs review.** Increasing the projected park stations to 154 and 178 mm and staggering the blades gives modeled spindle-to-adapter spans of 337.24 mm left and 393.53 mm right. The left span in particular needs a direct measurement. [Projected coverage](blade-coverage.json) rose from 25.47% to 27.74%. The left tip reaches station 464.03 mm and the right reaches 522.16 mm. A substantial upper band remains untouched. The [comparison](blade_coverage.py) joins successive rubber edge stations on a 0.5 mm grid and counts their union inside the entire projected G01 pane, including its concealed margins. This is a geometric comparison, with no regulatory or rain-clearing claim. Verify park, arm reach and linkage stroke on a real car.
* [73 poses](blade-motion.json) sample the motor every 5° including closure. The moving groups clear each other and the tested neighboring meshes at the samples. The [minimum mesh distances](blade-gaps.json) include 0.387 mm left and 0.397 mm right between lip and glass, and 12.07 mm left and 11.12 mm right between spindle levers and ducts. The underlying [drive audit](wipe-motion.json) still has the intended motor-to-crank contact. A discrete mesh test cannot certify continuous travel.

### Distribution and washer routes

* [US PET 813-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=375), [control box photographs](https://www.ddk-online.com/phpBB2/viewtopic.php?t=70860), [right box](https://www.ebay.com/itm/154460205788) and [connecting hose](https://914rubber.com/air-box-hose) inform the split upper mouths, transverse hose seats, flap spindles, levers and folded ears. The housings are hollow. The spindle, lever and vane are shown in one trial position. Duct bends, cuffs, housing sizes and symmetry are inferred. Cable adjustment, warm-air connections and defroster outlets remain open.
* The [workshop removal sequence](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=99) and PET inform the paired drops, tee and common tail. P376-20 and P376-25 give 75 and 400 mm. The model fits those centerline lengths with tangent bends. Moving the tee to the left lets the tail descend beside the steering recess while preserving both cut lengths. The CAD gaps to the lower shaft and column boot are 84.99 and 59.73 mm. Tee side, 16 mm lower hose outside diameter, reducer and final exit are provisional. The outlet ends above the floor. **Measure the gap to the tank before routing a real hose.**
* [US PET 904-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=439) distinguishes the black jets and valve starting at 47429 02454. Earlier cars need the other nozzle arrangement. The [pressure washer description](https://914electric.wordpress.com/2011/04/24/washer-switch-hack/) informs the air line and two lines to the column. The jets use the existing cowl holes. Water lines stop near the column and the air hose ends above the spare. The column switch, internal check valve, guide sleeves and tire valve coupling remain open.

### Fuel pipes and remaining conflicts

[US PET 201-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=151) identifies 914 356 062 01 feed and 914 356 063 00 return. The [1970–74 fuel diagram](https://bowlsby.net/914/Classic/zTN_FI_Hose_FuelPump_1970-74.jpg) in the [914 technical notebook](https://bowlsby.net/914/Classic/TechNotebook.htm) gives 10 and 8 mm pipe outside diameters, with 9 × 15 and 7 × 12 hose stock cut to 390 and 440 mm. [1974 installation discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/1061401-trying-replace-old-fuel-lines-1974-1-8l-914-4-a.html) provides context for the tube ends. Material transitions, clamps and engagement lengths remain unresolved. Hoses meet the pipes face to face. The feed turns out of the tank fitting earlier to pass above the tunnel. Tight 10 and 14 mm model bend radii and full cut lengths between faces are **packaging assumptions only**. Verify insertion, allowable bends, retention and chafe protection independently.

The lines enter the existing front tunnel opening on the passenger side. The unmodified TubC05 rear wall overlaps the feed by 33.93 mm³ and return by 26.39 mm³. PortRear trials two passages at Y = 38 and 66 mm, Z = 26 mm with 4 mm radial space around each pipe. The flanged [10 mm feed sleeve](https://914rubber.com/10-mm-fuel-line-grommet) and [8 mm return sleeve](https://914rubber.com/8-mm-fuel-line-grommet) have a 0.12 mm display gap to the pipes. Their barrel lengths and flange sections are photo estimates. The larger sleeve has a PET 1.8V exclusion. The [twin front grommet](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/374354-fuel-line-grommet-part.html) remains separate work. These coordinates are inferred. **Do not use them as drilling locations.** The lines end at X = 1160 mm ahead of the pump plumbing.

| Selected registered surfaces | Closest model gap (mm) |
|---|---:|
| Drain tail to tank / toe panel | 25.52 / 9.11 |
| Feed hose to center tunnel | 1.50 |
| Feed / return hose to stowage pan | 3.13 / 4.63 |
| Two air hose sections to hood reinforcement | 2.27 / 2.16 |
| Water supply to tank | 3.19 |
| Left / right blower ducts to fixed wiper carrier | 5.67 / 5.16 |

The old routing had 0.23 mm from the drain to the tank and 0.50 mm from the feed to the tunnel. The feed still has little allowance for movement or manufacturing variation. [Static checks](circuits-check.json) record 153 candidate pairs against the registered references and between studies, 14 positive planar mating areas, and 23 minimum distances. The [wiper](wipersweep-fit.json) and [circuit](frontcircuits-fit.json) internal reports check the other candidate pairs. All tested combinations in the proposed placement stay below 0.001 mm³ common volume. The original wall conflicts are recorded separately. Adjacent reference parts were not revalidated against one another.

To reproduce, use the project FreeCAD Python environment and run `front_systems.py wipers`, `front_systems.py` and `circuit_check.py` from this directory after building the cowl and cabin studies. Use Python with NumPy and python-fcl for `blade_motion.py`, then publish both studies using `cooler_web.py`. Run `screen_stations.py` with FreeCAD and use Python with Pillow for `blade_coverage.py` and `sweep_sheet.py`. The coverage comparison reads the previous viewer from Git revision 33ad1a3. Please contribute scaled photos of the parked and fully swept blades, the lower drain exit, and both faces of the original tunnel penetrations with the VIN range and measurement datums.

## Front compartment services

[Cowl removed](https://tk0130.github.io/Open-914/#cowlbay) · [Air intake](https://tk0130.github.io/Open-914/#airintake) · [Blower](https://tk0130.github.io/Open-914/#airfan) · [Operate the wipers](https://tk0130.github.io/Open-914/#wipers) · [Under the cowl](https://tk0130.github.io/Open-914/#wiperfit) · [Wiper parts](https://tk0130.github.io/Open-914/#wiperparts) · [Washer bottle](https://tk0130.github.io/Open-914/#washer) · [Fuel fittings](https://tk0130.github.io/Open-914/#pipes) · [Under the tank](https://tk0130.github.io/Open-914/#fuelfit)

**Image reference CAD.** [CowlServices.FCStd](CowlServices.FCStd) and [CowlServices.step](CowlServices.step) contain 41 solids assigned to 22 catalog rows. [CowlBay.FCStd](CowlBay.FCStd) adds 82 surrounding parts, many initially hidden. The installed master and [previous fuel bay](#fuel-tank-and-filler) retain U02 for comparison. This study replaces U02 with the inlet and blower assembly. It retains the positions of the cowl skin, tank, body panels and suspension.

![Sections through the centre intake and blower, right wiper spindle, washer bottle and screened fuel connection](cowl-services.png)

### Geometry and evidence

* **Fresh air.** [US PET 813-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=375) shows the drain spigots, seal, blower ring and separate fan. The grille and sealing frame follow the change at chassis 47329 24929. The [Behr assembly photos](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/1146433-fs-behr-914-fresh-air-box-fan.html) show the tapered sides, spring clips, lower seam, round housing and paired outlets. The box sits under the 16 formed cowl slots. PET prints quantity six on both the box and the spring lines. One box and six clips are shown, consistent with the drawing and photos. The housing and the motor with its fan are counted once each. Blade profile, count, grille pattern, wall thicknesses and port sizes are estimates. Flaps, cable levers, hoses and distribution boxes are absent.
* **Wiper mechanism.** [US PET 904-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=434) identifies motor 914 628 020 13 and drive 914 628 011 20 for the later system. The [loose linkage photo](https://www.benl.ebay.be/itm/252609578718) informs the tubular bridge, two bellcranks and long tie rod. Its listing uses a different suffix, so the catalog controls identification. The two formed pockets in [the cowl model](../windshield/scuttle914.py) locate the spindle axes at local X 104 and Y ±182 mm. Both axes follow the panel normal. Their 364 mm spacing is inherited from the model. The carrier and the lower linkage sit 12 mm deeper than the first trial, where the levers hit the lower cowl return during rotation. The spindle tops stayed fixed.
* **Washer reservoir.** [US PET 904-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=439) shows the spare-tire pressure connection, angled mouth, single ear and lower outlet. The [1974 installation](https://autohunter.com/Listing/Details/25177105/1974-Porsche-914) and [loose bottle](https://www.autopartone.com/products/70-71-72-73-74-75-76-porsche-914-oem-windshield-wiper-washer-reservoir-tank) locate the neck ahead of the deep tail, inboard of the hood spring. The shell and cap share the container assembly number 914 628 075 12. The bracket, ear fastener and valve internals remain open. See the [washer routing study](#distribution-and-washer-routes) for the hoses and jets. Plate 904-20 covers a separate headlamp washer option.
* **Fuel connections.** [US PET 201-05, items 9–15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=147) and the [replacement tube kit](https://www.ebay.com/itm/267135001855) show two bent pipes, two union nuts, two seals and a screen on the larger feed. The [early line discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/617-fuel-line-set-up-carbs.html) distinguishes the larger feed from the smaller return. The 9.5 and 8 mm outside diameters are trial values. Both pipes seat on the existing tank bosses at X −234 and Y 54 / 94 mm. The screen is an envelope. Thread forms, tube bends, hose engagement and routing into the tunnel require measurement. These files cannot establish sealing, fuel flow or a safe installation.

### What clears in this pose

| Parts | Minimum CAD distance in mm |
|---|---:|
| Former trough U02 to expansion tank | 1.00 |
| Revised inlet box to expansion tank | 25.81 |
| Blower housing to expansion tank | 22.66 |
| Blower housing to restraining strap | 10.77 |
| Wiper motor to rear wall U18 | 5.68 |
| Washer bottle to right hood spring | **1.40** |
| Washer bottle to wheelhouse / hood reinforcement | 6.61 / 7.47 |
| Feed / return tube to U18 | 27.73 / 28.24 |

The [internal check](cowlservices-fit.json) tested 97 candidate pairs. The [installation check](cowl-contact.json) tested another 73 against the surrounding parts and confirmed 17 positive planar contacts. The static checks found no common volume over 0.001 mm³. The distances are between modeled hard surfaces in a fixed pose. **Measure the right spring and bottle through hood travel before trusting the bottle position.** The current check includes only the closed spring position. The missing bracket, flexible hoses, manufacturing tolerances and installation motion could change these gaps.

### Wiper travel and reproduction

The **Crank** slider drives [a four-bar model](wipe_path.py) with a 36 mm crank, 155 mm drive link and 65 mm levers. Each position solves the two joint circles and preserves the length of the parallel tie rod. These trial lengths give a 71.22° spindle sweep. [The mesh audit](wipe-motion.json) tests 73 positions, every 5° through one crank revolution. The only reported contact is the intended crank journal against its motor. The parked solid check finds a shared circular face and zero common volume there. [Sampled distances](wipe-gaps.json) list the closest crank station for each moving part against seven nearby surfaces. The [solid recheck](wipe-solid.json) gives **2.59 mm** from each lever to the lower windshield frame at the closest sampled positions (90° left, 275° right), **4.63 mm** between the tie rod and the inlet box at 175°, and **5.00 mm** between each spindle and the cowl bore at 185°. The degrees refer to crank travel relative to the assumed start. This does not establish continuous clearance, motor indexing, arm park or blade coverage on the glass.

With the fuel bay and browser meshes built, run [cowl_services.py](cowl_services.py) using FreeCAD Python. Run `python cad/fitments/exchange.py CowlServices` with OCP to reproduce the [blower STEP check](cowl-exchange.json). Run [cowl_check.py](cowl_check.py) in FreeCAD, [cowl_sheet.py](cowl_sheet.py) with Pillow and [wipe_motion.py](wipe_motion.py) with NumPy and python-fcl. Run [wipe_check.py](wipe_check.py) in FreeCAD to recheck the closest stations on the native solids. Regenerate the browser meshes with [cooler_web.py](cooler_web.py).

[Contribute a scaled photo or measurement](../../CONTRIBUTING.md). The most useful dimensions are the bottle mounting hole relative to the strut centre, spring clearance, spindle spacing and drop, blower register diameter, crank pin centres and fuel union thread sizes.

## Fuel tank and filler

[Installed study](https://tk0130.github.io/Open-914/#fuelbay) · [Tank assembly](https://tk0130.github.io/Open-914/#fueltank) · [Mountings](https://tk0130.github.io/Open-914/#fuelmount) · [Filler](https://tk0130.github.io/Open-914/#filler) · [Sender](https://tk0130.github.io/Open-914/#fuelsender) · [Steering recess](https://tk0130.github.io/Open-914/#fuelshaft) · [Both sides of the divider](https://tk0130.github.io/Open-914/#fuelcheck)

**Image reference CAD.** [FuelTank.FCStd](FuelTank.FCStd) and [FuelTank.step](FuelTank.step) contain 43 solids covering 20 parts catalog lines. [FuelBay.FCStd](FuelBay.FCStd) adds 26 reference parts, with the hood, cowl and spare wheel initially hidden. The original installed master is unchanged. Use these files to compare shapes and plan measurements. Do not use them to fabricate a fuel system or certify fit.

![Longitudinal CAD sections showing the spare, tank strap, steering relief, filler and fuel gauge sender](fuel.png)

### Which parts are represented

* [US PET 201-05, pages 147–150](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=147) lists tank **914 201 010 12** from chassis 47329 24903 and shows the side buffers, bridge over the joint, restraining strap and two lower connections. This study uses the standard US expansion tank **914 201 083 10**. The separate California entry and the 1975-on variant remain separate in the BOM. The neck belongs to item 18. Items 17, 19 and 20 supply the flange gasket, lid and lid seal. The eight M5 × 15 socket screws and 5.3 washers follow items 21 and 22. Each fastener position uses one catalog alternative.
* The [1974 2.0 trunk photographs in lot 43444](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/) show the shallow reservoir on the passenger side, its stepped rear edge, the well around the fluted cap and the central band. The [replacement tank photo](https://www.heritagepartscentre.com/uk/91420101012-fuel-tank.html) and [oblique view](https://pmbperformance.com/products/fuel-tank-for-porsche-914-74-76) guide the asymmetric shoulders, upright pinch seam, pressed relief and offset port locations. The [eight-hole gasket](https://914rubber.com/expansion-tank-gasket) helps identify the flange.
* [US PET 903-05, items 27–30](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=421) supplies the sender **901 741 801 00**, seal and five M5 × 12 fasteners with washers. The [replacement sender listing](https://www.carid.com/uro-parts/fuel-tank-sending-unit-mpn-90174180100.html) gives a 40 mm tube diameter. The [914 sender discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/206444-troubleshooting-non-functional-fuel-guage.html) identifies ground, W and G. The tube length, terminal arrangement and bolt circle are estimates. Explode the assembly to see the sender under the expansion tank.
* The smooth 1 mm nominal wall encloses a **62.31 L gross cavity** before the bosses and sender. The [62 L replacement specification](https://www.coolairvw.co.uk/product/91420101012/) was a scale check only. The model does not establish usable volume, reserve, baffles or fill level. In [the contact report](fuel-contact.json), `inside_mm3` measures solid material within the initial cavity. It excludes empty space inside the sender.

### Static fit in the front compartment

The [pair checks](fueltank-fit.json) cover the 121 internal pairs with intersecting bounding boxes. The [bay check](fuel-contact.json) covers another 100 candidate pairs against the references and rechecks the spare rim and tire against the divider. No pair exceeded 0.001 mm³ of common solid. Fifteen joints have positive planar contact, including both ends of the strap and both faces of each buffer. The contact areas count planar CAD faces only. They do not measure clamping force, rubber compression or sealing performance.

| Closest surfaces in the saved pose | Gap in mm |
|---|---:|
| Expansion tank to fresh-air trough U02 | **1.00** |
| Tank to revised luggage divider | 5.95 |
| Spare tire to opposite side of divider | 20.17 |
| Tank to lower steering shaft / boot | 35.52 / 23.38 |
| Tank to rear wall U18 / pan | 17.72 / 15.00 |
| Expansion tank to closed hood reinforcement | 19.39 |
| Cap to hood reinforcement / outer skin | 32.56 / 43.45 |

**Measure the trough clearance first.** A small change in the estimated reservoir lip, trough or mounting height could erase the gap. With a scale in frame, record the inboard lip relative to the fresh-air trough and bulkhead seal. Also measure the seam height, filler and sender centres, lower outlet spacing, column relief and strap anchors. Include the chassis range and emissions equipment in a [fit report](../../CONTRIBUTING.md).

The drawn sections, flange pitch and clocking, gauges, threads, strap ears, end attachments and port positions remain provisional. The strap screw is represented in the clamped pose. The lower cushions, feed and return pipes, strainer, vapour plumbing, canister and drain routing remain open. The checks exclude those missing pieces, motion, service withdrawal and any existing clashes between reference parts.

### Reproduce the fuel study

With the [spare](#front-tow-bracket-and-spare-wheel), front bay, hood and master built, run [fuel_tank.py](fuel_tank.py) with FreeCAD Python. Run `python cad/fitments/exchange.py FuelTank` with the existing OCP environment to verify the [tank and cap STEP boundaries and mass properties](fuel-exchange.json). Run [fuel_check.py](fuel_check.py) with FreeCAD Python to reopen the solids, audit the installation and cut the four sections. Render them with [fuel_sheet.py](fuel_sheet.py) and rebuild the browser assets with [cooler_web.py](cooler_web.py).

## Headlamp mounts and travel

[Operate the right lamp](https://tk0130.github.io/Open-914/#lamptravel) · [Both lamps](https://tk0130.github.io/Open-914/#liftpair) · [Inner pivot](https://tk0130.github.io/Open-914/#pivotinner) · [Outer pivot](https://tk0130.github.io/Open-914/#pivotouter) · [Beam and carrier](https://tk0130.github.io/Open-914/#liftpod) · [Earlier interference](https://tk0130.github.io/Open-914/#lampfit)

Move **Opening** to turn the motor cranks, rods, sleeves, carriers and lids together. The right-side view omits the cross panel and wheelhouse for access. Both are present in the two-lamp view. The original installed master stays available as a control. The revised assemblies are **image reference CAD**.

[![Lamp travel, spare installation, tow bracket and centre clamp in section](lamp-spare-sections.png)](lamp-spare-sections.png)

[**LampMount.FCStd**](LampMount.FCStd) and [**LampMount.step**](LampMount.step) contain 45 solids. [**LampFit.FCStd**](LampFit.FCStd) contains 71 solids closed, including the earlier actuators, covers, drains, adjoining wheelhouses and gutter sections.

| Evidence | Interpretation in this study |
|---|---|
| [US PET 905-00, items 6–11](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=443), [inner backing plate](https://914rubber.com/3-hole-inner-backing-plate-for-headlight-pivot) and [adjustment notes](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/122041-adjusting-headlight-door-height.html) | Three inner screws and two outer screws per side. The plates are 914 750 169 10 inboard and 914 750 167 10 outboard. The upright on the outer cheek now steps over its edge. Ten M6 × 10 screws and ten J6.4 washers complete the two stacks. The screw uses the first PET alternative N 014 750 3. Check against N 014 750 13. Head, tooth form, adjustment clearance and pitches are estimates. Threads use smooth cylinders. |
| [Pivot bushing](https://914rubber.com/headlight-pivot-bushing/) and [PET continuation](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=444) | The flanged sleeves fit reamed ends of the tube. Trial dimensions are 7.9 mm journal OD, 8 mm sleeve ID and 11 mm carrier bore. The blank post-1970 bracket numbers remain unconfirmed. Sleeves use the parent rows for tracking. |
| [US lamp reference and source photos](../lighting.md), [PET 905-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=443) and [1974 car](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/) | The 178 mm sealed beam, band and aiming bucket move 6.8 mm rearward in the **deployed beam frame**. Shorter carrier ears meet the new cup location. The rounded black surround has tapered cheeks, side vents and clearance for the bellcrank. The existing lever, motor and transverse axis remain registered. |
| [PP340B](https://www.restoration-design.com/store/product/PP340B) and [original cross panel](#front-cross-panel) | The previous rearward-facing tabs crossed the lens path. The alternate end webs turn forward under the brows and leave the lower pressings, nine ports, bracket lands and latch centre unchanged. The depth of this draw is a clearance hypothesis. Check the upper section and attachment details before accepting it. |

**Checks.** The [native contact audit](lamp-contact.json) finds positive planar seats at the four brackets and four backing plates. It checks 258 closed and 82 raised candidate pairs against the surrounding parts. The [internal fit audit](lampmount-fit.json) covers the closed assembly. No common volume above 0.001 mm³ was found in these tests.

The [motion file](lamp-motion.json) drives both the mesh check and the viewer. The journals share X = −887.127 mm and Z = 457 mm. The output axes sit at X = −956.127 mm and Z = 301 mm. The inherited 60° lift and estimated lever geometry imply a 38.61 mm crank throw and 152.68 mm rod span. Solving the two circle constraints at 31 crank positions closes the linkage at both pins. No triangles intersected in the sampled moving-to-fixed or separate linkage group checks. The checks cannot certify continuous travel. Stops, backlash, lid attachment hardware, wiring clearance and motor timing remain open. Measure both pin centres relative to the 776 mm seat edges, the two screw patterns, crank radius and actual closed and raised stops.

## Front tow bracket and spare wheel

[Installed trial](https://tk0130.github.io/Open-914/#sparefit) · [Centre clamp](https://tk0130.github.io/Open-914/#spareclamp) · [Underside and tow eye](https://tk0130.github.io/Open-914/#towfit) · [Bare floor](https://tk0130.github.io/Open-914/#stowfloor) · [Earlier divider conflict](https://tk0130.github.io/Open-914/#stowcompare)

[**SpareFit.FCStd**](SpareFit.FCStd) and [**SpareFit.step**](SpareFit.step) contain ten solids. [**SpareBay.FCStd**](SpareBay.FCStd) places them in the revised nose with the earlier F04 hidden. To compare the two dividers, hide StowDivider before showing F04.

* **Tow attachment.** [US PET 801-05, items 5 and 21](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=290) identifies the forward lug 914 501 531 10 and the through-1974 bracket 914 501 408 10. The [lug photograph](https://www.aasesales.com/collections/porsche-914-body/products/c5d-r77-36d-106607) and [prior scaled profile](../review/chassis/README.md) establish the two-hole form. The bracket and lug move together from X = −1118 to −973 mm. The saddle lands on the flat floor between the front bend and the draw. The initial 19.26 mm gap is gone. Model contact is 5,201 mm² at the pan and 298 mm² at the lug. The saddle profile, station, attachment method and welds need inspection. **Do not use this study to fabricate or rate a towing point.**
* **Wheel.** [US PET 601-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=251) lists five wheels. The [road wheel study](../fitments/README.md) documents the 5½J × 15 ET40 sport wheel 914 361 016 00 and 165 R15 tire. This fifth copy uses the full tread and steel pressing. The [1974 compartment photo with carpet lifted](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/) shows a face-down wheel. The photo establishes orientation only. The selected model is the steel option. The wheel centre at (−733, 0, 196.245) mm and 13.71° rearward rise are fitted values, chosen to put the tire close to both the forward bead and the rack shelf.
* **Retention.** The [PP337H repair part](https://www.autoatlanta.com/collections/914-70-76-body/products/914-spare-tire-hold-down-in-front-trunk-914) locates a welded bridge and captive nut in the floor. The revised circular draw is centred at X = −761 mm. The offset bridge places the vertical screw at X = −723 mm through the inclined wheel bore. A dished clamp seats on the mounting face and carries a level screw pad. S24 tracks these estimates. No service number, thread engagement, fastener length or tightening specification has been established for the clamp.
* **Bulkhead.** The [bare 1972 shell](https://www.martinmidengine.com/1972-porsche-914-17l) shows the stepped division behind the spare. With the revised wheel, the old F04 cuts through both rim and tire. The revised lower central relief and four feet preserve the original upper return and outer flanges. The existing rack shelf, six suspension bores, two crossmember holes and steering opening retain their prior axes. The recess depth is inferred. Verify the tank envelope, divider section and full wheel position on a 1974 car before combining these alternatives with the master.

The [spare audit](spare-contact.json) and [internal volume checks](sparefit-fit.json) document the static pose. The nearest nose plug is 4.78 mm from the tire and the revised divider is 20.17 mm away. Nominal separations of 0.025 mm at the front bead and 0.086 mm at the shelf represent near seating in a rigid model. There is no tire deformation or clamp load in this calculation. The [independent STEP audit](spare-exchange.json) resolves an initial 10.14 mm³ rim volume difference to less than 0.00002 mm³ with adaptive integration. Both trimmed boundaries agree within 0.001 mm.

**Reproduction.** With the [front bay](#front-trunk-floor-and-lamp-wells), original road wheel and master meshes built, run [lamp_mount.py](lamp_mount.py) in FreeCAD Python, then [lamp_motion.py](lamp_motion.py) with NumPy and python-fcl. Run [lamp_check.py](lamp_check.py), [spare_fit.py](spare_fit.py) and [spare_check.py](spare_check.py) with FreeCAD Python. Run `python cad/fitments/exchange.py SpareFit` with the existing OCP environment. Extract the [section curves](lamp_spare_sections.py) in FreeCAD and [plot them](lamp_spare_sheet.py) with Pillow. Regenerate the browser meshes with [cooler_web.py](cooler_web.py). [Contribute a measurement or a fit report](../../CONTRIBUTING.md).

## Front trunk floor and lamp wells

[Revised assembly](https://tk0130.github.io/Open-914/#frontbay) · [Spare wheel recess](https://tk0130.github.io/Open-914/#baypan) · [Right well](https://tk0130.github.io/Open-914/#lampwell) · [US reinforcement](https://tk0130.github.io/Open-914/#baybrace) · [Left cable bend](https://tk0130.github.io/Open-914/#baycable) · [Lamp conflicts](https://tk0130.github.io/Open-914/#lampfit) · [Original panels](https://tk0130.github.io/Open-914/#nosecheck)

[FrontBay.FCStd](FrontBay.FCStd) and [FrontBay.step](FrontBay.step) contain 15 **image reference CAD** solids. [FrontBayFit.FCStd](FrontBayFit.FCStd) adds the cross panel, adjoining gutters, wheelhouses, suspension reinforcements and bulkhead. The two closed lamps, brows and covers start hidden. These alternatives leave the installed master and previous studies intact.

[![Longitudinal cuts comparing the old and revised pan and right lamp shelf against the cross panel](frontbay-sections.png)](frontbay-sections.png)

### Evidence and assumptions

* **Width.** [Porsche workshop manual, body alignment dimension b, figure 1](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=130) specifies 776 mm across the outer edges of the weatherstrip seats between the lamp compartments. The old seats span 778 mm. Trimming 1 mm per outer edge gives Y = ±388 mm with the channel bottom, mitres and bulb path retained. This measurement constrains one width. It cannot establish depth, rake or sheet thickness.
* **Floor.** [US PET 801-05, item 2](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=290) identifies 914 501 938 11. [PP337](https://www.restoration-design.com/store/product/PP337) and the [partial PP337B repair](https://www.restoration-design.com/store/product/PP337B) inform the recess, interrupted annular pressing and bead layout. [Workshop repair sequence 20.1-4/6–7](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=147) shows how the floor, housing and nose come together. The front return laps the saved pressing. The steering shelf comes from F01 aft of X = −664 mm. All six front suspension hole axes, two crossmember holes and the inclined steering opening carry over. The spare recess, bridge and captive nut move together by 80 mm to a trial X = −862 mm. Verify the wheel centre, tilt, tyre envelope and retaining screw on a car.
* **Wells.** [US PET 801-15, items 5 and 6](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296) identifies the left and right housings and two pairs of drains. The folded wall, motor mounting area and access openings follow the [1974 2.0 compartment photos, lot 43444](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/). The existing motor sets the provisional crank axis. The 32 mm opening, three 7 × 14 mm adjusting slots at 42 mm radius and harness collars need measurement. Both drain pairs reuse the prior tube profiles and 10 mm shelf holes. Confirm which suffix belongs inboard. The pocket and weatherstrip seat share their housing number.
* **US corner plates.** [US PET 801-05, item 26](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=290) lists 914 502 109 10 left and 914 502 110 10 right through 1974. The photo with the carpet lifted in [lot 43444](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/) shows the curved relief beside the spare, the flange and three pierced beads. Mirroring, 245 mm shelf height, rib sizes, concealed returns and nominal 1.2 mm sheet are estimates. The model does not establish weld locations or structural performance.
* **Release cable.** The same car shows a guide along the left side. The [prior cable](#lower-hood-lock) cuts through the new pocket wall and back. This separate route turns inboard of the motor before passing behind the well. Only the first two bend locations change. Both ends, the 59 mm trial radius, and the guide and wire sections stay fixed. The exact bend, clips and travel still need inspection.

### Closed fit and open questions

The [contact report](frontbay-contact.json) compares the saved pieces against 109 neighbours. Of these pairs, 124 required a solid intersection after the bounding box screen. No new pair exceeds 0.001 mm³, including the [internal checks](frontbay-fit.json). The original 58 mm floor gap becomes 5,036 mm² of planar contact. Each well shares 4,468 mm² with the nose, and each corner plate shares 1,765 mm² with the nose and 864 mm² with its well. Each drain seats on the shelf. The new guide clears the left lamp motor by 14.67 mm and the wheelhouse by 6.30 mm. These are static model results. Contact area does not establish production fit.

**Earlier conflicts.** See the [revised pivot trial](#headlamp-mounts-and-travel) and [revised towing and spare study](#front-tow-bracket-and-spare-wheel). On each side five original lamp pieces intersect the cross panel. The surround and outer pivot also touch through the wheelhouse. The old F11 towing saddle sits 19.26 mm from the pan. Check the lamp pivot axis, closed rim to gutter distance, tow-lug attachment and spare-wheel section on one unmodified car before adjusting these parts. [Contribute measurements](../../CONTRIBUTING.md) with scales and identifiable datum points. Do not use these estimates for cutting, suspension alignment, towing or latch adjustment.

**Reproduction.** After building the master, HoodFit, HoodDetail, Release and NosePanel studies, run [front_bay.py](front_bay.py), [front_bay_check.py](front_bay_check.py) and [front_bay_sections.py](front_bay_sections.py) with FreeCAD Python. Run [front_bay_sheet.py](front_bay_sheet.py) with Pillow to plot the saved sections and [cooler_web.py](cooler_web.py) to publish the meshes.

## Front cross panel

[Cross panel and lower lock](https://tk0130.github.io/Open-914/#crosspanel) · [Bare pressing](https://tk0130.github.io/Open-914/#nosebare) · [Lock mounting](https://tk0130.github.io/Open-914/#lockseat) · [Plug profile](https://tk0130.github.io/Open-914/#noseplug) · [Unresolved pocket and pan interfaces](https://tk0130.github.io/Open-914/#nosecheck)

[NosePanel.FCStd](NosePanel.FCStd) and [NosePanel.step](NosePanel.step) contain the pressing, saddle, nine plugs and three sets of fasteners. [NoseFit.FCStd](NoseFit.FCStd) adds the two lock assemblies, transverse gutter, wire and guide for a 44-solid comparison. The CAD is a **photo-based fit study** in the revised lid frame. The original F03, front floor and pockets are still available in the master.

### Shape and parts evidence

* **Cross panel 914 502 031 12.** [US PET 801-15, item 3](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296) and [Restoration Design PP340B](https://www.restoration-design.com/store/product/PP340B) identify the 1972–74 pressing. The front and oblique photos show the turned edges, two vertical ribs, end pads and shield-shaped draw around the latch. The [Heritage face view](https://www.heritagepartscentre.com/uk/91450203112b-front-cross-panel.html) distinguishes the round holes from the small horizontal slots and shows increasing pitch toward the ends. The paired half-pattern was rounded to 90, 181, 280 and 391 mm from the central hole. The scale uses the approximate 1,277 mm width of the previous F03 study. The return angle follows its 81 mm change in X over 325 mm in Y. The 1.2 mm sheet, die depths, local radii, generally flat centre and outer tab shapes need verification. These parameters are not a developed blank or a constant-thickness forming solution.
* **Lock support.** The image shows an access hole and three piercings. The hidden support shape is an inference. The model treats the saddle as part of the cross panel for tracking and provides a separate solid for review. The sloped face picks up the three slots on the [lower lock](#lower-hood-lock). The screw axes project through the front draw. The triangular layout spans 84 mm across the upper pair with a 45 mm drop to the third screw in the lock frame. Those values follow the existing latch estimate. Captive boss shape, joining method and hole tolerances are unknown.
* **Fasteners.** [PET 803-00, items 13–15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=313) gives M6 × 12, A6 and 6.4 mm, three of each. The [socket-drive screw photo](https://www.aasesales.com/collections/porsche-914/products/d2b-b52-005i-103770) guides the 900 119 129 01 option. N 012 007 2 and N 011 524 7 are the selected washer rows. Check the actual finish and variant on a 1974 car. Alternate rows are not additional installed sets. Threads are smooth envelopes.
* **Nine stoppers 914 559 252 10.** [914Rubber](https://914rubber.com/front-trunk-nose-panel-plug-for-porsche-914) confirms the quantity and location at 801-15/24. The [Mavment side view](https://www.mavment.com/en/caps-grille-spare-parts-porsche-914/48103-front-cross-panel-sealing-cap-91455925210.html) shows the two lips and recessed face. The 42 mm aperture is a trial based on the prior 42.4 mm estimate and image proportions. The model shows static clearance only. It gives no reliable interference, pull-out force or sealing specification.

### Fit results

In the old comparison the lower lock was 153.11 mm from F03. This revision locates the support from the striker and the revised gutter. It does not translate the old panel by that distance. The [reopened assembly](nose-contact.json) shows face contact at both saddle interfaces and 37.06 mm² of bearing area per washer on the slotted pressing. There is 4.07 mm between the saddle and the wire. The upper return follows the gutter within 0.27 mm at its closest point. [Internal solid checks](nosepanel-fit.json) exclude the adjacent older panels.

**Original interfaces.** The [revised front bay](#front-trunk-floor-and-lamp-wells) addresses the pan and pockets separately. In [NoseCheck.FCStd](NoseCheck.FCStd) and the [comparison view](https://tk0130.github.io/Open-914/#nosecheck), the saved F07 pockets intersect the pressing and two outboard plugs. The nearest F01 pan surface is 58 mm away. The old headlamp pocket and floor stations predate the body-length revision. Check the pan seam height, pocket leading flanges, bumper attachment planes and lock depth against a single car before combining the parts. The simulated washer seats do not establish latch engagement or safety.

Run [nose_panel.py](nose_panel.py) and [nose_check.py](nose_check.py) in FreeCAD Python. The second script needs the saved HoodFit, Release and master documents. Publish the meshes with `cooler_web.publish('nosepanel')`.

## Hinge profile

[Revised opening](https://tk0130.github.io/Open-914/#hoodtrace) · [Previous opening](https://tk0130.github.io/Open-914/#hoodopen) · [Left hinge](https://tk0130.github.io/Open-914/#tracehinge) · [Arm pair STEP](HingeTrace.step) · [Arm pair FreeCAD](HingeTrace.FCStd) · [FreeCAD at 62°](TraceMotion.FCStd)

[![Same-station sections of both arm versions at 62 and 74 degrees](hinge-compare.png)](hinge-compare.png)

The [left](https://www.aasesales.com/products/e3g-118548) and [right](https://www.aasesales.com/products/e3g-118549) used-arm photos give projected pivot-to-throat drops of 84 and 93 pixels. The two slot spacings are about 163 and 183 pixels. Scaling each view by the existing **assumed 83 mm slot pitch** gives 42.8 and 42.2 mm respectively. Both share the scale assumption and perspective bias. The revised arms follow this deeper opening with a new turned rim, lower edge and stiffening rib. The two mounting slots, spring eyes, shoulder bolts and cowl remain at the same coordinates.

[Twenty static poses](trace-motion.json) reuse the unchanged pairs of the [previous sweep](hood-motion.json) and recalculate every candidate involving either revised arm. No positive common volume above 0.001 mm³ was found through the 72° sample. At 74° each arm contacts the cowl by 0.62 mm³. The skin first contacts at 76° as before. The earlier arms first touched at 62°. These samples cannot establish the car's opening limit. Spring motion, seals, lock release and structural deflection remain outside the sweep.

Run [hinge_trace.py](hinge_trace.py), [trace_motion.py](trace_motion.py) and [trace_sections.py](trace_sections.py) in FreeCAD Python after rebuilding [the baseline](#hood-opening). [hinge_sheet.py](hinge_sheet.py) draws the two pairs of sections with Pillow. Each row uses the same cutting plane for both arms. Volume labels describe the complete left arm. Publish with `cooler_web.publish('hingetrace')`.

## Lower hood lock

[Lower latch](https://tk0130.github.io/Open-914/#lowerlock) · [Both halves](https://tk0130.github.io/Open-914/#lockpair) · [Release cable](https://tk0130.github.io/Open-914/#pullroute) · [Left spring](https://tk0130.github.io/Open-914/#springend) · [Spring pair](https://tk0130.github.io/Open-914/#hoodsprings)

[Release.FCStd](Release.FCStd) and [Release.step](Release.step) contain 15 solids in the revised hood frame. These are image reference CAD. The [US PET, 803-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=313) establishes the service numbers and quantities. It supplies no production dimensions for these shapes. Purchased assemblies keep their parent number in the browser.

| Component | Evidence and interpretation |
|---|---|
| Lower lock 914 511 052 10 | [Rix mechanism side](https://www.rixaircooled.com/store/p47/porsche-914-lower-front-trunk-latch.html) and [Sierra Madre pressed face](https://sierramadrecollection.com/products/porsche-used-lower-hood-latch-914-70-76-914-511-052-10used) show the offset channel, three pierced ears, throat, fork, two pivot heads, link, return springs and cable end. The PET M6 hardware gives a rough scale. A 6.9 mm trial slot width sets the other proportions. Plate thickness, pivot spacing and hidden cam faces need measurement. Return coils omit hook ends. The lever positions illustrate layout only. |
| Wire 914 511 091 10 and tube 914 511 231 10 | [914Rubber](https://914rubber.com/front-trunk-pull-cable-and-guide-tube-kit) and [PMB](https://pmbperformance.com/products/front-trunk-pull-cable-and-guide-tube-kit-for-porsche-914-and-914-6-1970-76) identify the separate wire and guide. [Owner description](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/212091-front-tronk-cable.html) describes the clamp. The light-coloured guide in [1974 compartment photos](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/) informs the left-side route. The continuous hollow tube and solid core use tangent bends. PET 801-15 and 803-00 list the same tube. There is one occurrence. Clip locations, firewall pass-through, handle attachment, diameters and cut lengths remain open. |
| Two springs 914 511 163 10 | [914Rubber variant comparison](https://914rubber.com/late-hood-spring) distinguishes the longer late spring under the shared number. The 1974 photos show the dark coils and bent hook. The [1973 conversion photos](https://porsche914e.blogspot.com/2012/02/front-hood-gas-strut-installation.html) show the original notched support. Only the support informed this model. Its folded foot sits on F06. The middle notch and existing hinge eye locate the leads. Mirrored winding, 48 turns, 3.3 mm wire, 23 mm mean diameter, 4 mm pitch and notch spacing are trial values. No spring rate or retention load has been measured. |

**Closed trial.** The [contact report](release-contact.json) compares the assembly against HoodFit and selected old front panels. The guide clears the left wheelhouse by 6.30 mm, the strut tower by 4.21 mm and the hinge arm by 14.73 mm in this closed pose. A 1.10 mm gap remains between the fork and striker. The body-side lock follows the revised striker, leaving **153.11 mm minimum distance to the old F03 front panel**. This shortest distance is neither a required fore-aft shift nor a target dimension. The [new cross panel study](#front-cross-panel) adds trial hardware. Survey the shelf, three screw centres and nose panel against the hinge pins to verify it. Do not use this study to set a safety latch or fabricate a cable.

[release.py](release.py) runs under FreeCAD Python. It constructs the coil in eight-turn sections and checks the total helical length analytically. Run `python cad/fitments/exchange.py Release` with OCP for the [independent spring integration](release-exchange.json), then [release_check.py](release_check.py) in FreeCAD. [Internal intersections](release-fit.json) are recorded separately from the body comparison.

## Hood opening

[Move the hood in the viewer](https://tk0130.github.io/Open-914/#hoodopen) · [FreeCAD at 60°](HoodMotion.FCStd) · [Sampled poses and volumes](hood-motion.json)

[hood_motion.py](hood_motion.py) recovers a common axis from the 4.98 mm radius shoulder surfaces on both saved pins at X −200.018 and Z 598.872 mm. Sixteen rigid pieces rotate together about +Y. The pins stay visible. Seventeen stationary parts include the revised front wings, closed lamp covers, cowl, screen, surround, hinge bases, bulkhead and metal troughs. Each pose uses bounding boxes followed by exact solid intersections for candidate pairs. The slider steps through the saved poses. Its result always describes the full comparison set.

| Sample | Model result |
|---|---|
| 0°, 2°, 5°, 10°, 15°, 20°, 30°, 40°, 50°, 60° | No overlap above 0.001 mm³. The highest skin point at 60° is Z 1288.21 mm in this model frame. |
| 62° through 74° in 2° steps | Both hinge arms intersect U01. The first affected sample gives 15.06 mm³ per side. |
| 76°, 78°, 80° | The lid skin also intersects U01, starting at 210.91 mm³ at 76°. |

[![Side cuts through the first hinge and lid overlaps, showing the prior samples at the same stations](opening.png)](opening.png)

[opening_sections.py](opening_sections.py) takes transverse stations through the largest common solid at each first affected sample. [opening_sheet.py](opening_sheet.py) plots each pair at the same scale using those native sections. Yellow shows the cut through the overlap. Captions give the full volume for the named part.

These are discrete checks of an unmeasured assembly. The observed intervals do not establish the real stop angle or certify continuous clearance. The study excludes seal compression, spring deformation, the lower lock and cable. Verify the pin axis, the cowl return and the arm's swept edge on an original car before changing those contours. Rebuild the browser data with `cooler_web.publish('release')` after both studies.

## Front lid hardware

[Hood underside](https://tk0130.github.io/Open-914/#hood) · [Inner pressing](https://tk0130.github.io/Open-914/#hoodframe) · [Upper latch](https://tk0130.github.io/Open-914/#hoodlatch) · [Right hinge](https://tk0130.github.io/Open-914/#hoodhinge) · [Hood on seals](https://tk0130.github.io/Open-914/#hoodbed) · [Pockets and drains](https://tk0130.github.io/Open-914/#drains)

[HoodFit.FCStd](HoodFit.FCStd) combines the revised lid, upper latch and both hinge assemblies with the saved GutterFit geometry. Toggle FitE05 to see the underside. [DrainFit.FCStd](DrainFit.FCStd) uses the original F07 pocket coordinates. [HoodDetail.step](HoodDetail.step) and [HoodDetail.FCStd](HoodDetail.FCStd) contain all 23 new solids, including the four drains at their original pocket locations. Keep these two coordinate studies separate when assessing clearances. No new geometry replaces the installed master. All dimensions below are in mm.

### Evidence and assumptions

* **Lid 914 511 001 10.** The [open hood in 1974 lot 43444](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/) shows two center apertures and three pairs of smaller openings. The lamp steps and outer corners register this view to FitE05. The wide front opening tapers towards the striker. The shallow rear opening spans the tank. The new web follows the double crown, with a deeper crossmember above the divider. The eight draw walls, outer return, bonding flange, two lock holes and four hinge slots form one solid. The 1 mm vertical sheet allowance, 20 mm nominal drop and additional 19 mm center draw are estimates. The cross sections use sloped faces between shoulder stations. The rolled outer hem, adhesive and spot welds are unresolved.
* **Hinge arms and brackets.** [US PET 803-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=313) gives the four handed parts at positions 2 and 3 and the two fit bolts at 4. The [left arm](https://www.aasesales.com/products/e3g-118548) and [right assembly](https://www.aasesales.com/products/e3g-118549) show a turned rim, curved web stiffener, notched mounting shelf, spring tab and two-hole body plate. In the 600 × 450 DSCN6060 view the slot centers are near (363, 132) and (526, 134). Their separation sets the image scale using an assumed 83 mm pitch. The resulting pivot and body holes need a survey. Handed parts use reflected geometry. The fit bolt has a plain thread envelope. See the separate [spring study](#lower-hood-lock) and [revised hinge sweep](#hinge-profile). Hood mounting screws and body attachment still need verification.
* **Lock 914 511 051 10.** [Rix's upper lock photos](https://www.rixaircooled.com/store/p49/porsche-914-upper-hood-latch.html) show the slotted plate, returned ears, riveted striker and sprung secondary catch. The existing E06 study supplies the provisional 62 mm pitch. PET positions 9–11 guide the M6 × 15 screws, compressed B6 rings and B6.4 washers. Check the finish variants, backing plate dimensions, grip length and threads. The six-turn coil omits the terminal legs. No engagement with the lower lock or release cable is implied.
* **Headlamp drains.** [US PET 801-15, position 6](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296) lists two each of 914 502 429 10 and 914 502 429 11. F07 has two 10 mm holes per side at X = −1094, absolute Y = 447 and 593. Both variants use the same estimated 9.8 mm shank, 8.2 mm open bore, 35 mm drop and flared seat. The inboard 10 and outboard 11 assignments are provisional. The drawings do not establish which tube goes where, or their section and length. The saved solids show both seats touching the pocket floor with no common volume and a clear axial ray through all four openings. Downstream routing is unverified.

![Three sections of the closed hood, including local contact with the cowl rubber](hood.png)

### What the contacts mean

[The saved comparison](hood-check.json) checks 38 candidate pairs against the surrounding panels and seals. Only the undeformed cowl rubber intersects the inner pressing. The two regions extend from approximately 169 to 517 mm either side of center. At Y = 0 the same seal still shows a 1.20 mm vertical gap. The tank divider gap at X = −477 falls from 48.05 mm on the skin-only baseline to 10.11 mm under the new crossmember. The right side probe at X = −560 reads 0.81 mm. The nose and bucket probes still reach the outer skin. These checks do not establish sealing pressure, watertightness or safe latch operation.

For a useful physical comparison, measure the hood skin to inner flange at the center crossmember and both hinge lands, the uncompressed seal height and the cowl groove depth at Y = 0 and ±335. A full-size side tracing of the hinge with bolt centers and a photo of both drains beside a rule would resolve the scale and suffix questions.

### Rebuild and audit

Use FreeCAD Python with [hood_detail.py](hood_detail.py), which imports [hood_web.py](hood_web.py). Then run `python cad/fitments/exchange.py HoodDetail` with OCP, [hood_check.py](hood_check.py) with FreeCAD and [hood_sheet.py](hood_sheet.py) with Pillow. Publish `hooddetail` through [cooler_web.py](cooler_web.py). [Internal comparisons](hooddetail-fit.json) check the 23 solids. The default STEP integration shifted the calculated centroid of the thin pressing by 0.00213 mm. [Adaptive integration and two-way edge samples](hood-exchange.json) resolve the difference below 0.001 mm without changing the geometry.

## Front trunk seals

[Open trunk](https://tk0130.github.io/Open-914/#gutter) · [Closed lid](https://tk0130.github.io/Open-914/#gutterfit) · [Headlamp ledge](https://tk0130.github.io/Open-914/#sealprofile) · [Bare gutter](https://tk0130.github.io/Open-914/#trough) · [FreeCAD comparison](GutterFit.FCStd) · [New solids](Gutter.FCStd) · [STEP](Gutter.step)

[US PET 803-00, items 6 and 7](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=313) shows the stepped outline and separates the center strip. [PMB's kit photo](https://pmbperformance.com/products/front-trunk-and-bulkhead-seal-kit-for-porsche-914-all-years) shows a complete perimeter frame and a separate coil. The [1974 car in lot 43444](https://bringatrailer.com/listing/1974-porsche-914-2-0-40/) shows the bonded turns along both lamp boxes, a bow across the latch panel and a second strip curving around the strut tops. See the frontal open-trunk view and the close-up of the stamped chassis number. The [installation notes](https://wiki.914rubber.com/doku.php?id=front_trunk_seal) describe the thin edge facing up and a stepped corner on the replacement. The [bulkhead listing](https://914rubber.com/bulkhead-seal-for-front-rear-trunk) identifies the strip that separates the tank from the luggage space.

* **914 511 901 10** is one gasket. Eight solids distinguish the nose, two pairs of headlamp returns, two side runs and the scuttle segment. The foot, offset shoulder and inclined wiping edge follow the PET inset. The 14 mm foot, 17 mm height, lip section and radii are estimates. The aft segment uses a narrower, tilted section inside the existing U01 pressing. Small reliefs at the mitres and open end transitions at the scuttle stand in for unmeasured bonded corners.
* **914 511 902 10** follows the F04 flange and turns outboard past the tank. The tower bends use a cubic control polygon with a constant section. The suffix follows the replacement listing. PET also lists 914 511 902 12. Confirm the original profile and application before substituting either one.
* **Seven sheet-metal returns** are associated with the cross panel, wheelhouses and headlamp pockets. PET numbers identify their parent panels. These are local sections of the pressings. The 1.2 mm stock, 17.6 mm clear trough width, return heights, bend radii, 9 mm nose bow and weld lands are trial dimensions. The cowl already carries the eighth channel. No drain holes, adhesive, seam sealer or spot welds have been inferred.

![Vertical sections of the side channel, cowl channel and fuel tank divider](gutter.png)

The bed follows the double crown of FitE05 in the **revised body coordinates**. The comparison includes both revised wings, both translated headlamp covers, U01, F04 and the outer lid. Toggle FitE05 to inspect the closing line. [Internal intersections](gutter-fit.json) and [panel checks](gutter-check.json) use the saved solids. This skin-only baseline excludes the [new inner pressing](#front-lid-hardware). The 2.31 to 2.70 mm perimeter gaps and 48.05 mm divider gap are vertical samples to that skin. They do not predict rubber squeeze. The original master and its older lid structure remain separate. Useful measurements include an end view of each uncompressed extrusion beside a scale, channel depths at the lamps and latch, both corner radii and a transverse section through the closed lid reinforcement above the tank wall. The current studies cannot establish drainage or weather resistance.

Rebuild with FreeCAD Python in order using [gutter.py](gutter.py), [gutter_check.py](gutter_check.py) and [gutter_sections.py](gutter_sections.py). Run [gutter_sheet.py](gutter_sheet.py) with Pillow to draw the saved cuts. The section positions are in the vehicle frame in mm. The 1,312 mm model span checks the end curves for regressions. The actual span is unknown.

## Boge rear dampers

[Pair](https://tk0130.github.io/Open-914/#boge) · [One damper](https://tk0130.github.io/Open-914/#damper) · [Lower eye](https://tk0130.github.io/Open-914/#damperfoot) · [Rod and cap](https://tk0130.github.io/Open-914/#damperhead) · [FreeCAD](Boge.FCStd) · [STEP](Boge.step)

[US PET 502-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=244) specifies **914 333 051 02** for the four-cylinder Boge pair and **914 333 503 00** for the stepped caps. The line drawing guides the lower eye, pan ledges, cylindrical housing, rod and raised cap boss. The guide, scraper and rubber-to-sleeve interface are inferred exterior details. Seven pieces describe each damper assembly and the cap is a separate service part. The Bilstein support ring has been left out.

The [Bilstein replacement data](https://eeuroparts.com/product/bilstein-24-001793-suspension-shock-absorber-rear) list an 18 mm eye. That agrees with the existing nominal pin. The 18.2 mm sleeve bore, 32 mm sleeve width, 44.5 mm barrel, 16 mm rod, seat location, cap section and 460 mm eye-to-shoulder display length are estimates. The M12 × 1.5 stud follows the upper hardware study. The free spring remains separate. No load curve, piston internals, travel limits or installed angle are represented.

[Interface checks](boge-check.json) place the existing pin in the eye and compare the lower pan and stop disc locally. The cup and cap touch their respective seats in these separate checks, with 0.10 mm radial clearance to the pin. The [previous pin budget](hardware-check.json) leaves 18.5 mm before the eye and exposed threads. The trial sleeve exceeds it by **13.5 mm**. Measure the actual underhead length, trailing arm sleeve, clamped eye width, washer stack and thread projection together before revising the mount. This discrepancy belongs to the model.

Run [boge.py](boge.py) with FreeCAD, then `python cad/fitments/exchange.py Boge` with OCP and [boge_check.py](boge_check.py) with FreeCAD. The [STEP audit](boge-exchange.json) checks trimmed edges in both directions and independently integrates the two helical rods. The [pair checks](boge-fit.json) cover overlapping bounding boxes in the loose assembly. Publish both mesh sets with [cooler_web.py](cooler_web.py) and the viewer mesh simplifier.

## Rear stabilizer

[Assembly in 3D](https://tk0130.github.io/Open-914/#sway) · [Bar plan](https://tk0130.github.io/Open-914/#swaybar) · [Early support](https://tk0130.github.io/Open-914/#swaymount) · [Lower ball joint](https://tk0130.github.io/Open-914/#swayjoint) · [FreeCAD with pins](SwayComparison.FCStd) · [FreeCAD additions](RearSway.FCStd) · [STEP additions](RearSway.step)

**Image reference CAD for the optional 16 mm rear bar.** This is a loose assembly in a local coordinate frame. The 23 new parts cover nine catalog rows. The comparison includes two previously modeled [shock pins](#rear-suspension-hardware) rotated into the lower sockets. They account for the two extra viewer occurrences. The master car and its suspension positions remain unchanged.

[![Sections through the opposed ball studs, link sockets and early sway bar bracket](sway.png)](sway.png)

### 1974 configuration

The US [PET 502-00 illustration](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=244), [bar and link entries](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=245) and [mounting parts](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=246) identify the parts below. Dimensions are in mm. Check equipment on the individual car.

| Item | Catalog number | Qty | Evidence and detail |
|---|---|---:|---|
| 20 | 914 333 055 06 | 1 | PET gives Ø16. The [used original bar](https://www.aasesales.com/products/d8c-690929) shows a central offset, two straight bearing lands, swept returns and narrow forged tips. The model uses opposed integral ball ends. The [restored kit](https://914er-shop.info/en/stabiliser/stabilizer-rear-set-16mm) shows a different threaded connection. |
| 21 | 914 333 057 00 | 2 | [Prekom replacement](https://www.prekom-usa.com/product/porsche-914-sway-bar-shackle-rear/) with two eye rings, chamfers and flared joints at the stem. The GRV finish entry adds no second set. |
| 22 | 901 343 782 00 | 4 | [Socket photograph](https://www.aasesales.com/products/g1a-b52-28i-103331) and [replacement listing](https://www.ebay.com/p/192637936) suggest Ø26.8 outside and Ø19.5 inside. Treating these as lip and spherical pocket diameters is a hypothesis. The Ø22.4 waist and Ø14.5 throats need a physical section. |
| 23 | 914 333 565 01 | 2 shared | The same number appears at item 16. The comparison uses the previous two service pins and avoids duplicating the BOM quantity. |
| 24 | 901 333 793 01 | 2 | [16 mm rubber support](https://914rubber.com/16-mm-rear-sway-bar-bushing) with a flat backing face, split and two end flanges. The outer profile, slit position and 37 width are estimates. |
| 25 | 901 333 753 01 | 2 | The [formed bow](https://www.fvd.net/en-us/shop/rear-sway-bar-bracket-911-930-1965-77-90133375301~p244282) has curved tab ends and reverse bends into the saddle. The section uses 2 sheet, R14 inside and 30 width. The pair of Ø9 holes on 54 centers follows the approximate six-to-one pitch to hole diameter ratio in the restored kit. |
| 26, 27 | 900 075 087 03 and 900 027 015 03 | 4 each | PET M8 × 16 screws with actual right-hand helical cuts, and compressed B8 split rings. They share the [bearing hardware](#rear-bearing-carriers) section and head assumptions. Alternative suffixes and the second rubber option remain separate catalog entries. |
| 28, 29 | 914 501 259 10 and 914 501 532 71 | 2 each | [Early kit](https://914rubber.com/914ltd-early-rear-sway-bar-mount-bracket-set) and [914 Limited views](https://914ltd.com/product/porsche-914-original-style-rear-sway-bar-mounts/) show a joggled strap, captive nuts and a five-hole plate with a sloping end. The reproduction is strengthened. Its profiles guide the trial, including a 21 rise and approximate 3 and 1.5 stock thicknesses. The 1975-on mount is excluded. |

### Dimensions to verify

* [Silhouette measurements](sway-scale.json) use two independent views of the same bar. Scaling the central offset by the apparent Ø16 cross section gives 36.27 and 39.73. The trial uses 36. At the returns the apparent ball spans are about 840 and 819. Perspective, the slant of the legs and uncertain camera positions affect these values. The modeled legs end at Y ±400 and the ball centers project another 23 outward, giving a trial span of 846. Its numerical equality to the [Group 8 floor gauge](#rear-mount-study) is coincidental. These dimensions have different endpoints.
* The link eye ellipses in PR02006P imply roughly 90 center spacing if the eye OD is 28.6. Neither is a factory dimension. The trial bar is planar, the links are upright and the clamp centers are set 850 apart on the straight lands for inspection. Verify offset in Z, reach, ball coordinates, eye spacing, bracket pitch and angle on original parts before registration.
* The [reopened solid checks](sway-check.json) find 0.25 radial space at each Ø19 ball. The two sockets on each link open toward opposite studs in the assembly. The open throats are smaller than the balls. The centered geometry cannot establish insertion, retention, elastic preload, friction or usable angular movement.
* Both rubber blocks contact the bar, bow and stepped support in the model. Captive nuts use plain clearance envelopes. The bracket-to-reinforcement interval of 1 represents an unmeasured floor interface. No weld pattern, structural strength, hole placement on the car, alignment or travel is established.

### Regeneration and checks

Run [sway_scale.py](sway_scale.py) with the original [DSCN8575](https://www.aasesales.com/cdn/shop/files/DSCN8575_8889d297-c08b-415a-9f4c-c743dd22235c.jpg?v=1742935403) and [DSCN8578](https://www.aasesales.com/cdn/shop/files/DSCN8578.jpg?v=1742935420) images in order. After building the rear hardware, run [rear_sway.py](rear_sway.py) in FreeCAD Python, then `python cad/fitments/exchange.py RearSway` with OCP. The [adaptive check](sway-exchange.json) found a 0.00245 mm³ volume difference and less than 0.000002 mm maximum sampled boundary discrepancy between the native and exchanged bar. These are export checks only.

Run [sway_check.py](sway_check.py) in FreeCAD Python for the neutral pin fixture, actual screw lead checks in both formats and section data. See the [pairwise interference results](rearsway-fit.json). Render [sway_sheet.py](sway_sheet.py) with Pillow, then publish rearsway with [cooler_web.py](cooler_web.py) after rearhardware. The browser reuses the original pin meshes with rigid rotations.

## Rear suspension hardware

[Full bench in 3D](https://tk0130.github.io/Open-914/#rearhardware) · [Lower pin](https://tk0130.github.io/Open-914/#pinball) · [M18 nut and ring](https://tk0130.github.io/Open-914/#shocknut) · [Pivot fasteners](https://tk0130.github.io/Open-914/#pivotlocks) · [Locking nut](https://tk0130.github.io/Open-914/#pivotnut) · [FreeCAD](RearHardware.FCStd) · [STEP](RearHardware.step)

**Image reference CAD.** The bench contains 14 hardware items represented by 18 solids. Each of the four locking nuts has a separate insert for review. Both sides retain right-hand threads. The comparison leaves the vehicle, [mount study](#rear-mount-study) and suspension travel unchanged.

[![Longitudinal cut of the lower pin in the existing sleeve and enlarged sections of the threads and locking nut](hardware.png)](hardware.png)

### Catalog identity and scale

The US [PET 502-00 illustration](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=244) draws a plain pin at 16 and a ball at 23. The following [damper list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=245) and [stabilizer list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=246) both specify **914 333 565 01**. The model uses two ball-ended service parts. P246-03 cross-references the pair at P245-54. Original plain-head equipment and stabilizer applicability on a particular 1974 car need confirmation.

The [Prekom side view](https://prekom.si/product/porsche-914-sway-bar-bolt-rear/) supplies the profile. The [FVD oblique photo](https://www.fvd.net/en-us/shop/bushing-pin-914-91433356501~p237970) shows opposed flats on a round flange, a tapered neck, relief and a cropped ball. [Restoration Design](https://www.restoration-design.eu/914-rear-sway-bar-bolt.html) shows the same side view as Prekom and contributes no independent scale.

The [photo calculation](hardware-scale.json) measures a median 6.765 pixels per turn in the 800 × 533 image. Using the mating nut's 1.5 mm pitch, the projected tip-to-face length is 121.51 mm. Allowing the scale to vary with the journal silhouette gives 126.86 mm. The model uses 124 mm as a provisional intermediate length. The second calculation assumes a cylindrical journal. These estimates do not bound manufacturing tolerances. The thread ends near 20 and the full journal begins near 23. The assumed Ø18 journal gives an apparent Ø19 ball and Ø35 flange. The trial uses Ø19 and Ø34 with 27 across flats. Verify the 4 mm flange thickness, center drill, runout and neck against an original pin.

| Hardware | Evidence and comparison geometry in mm |
|---|---|
| 914 333 566 00 | Callout 17 shows a large washer at the pin. The Ø19 × Ø37 × 3 section and chamfers are provisional. |
| 900 027 018 01 | B18 ring from PET. [DIN 127 B comparison](https://eshop.boellhoff.de/out/media/pdf/DIN_127_B_Stahl_Federstahl_mz___en.pdf#page=1) gives width 5 and thickness 3.5. The free model is 7.5 high with 18.4 bore and 28.4 OD. |
| 900 078 007 02 | PET M18 × 1.5. [DIN 934 comparison](https://www.skdin.com/products/productid-0863FA00030) gives 27 across flats and 15 height. |
| 999 084 029 02 | [PET 501-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=242) calls for four M14 × 1.5 nuts. [Group 5](https://www.ifixit.com/Document/NQBvv3AFBOJrXwDD/Group-5-Rear-Axle.pdf) describes self-locking fasteners. The [DIN 985 study](https://docs.rs-online.com/4365/A700000011075154.pdf#page=1) uses 22 across flats, 14 total height and a 9.5 metal hex. The rolled lip and captive polymer insert are an illustrative locking mechanism. Original construction is unknown. |
| N 011 534 4 | Two [A15 pivot washers](https://www.delawareporscheparts.com/oem-parts/porsche-washer-n0115344). The [DIN 125 A comparison](https://www.pgb-europe.com/en-gb/9770/flat-washer-din-125a-m14-a2-15-28-25) supplies Ø15 × Ø28 × 2.5. The inner placement follows the [exploded view](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241) as a hypothesis. |

### Section checks and open dimensions

The [geometric checks](hardware-check.json) use the saved arm sleeves independently of their car position. The fixture brings the washer against the pin shoulder and the 84 mm sleeve against the washer. The Ø19.3 sleeve clears the journal by 0.65 radially. With a 3 washer, 3.5 ring section and 15 nut, **18.5 mm remains for the shock eye and tip projection combined**. This balance assumes a flat spring ring. The enlarged thread view uses a nut indexed 3.75 from the tip for a separate mesh test. No damper eye or compressed ring is in that view. Measure the sleeve length, pin reach, actual bushing width, washers and usable thread together before changing the arm.

The pivot nut sections reproduce the earlier 0.5 inner allowance and 2 mm outer deficit against the trial studs. The diameter profiles follow [metric thread references](https://amesweb.info/screws/metric-thread-chart.aspx) with modeled clearance. Thread fit, insert compression, strength and torque are unverified. No parts are approved for fabrication or suspension repair.

### Reproduce the checks

1. Run [hardware_scale.py](hardware_scale.py) on the original [PR98010P.jpg](https://prekom.si/wp-content/uploads/2021/11/PR98010P.jpg).
2. Use FreeCAD Python for [rear_hardware.py](rear_hardware.py) and [hardware_check.py](hardware_check.py) after building the arms and mount study. [Bench interferences](rearhardware-fit.json) are checked on reopened solids. The thread checks compare successive flank locations in FreeCAD and STEP and test one indexed M18 pair per side.
3. Run `python cad/fitments/exchange.py RearHardware` with OCP. Direct volume integration differed by 0.535 mm³ per pin. The [independent audit](hardware-exchange.json) checks trimmed boundaries and reduces the volume difference to 0.0053 mm³ or less. Run [hardware_sheet.py](hardware_sheet.py) with Pillow and publish rearhardware using [cooler_web.py](cooler_web.py).

## Koni dampers

[Matched set](https://tk0130.github.io/Open-914/#koni) · [Front inserts](https://tk0130.github.io/Open-914/#konifront) · [Rear dampers](https://tk0130.github.io/Open-914/#konirear) · [FreeCAD](Koni.FCStd) · [STEP](Koni.step) · [Generator](koni.py) · [Pair checks](koni-fit.json) · [Comparison lengths](koni-lengths.json)

**Image reference CAD.** US PET [402-00, position 4](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=226) and [502-00, position 1](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=245) list two PCG 341 903 50 front cartridges and two PCG 333 051 50 rear dampers, each calling for the other axle. The [service listing](https://www.parts-wise.com/914-porsche-parts/service-parts-914/) also identifies the replacement set. This bench study leaves the installed car unchanged. It makes no claim that these replacements were fitted in 1974.

| Assembly | Evidence | What the drawing assumes |
|---|---|---|
| Front | [Koni 8641-1077SPORT photo](https://www.koni-online.com/Porsche-914-stossdaempfer-SPORT-8641-1077SPORT) and [446–622 mm comparison lengths](https://www.autodoc24.fr/koni/8110419) | Pilot base to upper rod shoulder. 42 mm barrel, 22 mm rod, four gland recesses, three-lobe stop and two-flat adjuster. |
| Rear | [Porsche Classic PCG 333 051 50 photo and application](https://assets-v2.porsche.com/int/-/media/Project/PCOM/SharedSite/PorscheClassic/ORIGINALE/Editions---EN/originale-06-ww.pdf#page=37), [Koni 8241-1050SPORT photo](https://www.koni-online.com/Porsche-914-stossdaempfer-SPORT-8241-1050SPORT) and [335–545 mm comparison lengths](https://www.autodoc24.fr/car-parts/oem/91433305102) | Eye center to upper shoulder. 44 mm barrel, 14 mm rod, 18.2 mm sleeve bore and 15 mm groove spacing. The split ring occupies the middle of three grooves. |

The Sport lengths provide comparison strokes of 176 and 210 mm. Neither endpoint datum has been verified on a PCG unit. Diameters, seat height, hole pattern, finishes and internal recess depths are estimates. The restored model uses the dark Porsche replacement finish. The rear seat, adjusters and rubber parts are separate inspection solids. Mounting threads are plain envelopes. Oil, valving, pistons and installed loading are omitted.

The generator tests rod clearance against the barrel and guide at both endpoints, then checks all 30 solids at the displayed extended position after native and STEP export. Measure the two actual PCG units, attachment datums, compressed stop, eye sleeve and loaded spring seat before using the model for travel or fit.

## Brake circuit

[All lines](https://tk0130.github.io/Open-914/#brakecircuit) · [Regulator](https://tk0130.github.io/Open-914/#proportioning) · [Master outlet](https://tk0130.github.io/Open-914/#banjo) · [Front](https://tk0130.github.io/Open-914/#frontlines) · [Tunnel](https://tk0130.github.io/Open-914/#tunnelpipe) · [Rear](https://tk0130.github.io/Open-914/#rearlines) · [Coupling](https://tk0130.github.io/Open-914/#brakeunion) · [Hose end](https://tk0130.github.io/Open-914/#hoseend)

[FreeCAD](BrakeCircuit.FCStd) · [STEP](BrakeCircuit.step) · [98 solids](brakecircuit.json) · [Dimensions and contacts](brakecircuit-dimensions.json) · [Intersections](brakecircuit-fit.json) · [Bench sweep lengths](brakecircuit-lengths.json)

**Image reference CAD pending physical verification.** This bench assembly follows the [US PET 604-05 illustration and list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=263) for a 1974 four-cylinder car from chassis **47429 15752**. The project car's serial number is unknown. The earlier 065 00 valve uses a separate ring fitting and bolt, with different pipes. The two layouts must be reviewed separately. All four caliper ends are free. The placement, hose travel and pressure behaviour are unverified. Do not fabricate or service brake parts from this study.

![Sections through the master outlet, tunnel coupling and rear hose](brake-circuit-section.svg)

### Evidence and limits

* **Regulator and mount**. [PMB identifies the late valve](https://pmbperformance.com/products/porsche-914-late-brake-pressure-regulator-restoration-vin-47429-15751) as 914 355 065 01. PET 22/1 controls the port arrangement. The [overhauled 914 unit](https://www.sportwagen-eckert.com/product_info.php?info=p6283_no-22-brake-force-regulator-for-porsche-914-4--all-models--overhauled-in-exchange--deposit-416-50-incl--vat-.html&language=en) shows the dark spring housing, plated angle bracket, stepped body and hex end plug. Its listing covers multiple years. The flange pattern, 54 mm bracket pitch and adjuster are estimates from proportions, with PET A8 rings and M8 nuts. No chassis studs, valve internals, spring rate or pressure setting are claimed.
* **Front outlet**. The [695 351 534 00 bolt listing](https://www.autodoc.co.uk/car-parts/oem/69535153400) gives M10 × 1, 34 mm overall and lengths of 19 and 8 mm. The [cross-drilled bolt photo](https://www.aircooledshop.com/porsche/porsche-356-ersatzteile-zubehoer/Porsche-356-Banjo-bolt-for-brake-line--For-dual-circuit-master-cylinders--2-pieces-needed-per-car.html?language=en) and PET positions 1–4 inform the assembly. The axial and radial delivery paths, eye width and gasket thicknesses are inferred. One each of the 10 and 12 mm rings is shown here. The PET quantities also cover other connections. Blank 1972-on part numbers remain blank. The reused master is the 17.46 mm casting below.
* **Pipes**. [Porsche tube and flare discussion](https://forums.pelicanparts.com/porsche-911-technical-forum/654931-brake-line-flare.html) and [914 fitting data](https://www.mhteile.com/en/porsche-914-braking-system) support 4.75 mm OD, DIN F bubble ends and M10 × 1 unions. ATE 24.3516-0010.1 lists 16.7 mm overall, 5.2 mm bore and 11 mm across flats. Wall thickness of 0.70 mm, seat cones, nut shoulders and smooth thread envelopes are estimates. A reduced nose reaches the existing master seat. Eleven swept pipes have formed ends and independently selectable nuts. PET 6, 7, 12, 14, 16, 19/1, 29/1, 30/1 and [33](https://pmbperformance.com/products/33-rear-caliper-to-soft-line-porsche-914-914-6-pair) guide the bends. Left and right regulator outlet assignments and all bend stations still need checking. Sweep lengths exclude the formed ends and are unsuitable as cut lengths.
* **Tunnel**. [The brass elbow](https://www.rogerbrayrestoration.com/shop/angled-brake-line-connector/) informs the square body and two raised sockets. [Partworks](https://partworks.de/Brake-line-adapter-for-PORSCHE-356-BC-911-F-G-914-944-964-993-91435566100) and [ATE 03.3511-0800.1](https://www.intercars24.ee/products/a88040-brake-hose-element-03-3511-0800-1) give 24 mm overall, 14 mm across flats and a secondary 8.5 mm dimension interpreted here as the hex length. The [grommet photo](https://autoobsession.com/images/product/91435565100.jpg) shows the two grooves. The [sleeve bands](https://en.hoffmann-speedster.com/clamp-grommet-brake-line-356-911-914), PET 13 protection pieces and PET 31 split clip envelopes use estimated sections and locations. No attachment to the shell is assumed.
* **Hoses**. [Front 211 611 775 A](https://classicparts.eu/brake-hose-340mm-front-porsche-914-vw-beetle-transporter-t2) and [rear 211 611 775 B](https://www.volkswagen-classic-parts.com/catalog/en_global/part/211611775B) use 340 and 270 mm nominally, measured here between fitting faces along the path. VW also lists 275 mm under physical length. ATE cross-references [front](https://www.amcarparts.co.uk/ate/605486-brake-hose-ate-245224-02953-for-porsche-vw-oe-211611775a-4006633387392) and [rear](https://www.amcarparts.co.uk/ate/605217-brake-hose-ate-245224-02403-for-porsche-vw-oe-211611775b-4006633387378) give 295 and 240 mm. The measurement endpoints and possible aftermarket differences need resolving. The fixed 62 mm bend radius is a display pose. [Retaining spring photo](https://www.rogerbrayrestoration.com/shop/356-911-912-914-brake-hose-clip/) informs the open throat, turned edge and pressed legs. Clip thickness, crimp lands, inner construction and socket depths are inferred.

### How to check the model

Run `brake_circuit.py`, `brake_circuit_check.py` and `circuit_section.py` with FreeCAD Python, then publish `brakecircuit` with `cooler_web.py`. The generator reimports STEP and checks all bounding-box candidates on the reopened native solids. The independent audit checks axes through the bracket, seals, ports and clips, 48 contact distances, the bolt and coupling, and developed lengths recovered from the swept surfaces. These tests measure CAD consistency only.

For a physical check, record chassis range, bracket hole centres, the three port axes relative to the mounting face, both hose lengths with end faces identified, and tubing bend centres relative to the firewall and suspension tabs. Record steering and suspension positions with any clearance measurements.

## Brake hydraulics

[Complete bench assembly](https://tk0130.github.io/Open-914/#brakesupply) · [Cylinder](https://tk0130.github.io/Open-914/#brakemaster) · [Switch](https://tk0130.github.io/Open-914/#warningcontact) · [Pushrod](https://tk0130.github.io/Open-914/#pushrod) · [Reservoir](https://tk0130.github.io/Open-914/#brakejar) · [Strainer](https://tk0130.github.io/Open-914/#fillerbasket) · [Strap](https://tk0130.github.io/Open-914/#jarstrap) · [Lines](https://tk0130.github.io/Open-914/#brakefeed) · [Inlets](https://tk0130.github.io/Open-914/#inletseats)

[FreeCAD](BrakeHydraulics.FCStd) · [STEP](BrakeHydraulics.step) · [41 solids](brakehydraulics.json) · [Geometry checks](brakehydraulics-dimensions.json) · [Intersections](brakehydraulics-fit.json) · [STEP comparison](brakehydraulics-exchange.json)

**Image reference CAD pending physical verification.** The [US PET 604-00 drawing and list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=260) identify the 17.46 mm four-cylinder master with warning contact, 914 355 012 00. Position 23 changes to the single-pole 914 613 116 00 for 1974. The bench layout keeps the earlier switch, unswitched cylinder and 19.05 mm alternatives out of the assembly. It does not establish installed clearances or suitability for brake service.

![Longitudinal section of the brake cylinder, dual reservoir and inlet detail](hydraulic-section.svg)

### What controls the geometry

| Interface | Published dimensions and evidence | Estimated features |
|---|---|---|
| Master cylinder | [ATE hydraulic catalog, printed page 916, item 010039](https://www.ate-brakes.com/media/1795/ate_k23_h_hydraulische_teile_2016.pdf#page=918) shows 03.2117-1601.3, 17.46 mm bore, two M10 × 1 outlets and 44 / 136 mm on either side of the mounting plane. | Boss and port centers scaled from ATE's photograph. The flange pitch of 60 mm, drill depths, small feed passages and mounting reliefs need measurement. The bore is empty. |
| Feed seats | [6.5 / 14 / 17 mm rubber plugs](https://www.heritagepartscentre.com/eu/90135592900-brake-master-cylinder-plug-6-5-14mm.html) above [7.5 × 14 mm washers](https://old.stoddard.com/90135593600.html). | Washer thickness, retention bead, socket depth and compression. |
| Warning contact | [Single terminal application](https://914rubber.com/master-cylinder-warning-contact-single-pole-for-911s-912e-and-914) and [PET page 262](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=262) specify the switch family and 12.42 × 1.78 mm O-ring. | Terminal, plunger, insulator, retaining shoulder, seat and rubber hood. Seal shown free. |
| Pedal linkage | [PET 702-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=280), [95.2 mm pushrod](https://www.design911.co.uk/p/brake-piston-rod-master-cylinder-porsche-911-914-90142305704/) and [FVD photograph](https://www.fvd.net/en/shop/piston-rod-for-brake-pedal-911-68-77-930-turbo-75-77-912-914-90142305704~p312970). PET calls out the M10 nut. | Ball radius, steps, 1.5 mm trial pitch, stop disc, eye dimensions and insertion. No adjustment or pedal free-play specification. |
| Filler | [Replacement tank photo](https://www.design911.com/p/brake-master-cylinder-fluid-bottle-porsche-911-914-91135501313/) and [51 × 14 mm lid](https://partworks.de/Brake-fluid-reservoir-cap-for-PORSCHE-356-911-914-924-944-928-477611361). | Cavity, slope, baffle, seam, overflow spigot and neck. The scalloped cap uses the nominal diameter across its uncut lands. The strainer uses perforations to represent mesh. |
| Retainer | PET lists the strap, B4.2 spring nuts, A4.3 washers and 4.2 × 13 screws. The screws reuse the [catalog solids](../catalog/PanelScrews.FCStd). | Ear spacing, bends and body panel gap. The panel is omitted. |
| Gravity feed | PET gives two 50 mm hose pieces. [Blue hose](https://sierramadrecollection.com/products/porsche-brake-hose-braided-911-912-930-914-914-6-924-944-968-356-356a-356c-999-181-021-50), [9.5–12 mm clamps](https://sierramadrecollection.com/products/porsche-hose-clamp-9-5mm-12mm-999-512-055-02), [rear connecting line](https://partworks.de/Verbindungsleitung-HBZ-Ausgleichsbehaelter-fuer-PORSCHE-911-F-G-912-914-PCG35506300) and [45° sleeves](https://914rubber.com/angled-rubber-grommet) guide the interfaces. | The hose uses a 7.5 mm bore, 12.5 mm outside and 12 mm clamp seat. Route, handed assignment, tube stock, ferrules, clamp construction and bulkhead angles require confirmation. Catalog alternatives remain open. |

### Inspection and reproduction

The flange is at X = 0 with positive X toward the driver. The reservoir uses an estimated neck datum of (−190, −64, 545) mm to show the path in the catalog illustration. The two tubes have different bends, hollow bores, and separate beaded ends. Their developed lengths are consequences of this layout. Do not cut tubing from this model. Only the pushrod has a swept external thread. Other new threaded interfaces use nominal envelopes or the existing catalog geometry.

The [checks](hydraulic_check.py) reopen the two exports and compare every solid against the project limits of 0.1 mm³ volume difference and 0.001 mm centroid shift. They also inspect feed axes, open drillings, joint insertion and seating. The [fit report](brakehydraulics-fit.json) covers bounding-box candidates within this bench assembly. There is no piston travel, pressure, sealing, vehicle fit or functional test. In particular, the shared bellows at P269-04 does not complete the master cylinder repair kit.

After generating the catalog screws, run `cad/ga/brake_hydraulics.py`, `cad/ga/hydraulic_check.py` and `cad/ga/hydraulic_section.py` with FreeCAD Python. The [cylinder and rod](master_cylinder.py) and [reservoir](brake_reservoir.py) are built in the same file set. Use `publish('brakehydraulics')` in [cooler_web.py](cooler_web.py) to rebuild the browser payload.

## Rear brake installation

[Right rear corner](https://tk0130.github.io/Open-914/#brakefit) · [Left](https://tk0130.github.io/Open-914/#brakeleft) · [Wheel removed](https://tk0130.github.io/Open-914/#brakemodule) · [Parked car](https://tk0130.github.io/Open-914/#fittedcar) · [Both corners in FreeCAD](BrakeCorner.FCStd)

**Image reference CAD pending physical verification.** The revised wheel clears the rear caliper in this static installation. The [earlier recessed wheel](#rear-caliper-trial) still fails and remains available for comparison. Use the dedicated parked-car view to inspect the revised pair. The baseline car and the earlier comparison views retain their original parts.

![Section through the right rear pistons, parking shaft, adjusters, pads and crowned wheel](brake-section.svg)

### Wheel and disc

The [US PET wheel plate](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=251) and [wheel study](../fitments/README.md) identify the 5½J × 15 ET40 wheel, 914 361 016 00. The [mounted wheel photograph](https://forums.pelicanparts.com/uploads22/20131029_1241001383164904.jpg) and [loose wheel photograph](https://i.ebayimg.com/images/g/9z8AAOSwFHNlLdmc/s-l960.jpg) show the raised center, four reinforcing ribs and eight openings. The new section rises from the bolt land to a crown and returns to the vent band. The tooling radii, thickness and depth are estimates. The wheel center planes remain at ±691.5 mm and the mounting planes at ±731.5 mm. The barrel, bolt seats, 1,383 mm track, [282 × 9.5 mm rotor with 72.5 mm overall height](../discs/README.md), caliper ears, pad faces and piston positions retain their earlier datums.

| Right-hand axial probe | Radius from axle | Recessed center | Crowned center |
|---|---:|---:|---:|
| Outer casting | 129.7 mm | −11.20 mm | +16.64 mm |
| Outer piston | 135.0 mm | −3.00 mm | +23.16 mm |
| Adjuster cover | 119.7 mm | Absent | +6.02 mm |

These [axial readings](brakecorner-rays.json) cover 24 wheel angles at 15° increments. They do not establish minimum clearance. A separate [rotation check](brakecorner-sweep.json) tests a solid web with the cutouts filled and a second revolved envelope that bounds all four trimmed ribs against nearby brake parts on both sides. The [parked comparison](brakecorner-check.json) screens 1,990 occurrences and records 578 solid intersection tests. It checks new components against adjacent brake groups and the remaining vehicle using bounding boxes followed by solid intersections. It excludes superseded variants, the alternative pad and the straight cable layout. The pass limit is 0.001 mm³ of common volume. Existing vehicle-to-vehicle conflicts outside this comparison remain open.

### Inspect the operating parts

| Group | Geometry and checks |
|---|---|
| [Rear wheel](https://tk0130.github.io/Open-914/#steelrear) | [FreeCAD](RimTrial.FCStd) · [STEP](RimTrial.step) · [Exchange](rimtrial-exchange.json) |
| [Complete caliper](https://tk0130.github.io/Open-914/#newcal) · [Parking lever](https://tk0130.github.io/Open-914/#parkbrake) · [Adjusters](https://tk0130.github.io/Open-914/#adjusters) · [Bleeders](https://tk0130.github.io/Open-914/#bleeders) | [Controls in FreeCAD](BrakeControls.FCStd) · [Controls STEP](BrakeControls.step) · [Internal fits](brakecontrols-fit.json) · [Exchange](brakecontrols-exchange.json) |
| [Shield and carrier](https://tk0130.github.io/Open-914/#shields) | [FreeCAD](BrakeShields.FCStd) · [STEP](BrakeShields.step) · [Fits](brakeshields-fit.json) · [Exchange](brakeshields-exchange.json) |
| [Cabin lever](https://tk0130.github.io/Open-914/#handrelease) · [Pawl](https://tk0130.github.io/Open-914/#ratchet) · [Button](https://tk0130.github.io/Open-914/#pushbutton) | [FreeCAD](HandRelease.FCStd) · [STEP](HandRelease.step) · [Internal fits](handrelease-fit.json) · [Lever checks](handrelease-lever.json) |
| [Cables](https://tk0130.github.io/Open-914/#parkcables) · [Equalizer](https://tk0130.github.io/Open-914/#parkyoke) · [Front boots](https://tk0130.github.io/Open-914/#parkboots) · [Rear fork](https://tk0130.github.io/Open-914/#parkfork) | [Straight layout in FreeCAD](ParkingCables.FCStd) · [STEP](ParkingCables.step) · [Fits](parkingcables-fit.json) |

* **Operating mechanism.** The [Porsche brake plate and parts list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=257) and [PMB teardown photographs](https://pmbperformance.com/pages/diy-guide-rebuilding-your-porsche-914s-rear-brake-calipers) guide the shaft, seal, retainer, end closure, lever, stop, spring, cam flat and thrust button. The terminal fork straddles the 4.8 mm lever in a 5.4 mm slot. A nominal 6 mm grooved pin passes through the 6.2 mm holes. Orientation is provisional. The original caliper halves, pads and pins are shared where unchanged.
* **Adjusters.** The [late 10 mm screw](https://www.autoatlanta.com/collections/brakes-wheels/products/rear-caliper-large-10mm-outer-brake-adjuster-914-late-cars) and PMB guide inform the shaft, 4 mm socket, outer M8 stem and 13 mm locknut. Each piston has an insert, coil, pressure cup and clip. The offset inner pinion, access plug, [10 × 14 × 1 mm copper washer](https://shop.wm.de/de/artikel/dichtringe-kupfer-10-x-14-x-1-f-s-kp10-din-7603-100625331) and outer cover are separate. The estimated 20/12 tooth pair on 11 mm centers has [13 interference samples](brakecorner-gears.json) through one tooth pitch. The stopper kit shares the existing four pad-pin clips.
* **Bleeders.** [Late M7 × 1 application](https://pmbperformance.com/products/m7x1-bleeder-valves-for-late-porsche-914-73-76-quad-front-or-rear) gives two valves per rear caliper. The [dimensional comparator](https://partworks.de/Brake-caliper-bleed-screw-for-PORSCHE-911-F-G-930-914-944-924-928-90135297710) supplies the 7 mm wrench size, 16.5 mm reach and 33 mm overall trial length. The late four-cylinder rows have no printed number. The earlier comparator number is excluded. Cross drillings, cone seats, housing passages and rubber caps are visible in isolation.
* **Shields.** Porsche lists two 914 352 801 00 plates, two bars, six M8 × 10 screws and six B8 × 15 washers. The 1 mm section, 84° caliper opening, 146 mm outer radius, rolled edge, twelve drawn pockets and three fastening locations per side approximate the illustration. The bosses end outside the bearing throat. The initial webs extended into the stub axle, dowel and CV screws. The corrected model preserves the original bore.
* **Cabin release.** [PET 701-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=276) shows the late bent rod 3/1 with pawl 5, bolt 6, washer 10, spring 11 and ring 12. The new rod replaces the straight section in the dedicated lever view. Its hook passes through the pawl between the cheeks. The pawl uses the existing forward cheek hole. Seat spacing, spring turns, hook bend and tooth clearance remain estimates. The parked car retains its earlier cabin lever.
* **Cable linkage.** The [Porsche controls plate](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=276), [914Rubber kit](https://914rubber.com/parking-brake-cable-kit-for-914) and [PMB clevis set](https://pmbperformance.com/products/handbrake-cable-grooved-clevis-pin-and-clip-for-porsche-914-4-914-6) guide the equalizer, forward pull, two sheaths, ferrules, nuts, bellows, clevises and locks. [Gemo replacement lengths](https://www.mhteile.com/p/6400-bremsanlage-gemo-handbremsseil-set-links-rechts-passend-fuer-alle-porsche-914-914650010s) of approximately 910 mm left and 1,770 mm right are assumed to be pin spans for this layout. The 168 mm forward pull is estimated. PET alternatives at positions 23 and 35 remain separate. Only the rear forks, pins and locks appear on the installed levers. The layout reuses these parts for inspection.

**Physical checks still needed.** Measure the inner wheel face at the three probe radii, installed cap projection, disc offset, shield bolt pattern, lever clocking, cable reference lengths, bulkhead exits and spring anchors. The yoke pivots use concentric envelopes. One spring hook passes through the clip. The body-side anchor, cable route, clamp locations and preload remain unresolved. The CAD covers a static pose. It does not establish actuation, braking force, fluid sealing, thermal clearance, thread engagement, suspension travel or safe service fit.

### Reproduce the comparison

Run the generators in `cad/ga` with the project FreeCAD Python environment after generating the preceding rear brake and vehicle studies. Use `rim_trial.py`, `brake_shields.py`, `brake_controls.py`, `parking_cables.py` and `hand_release.py`. Run `cad/fitments/exchange.py` separately with each of `RimTrial`, `BrakeShields` and `BrakeControls` in the OCP environment. Refresh the registered service list with `node cad/ga/rear_car.cjs`. Run `brake_assembly.py`, `brake_corner.py`, `brake_rays.py` and `brake_section.py` with FreeCAD. The five new lowercase study names are registered in `cooler_web.py` for the browser export.

## Rear caliper trial

[Right caliper and pads](https://tk0130.github.io/Open-914/#rearcaliper) · [Left caliper](https://tk0130.github.io/Open-914/#calleft) · [Castings](https://tk0130.github.io/Open-914/#calbody) · [Piston and seals](https://tk0130.github.io/Open-914/#calpiston) · [Inside half](https://tk0130.github.io/Open-914/#calbore) · [Carrier and disc](https://tk0130.github.io/Open-914/#caldisc) · [Wheel interference](https://tk0130.github.io/Open-914/#calrim)

[FreeCAD](RearCalipers.FCStd) · [STEP](RearCalipers.step) · [24 solids](rearcalipers.json) · [Internal pairs](rearcalipers-fit.json) · [STEP comparison](rearcalipers-exchange.json) · [Vehicle checks](rearcalipers-check.json)

**Earlier comparison.** Both sides fail with the original wheel. See the [revised installation](#rear-brake-installation) for the crowned pressing. The outboard casting and piston overlap the center of the current steel wheel. The original interference view shows the rim translucent. The section below uses the intersection of the actual solids. No wheel, pad, disc or carrier dimensions were changed to clear the overlap.

![Right caliper, piston, pad, disc and wheel with overlapping material shaded red](caliper-section.svg)

### What the study includes

The [US PET 603-00 illustration](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=257) identifies the handed fixed calipers, four boots and four retaining rings. The calipers are partial assemblies. The viewer shows their PET numbers for internal parts without a separate callout on this plate. The prior [pad study](#rear-brake-hardware) supplies the 11 additional pieces visible at each corner. The caliper downloads contain only the 24 new solids.

| Reference | Evidence | Interpretation |
| --- | --- | --- |
| 914 352 423 00 left, 914 352 424 00 right | [PMB late 914-4 photographs](https://pmbperformance.com/products/late-914-rear-caliper-73-76) and [rebuild photographs and discussion](https://pmbperformance.com/pages/diy-guide-rebuilding-your-porsche-914s-rear-brake-calipers) | The two bridges straddle the disc. Separate halves have a tapered nose, split-face seal recesses, pin seats, a relieved pad opening and a transverse handbrake housing. Cast contours, transfer recesses, fixing holes and lever bore are estimates. The left housing is mirrored pending independent handed measurements. |
| Piston, under each parent | [Design911 replacement dimensions](https://www.design911.co.uk/p/brake-caliper-piston-size-33mm-diameter-x-30mm-height/) and [late replacement cup photograph](https://autobrakesolutions.com/products/porsche-914-rear-brake-caliper-piston-late-73-76) | Four 33 × 30 mm cups. The late listing confirms 33 mm diameter and a 10 mm adjuster application. Verify the 30 mm height on a late original. The closed stepped pad face, annular lands, groove and internal recesses follow the replacement photo. Their exact sections are unknown. The supplier cross-reference does not establish a separate PET piston number. |
| 901 352 937 10 and 914 352 926 00 | [ATE rear seal kit photograph](https://pmbperformance.com/products/ate-brake-caliper-seal-kit) | Each piston gets a boot with a turned lip, skirt and wire seat, a split retaining wire and a square bore seal. Each casting pair has two further transfer seals. Elastomer sections and installed shape are estimates. No pressure, motion or spring preload analysis. |

This **image reference CAD** does not model the handbrake shaft, lever, adjuster train, bleed screws, all fluid galleries, casting bolts or hydraulic threads. Machined openings are comparison envelopes. Do not use it for machining, brake service or ordering parts without checking the actual car.

### Static results

The two mounting axes coincide with the [carrier study](#rear-brake-hardware) at a 76.2 mm pitch from [PMB's 3-inch reference](https://pmbperformance.com/products/930-erx-brake-calipers-for-porsche-911-912-914-65-89). The mounting faces meet. Both piston faces on each side touch their respective backing plates. The 119.7 mm forward piston station is inferred from the lining. Registration uses the existing 282 × 9.5 mm disc and 15 mm pads.

| Parked right corner | Piston overlap with wheel | Outer casting overlap with wheel | Mount face separation |
| --- | ---: | ---: | ---: |
| Existing 72.5 mm disc study | 359 mm³ | 4,220 mm³ | 0 mm |
| Brake stack translated 7 mm inboard | 0 mm³ | 1,974 mm³ | 7 mm |

[Two axial probes on the right](rearcalipers-rays.json) show how far the modeled parts project beyond the inside wheel surface. At radius 129.7 mm, the outer nose reaches Y = 722.15 mm while the wheel starts at 710.95 mm, a difference of **11.20 mm**. At radius 135 mm, the piston reaches Y = 713.70 mm against 710.70 mm, a difference of **3.00 mm**. Both differences persist at all 24 wheel positions sampled every 15°. These are local axial differences across a thin wheel pressing. They do not give the volume of interference, a required offset, or minimum clearance over a continuous rotation. The [5½J × 15 ET40 wheel](../fitments/README.md) has a documented offset but the dish section is an estimate.

The 7 mm translation tests the difference between the two published [disc heights](../discs/README.md) with the wheel fixed. Only the outer piston and casting were retested against the wheel for that translation. It is not a second installed assembly. Results on the left agree at the precision shown.

Screening 24 new parts against 1,882 parked occurrences covers 45,168 candidate pairs. Bounding boxes and conservative envelope tests left 132 exact pair checks. The only four positive overlaps were the wheel contacts above, two per side. This is a static test of new parts only. The original car's outstanding checks remain separate.

To resolve the discrepancy, measure the inner wheel surface relative to its mounting face between radii 100 and 155 mm, the rotor working planes from that same face, and the caliper mounting face to the outer nose and adjuster. Record the wheel stamping and caliper version. Those measurements can distinguish a wheel profile error from a brake offset error.

Rebuild the pad and suspension studies first. Run [rear_calipers.py](rear_calipers.py) in FreeCAD Python, then `python cad/fitments/exchange.py RearCalipers` in the OCP environment. All four casting boundary comparisons and adaptive mass checks must pass. Publish `rearcalipers` with [cooler_web.py](cooler_web.py), refresh `node cad/ga/rear_car.cjs`, then run [caliper_check.py](caliper_check.py), [caliper_rays.py](caliper_rays.py) and [caliper_section.py](caliper_section.py) in FreeCAD Python.

## Rear brake hardware

[Right brake](https://tk0130.github.io/Open-914/#rearbrakes) · [Left brake](https://tk0130.github.io/Open-914/#padleft) · [Friction face](https://tk0130.github.io/Open-914/#padface) · [Pin and spring detail](https://tk0130.github.io/Open-914/#padpins) · [Compare openings](https://tk0130.github.io/Open-914/#padcompare) · [Right disc](https://tk0130.github.io/Open-914/#padright) · [Left disc](https://tk0130.github.io/Open-914/#paddisc) · [Vehicle trial](https://tk0130.github.io/Open-914/#brakecar)

[FreeCAD](RearBrakes.FCStd) · [STEP](RearBrakes.step) · [Part list](rearbrakes.json) · [Internal checks](rearbrakes-fit.json) · [Contact and vehicle checks](rearbrakes-check.json)

**Image reference CAD.** This is a 914-4 replacement study. The separate [caliper trial](#rear-caliper-trial) tests an estimated piston position and finds a wheel conflict. The parking brake mechanism remains open. The downloads contain 11 solids per side plus one comparison backing plate. The 1,882-piece vehicle trial uses the 22 fitted solids and the previous [rear suspension trial](#outer-mount-fit). The default car is unchanged. The positions and clearances below are CAD assumptions, unsuitable for brake service or manufacture.

![Sections of the grooved pad, backing, stepped pin and right rear disc](pad-section.svg)

### Evidence and limits

The [US PET 603-00 drawing and parts list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=257) establish the parts and quantities. [PMB's application notes](https://pmbperformance.com/pages/frequently-asked-questions-faqs) distinguish D30 on the four-cylinder car from D31 on the six and explain the unequal pin sizes and the original directional bevel. This study uses a replacement lining without that bevel.

| PET number | Qty on car | Geometry and source |
| --- | ---: | --- |
| 914 352 923 01 | 1 set | Four separate pairs of steel plates and linings. [Porterfield AP30](https://porterfield-brakes.com/product/ap30/) gives 55.7 × 53 × 15 mm in its [drawing](https://porterfield-brakes.com/wp-content/uploads/2022/01/302008_03_19_03_55_56.JPG). The 4.7 mm backing, 35.8 mm pin pitch, shoulder radii, lining crown and 2.6 mm groove are scaled or inferred. [Mecatechnic](https://www.mecatechnic.com/en-GB/p/rear-brake-pads-for-porsche-914-4_RS90033) lists a different 55.5 × 53.5 × 14.2 mm replacement. |
| 901 351 913 14 | 2 | Plain pin with a larger head and transverse hole. [PMB kit photographs](https://pmbperformance.com/products/new-pmb-rear-pad-hardware-kits-for-porsche-914-4-1970-76) show two regular pin types and two optional substitutes. Only the regular pair per side is represented. |
| 914 352 925 00 | 2 | Two wide lands and a reduced center span. Both pins use trial 80 mm overall length and 5.3 mm shanks. The stepped lands use 8 mm diameter against the 9 mm opening suggested by the PMB replacement example. The upper stepped pin follows [one owner’s observation](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/767613-some-stupid-questions-really-smart-guy-2.html). Confirm the number assignments and orientation on original calipers. |
| 311 615 269 | 2 | Two formed 0.5 mm leaves and a headed rivet per spring, estimated from the PMB kit close-up. The saddle touches both backings. The other leaf touches both pins. The study omits preload and elastic response. |
| 901 351 955 10 | 4 | Swept 1.2 mm wire through estimated 1.7 mm transverse bores, with the return leg curved around the pin. Shape inferred from the same kit. No retention test. |

The BOM links the individual pins and spring to their repeated positions P258-61 through P258-63 without adding a second set. Only P259-01 is covered for the safety clip. Other kit applications still need review.

### Fit checks

* The right rotor has friction planes at Y = 659 and 668.5 mm. The left is mirrored. This uses the [72.5 mm disc study](../discs/README.md) only. The pad foot is 100.4 mm forward of the axle with its center at axle height. This is a trial station relative to the existing carrier ears.
* All four linings have 0.20 mm model separation from the parked rotor. Translating the linings by 0.10 mm gives 0.10 mm separation. Translating each working face into contact places both lobes, totaling 1,839.67 mm² per pad, on the flat disc. The nearest backing-to-carrier distance is 1.62 mm. No wear, heat, runout or suspension motion is included.
* The equal-opening comparison plate uses two rounded 8 × 6.5 mm apertures estimated from the drawing. Substituting it into the outboard position gives 23.74 mm³ of interference with the modeled thick pin and none with the slim pin. The keyed study has 0.50 and 0.60 mm minimum gaps respectively. These results depend on estimated hole and pin sections.
* Reopened solids passed the internal checks. Screening 22 new occurrences against 1,860 existing occurrences gave 40,920 pairs. The 94 bounding-box candidates returned zero common solid volume. This check covers new-to-existing pairs only. The earlier vehicle study documents its own remaining conflicts.

Before moving the study into the default car, measure both caliper halves relative to the mounting pads, pin centerlines, installed direction, pad thickness and spring shape on an identified original 914-4 rear brake. Check the bearing carrier, disc offset and rim again with the caliper present.

Rebuild after the rear suspension study. Run [rear_pads.py](rear_pads.py) in FreeCAD Python, publish `rearbrakes` via [cooler_web.py](cooler_web.py), refresh `node cad/ga/rear_car.cjs`, then run [brake_check.py](brake_check.py) and [pad_section.py](pad_section.py) in FreeCAD Python.

## Outer mount fit

[Complete car with revised rear suspension](https://tk0130.github.io/Open-914/#rearcar) · [Rear module](https://tk0130.github.io/Open-914/#rearmodule) · [Right mount](https://tk0130.github.io/Open-914/#outerstack) · [Left mount](https://tk0130.github.io/Open-914/#outerleft) · [Pump clearance](https://tk0130.github.io/Open-914/#pumpclear)

[94-part FreeCAD assembly](RearModule.FCStd) · [17 mount solids](OuterMounts.FCStd) · [Mount STEP](OuterMounts.step) · [Crown ends](CrownEnds.FCStd) · [Crown STEP](CrownEnds.step)

**Image reference CAD.** The vehicle view substitutes 94 components for 16 earlier parts in the parked car, giving 1,860 visible occurrences. It combines the existing rails, pivot brackets, threaded ends, arms, bearing carriers, wheelhouse and rear structure studies with the 19 changed pieces. The default complete car remains available as the comparison. The native download covers the rear module. Do not use the trial as a drilling, welding or suspension repair specification.

![Right outer mount section showing the plate, carrier, camber shim and fully threaded bolt](outer-stack.svg)

### Why the fastener changed

[US PET 501-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241) gives six 900 074 192 01 screws, M10 × 55, and six N 015 375 1 washers. The [replacement kit](https://914rubber.com/914-trailing-arm-shim-hw-kit) shows split washers and the open shim pattern. [PP318IL](https://www.restoration-design.com/store/product/PP318IL) and [PP318IR](https://www.restoration-design.com/store/product/PP318IR) show three raised circular seats on a drawn tray. Neither the catalog nor those photos establishes the internal thread length.

The 2.2 mm seated washer, 3 mm plate, 6 mm carrier and example 3 mm shim give 14.2 mm from the underside of the head to the console. The [earlier DIN 931 comparison](#rear-alignment-hardware) has a nominal 29 mm plain grip. That shank would enter the Ø8.5 pilot by 14.8 mm. The [DIN 933 full-thread comparison](https://eshop.wuerth.de/-/009110%2055.sku/en/US/EUR/) retains 55 mm under the head, 17 across flats and a 6.4 mm head. Both sides use right-hand 1.5 mm pitch. The modeled tip projects **24.6 mm above the 16.2 mm boss**. Verify the actual bolt, thread start, any counterbore, washer, installed shim stack, upper cavity and plug location on a car. The plugs are excluded.

The forward carrier rib originally intercepted the rotating hex corners. Its estimated longitudinal offset from the pivot changes from 31 to 24 mm. The closest circular head sweep to the pivot tube is 1.06 mm. This measures the seated head. Socket access, installation path, strength and suspension travel remain open. [Native and STEP checks](outermounts-check.json) sample 130 opposing flanks at four angles and two radii per screw in each format. Approximately 0.04 mm axial flank clearance is a modeling allowance. [Independent STEP integration](outermounts-exchange.json) checks both tapped pads. The section drawing uses the construction solids before fusion, so the thin line through the boss is a construction boundary.

### Fit in the car

* The right inner console previously crossed the pump and first strap by 1,086.25 and 181.50 mm³. A rounded recess in the forward cheek leaves 9.39 mm to the pump, 6.08 mm to the band and 2.20 mm to its screw. Pump, pivot, mounting web and rail returns stay fixed. The relief follows the CAD envelopes and needs verification against the original pressing.
* The [initial 166,004 module-to-car comparisons](rear-car.json) produced two conflicts in 659 overlapping bounding boxes. The revised wheelhouse crowns crossed the rocker covers by 59.61 mm³ each. The 372 mm arch stays centred at Z150. Restoring its front edge to the earlier Z160 station leaves 2 mm to the modeled Z158 rocker tops. [Reopened crown checks](crownends-check.json) verify that the trims add no material and repeat the rocker, tire and rim tests. The original comparison report retains the two positive volumes for traceability.
* The [module audit](rear-module-fit.json) covers the parked rear assembly. The vehicle check uses the native unflexed driveline and the service assembly membership. The browser-only dash strip is excluded by its forward position. This comparison does not retest pairs wholly within the unchanged car, simulate a compressed suspension or certify original tolerances.

Rebuild the prior body, pivot, arm, wheel end and service studies first. Run [console_bolts.py](console_bolts.py), [console_check.py](console_check.py), [outer_section.py](outer_section.py) and [crown_ends.py](crown_ends.py) in FreeCAD Python. Run `python cad/fitments/exchange.py OuterMounts` with the OCP environment. Publish outermounts and crownends with [cooler_web.py](cooler_web.py). Run `node cad/ga/rear_car.cjs` at the root. Then run [rear_car.py](rear_car.py), `crown_ends.py assemble` and [rear_module_check.py](rear_module_check.py) in FreeCAD Python.

## Rear pivot fit

[Right arm](https://tk0130.github.io/Open-914/#axlepivots) · [Left arm](https://tk0130.github.io/Open-914/#axlepivotleft) · [Inner hardware](https://tk0130.github.io/Open-914/#axleinner) · [Outer hardware](https://tk0130.github.io/Open-914/#axleouter) · [Carrier and nut](https://tk0130.github.io/Open-914/#pivotthreads) · [52-part FreeCAD assembly](PivotAssembly.FCStd) · [14 hardware solids](AxlePivots.FCStd) · [Hardware STEP](AxlePivots.step)

**Image reference CAD.** This variant keeps the [rear mount study](#rear-mount-study), bearing centres, arms, hollow shaft, bushes and X/Z 1540/74 pivot fixed. It replaces the four 21 mm smooth stud envelopes with trial threaded ends, nuts, inserts and two washers. The complete car and earlier comparisons remain separate.

![Section through both pivot ends and the old tip stations](axle-pivots.svg)

| Right and left | Mount thickness | Washer | Nut | Previous projection | Trial projection |
|---|---:|---:|---:|---:|---:|
| Inner | 4 mm | 2.5 mm | 14 mm | +0.5 mm | +5.5 mm |
| Outer | 9 mm | — | 14 mm | −2 mm | +3 mm |

Projection includes the 1 mm chamfer. [US PET 501-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241) shows four 999 084 029 02 nuts and two N 011 534 4 washers. The drawing places item 8 at the end opposite the outer carrier. The inboard position remains a hypothesis. [Porsche Group 5](https://www.ifixit.com/Document/NQBvv3AFBOJrXwDD/Group-5-Rear-Axle.pdf) gives M14 × 1.5. The [914Rubber description](https://914rubber.com/solid-stainless-steel-trailing-arm-pivot-shaft-set) identifies the original hollow shaft with welded ends. An [owner describing removal](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/61413-rear-suspension-bushing-replacement.html) estimated about an inch of thread. The trial uses 26 mm from shoulder to tip including relief and chamfer. That is an envelope estimate. No factory end length or tolerance was found.

The [hardware comparison](#rear-suspension-hardware) supplies the 14 mm nut and 2.5 mm washer. The installed insert uses a Ø14.04 displaced bore in place of the free Ø13.36 bore. The simplified annulus omits material displacement into the thread roots. The study does not establish locking action, preload or strength. Measure both end projections, full thread length, original hardware, boss and bracket gauges on an unmodified arm before using this for fit decisions.

[Reopened fit results](axlepivots-check.json) cover 644 hardware-to-neighbor pairs, including the two wheels, tires and cabin splices. Exact common volumes are recorded for overlapping bounds and [within the hardware](axlepivots-fit.json). Every mounting face seats within 0.001 mm. Eight axial probes per nut sample 67 adjacent thread flanks at radii 6.45 and 6.88 mm over four angles. The roughly 0.05 mm axial gap is modeled clearance. It cannot establish an actual thread fit. The study covers a single pose.

After building Arms, Mounts and RearHardware, run [axle_pivots.py](axle_pivots.py), [axle_check.py](axle_check.py) and [axle_sections.py](axle_sections.py) in FreeCAD Python. Use [cooler_web.py](cooler_web.py) to publish the lighter browser meshes. Use the native solids for inspection.

## Rear mount study

[Right in 3D](https://tk0130.github.io/Open-914/#mountcheck) · [Left](https://tk0130.github.io/Open-914/#mountleft) · [Rails and seats](https://tk0130.github.io/Open-914/#mountpair) · [42-part FreeCAD comparison](MountComparison.FCStd) · [Eight body and shim variants in FreeCAD](Mounts.FCStd) · [STEP](Mounts.step)

**Image reference CAD. Installed geometry remains open.** This comparison holds both [arm studies](#trailing-arms) fixed and changes the body interfaces. The two arms and their brackets share the same image-derived dimensions. A clean fit against them cannot establish original tolerances. The master, [previous rail](https://tk0130.github.io/Open-914/#armrail) and [old consoles](https://tk0130.github.io/Open-914/#armfit) remain available for comparison.

[![Saved rail and arm section, pivot stud sections and candidate gauge hole](mounts.png)](mounts.png)

### Factory references and remaining measurements

The Porsche 914 Workshop Manual, [Group 8, sheet 18.1-3/1, dimension c](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=137) specifies **846 mm** between the floor form-bead center and bolt-head center. The manual uses an approximately 230 mm M10 gauge bolt in the rear outer attaching hole. Projection to the top of its head is **182 mm**. The floor locating recesses have front spacing 1184, rear spacing 1272 and cross diagonal 1760 mm (e, f, d). These check body registration. A single distance from the bead constrains the head to a sphere and leaves the pivot, pad orientation and rail section undetermined. The [December 1973 repair instructions](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=138) specify an alignment frame for damage at these mounts and identify the Celette MUF 5 / 5 R and ENS 153 adapters.

X increases aft, Y right, Z up, in mm. Trial C is the aft member of the two more outboard holes. Its seat is at (1570.21, ±684.82, 122), with a vertical test axis putting the head at Z −60. **Hole correspondence, axis direction and the floor bead are unverified.** The [original gauge](console-gauge.json) applies to the earlier console only. The [new report](mount-check.json) leaves the bead and residual empty. No point was back-solved to force an 846 result. See the [survey form](../../docs/survey.md#rear-mount-survey) for the missing measurements. Obtain a registered original shell survey or a dimensioned adapter drawing before setting alignment, travel or installed suspension positions.

### What changed in the comparison

| Region | Evidence and modeling decision | Result on each side |
|---|---|---|
| [Longitudinal](https://tk0130.github.io/Open-914/#mountprofile) | The rising underside in [PP331](https://www.restoration-design.com/store/product/PP331), the web in [PP351](https://www.restoration-design.com/store/product/PP351) and [repair photographs](https://zyyz.com/motorsport/project_914_03_02.htm) guide the form. The fitted lower surface starts rising near X 1490, reaches Z 141 at X 1610 and rejoins Z 250 at X 1900. Shorter beads keep their original upper ends. The upper skin, lateral section, forward joint and axle station stay fixed. | Each pressing previously intersected the rail by 1,572 mm³. Minimum 3D distances are now 15.93 mm to each pressing and 14.82 mm to the tube. The sill splice, engine support and both consoles still touch the rail. |
| [Inner boss](https://tk0130.github.io/Open-914/#mountboss) | [PP318](https://www.restoration-design.com/store/product/PP318) and the repair sequence show a shallow rim on a formed web. The trial replaces the 21 mm axial boss with a 4 mm land at absolute Y 416–420 and shortens the returns to the same wall. Bore Ø15.2 and X/Z 1540/74 remain estimates. | Stud exposure rises from zero to 17 mm. Shell gauge, reinforcing layers, the exact land and the pivot position require a section or scan. |
| [Outer console](https://tk0130.github.io/Open-914/#mountpad) | [PP318IL](https://www.restoration-design.com/store/product/PP318IL) and [PP318IR](https://www.restoration-design.com/store/product/PP318IR) show an asymmetric hollow stamping with three collars. The old pad was 25 mm below the example shim top. This tray places its three seats against a 3 mm [shim](#rear-alignment-hardware) on the carrier at Z 119. | All three Ø8.5 pilot axes match the saved plate pattern. Ø10 shank tools pass through plate, carrier and shim up to the seats. No threads, welds, nut seating or fastener strength validated. The two shims are examples of P242-23 and add no BOM quantity. |

The [photo check](mount-photo.json) uses the 350 × 350 left pad image and [914Rubber shim](https://914rubber.com/914-trailing-arm-shim-hw-kit). With the remote boss assigned to the toe fork A, the upper and lower near bosses are compared to pairs drawn from top fork B, large hole C and small hole D. Under weak perspective the smaller/larger singular value ratio of the planar mapping should resemble the apparent axis ratio of a circular shoulder, about 31/39 = 0.795. ABC gives 0.802, ABD 0.480 and ACD 0.699. Varying each picked coordinate by −2, 0 or +2 pixels gives overlapping ranges for ABC and ACD. Three points fully determine this mapping. This is a plausibility check with no independent scale. Both the carrier and console use ABC by construction.

**Original 21 mm envelopes.** See the [threaded pivot comparison](#rear-pivot-fit) for the revised fit. [Porsche Group 5](https://www.ifixit.com/Document/NQBvv3AFBOJrXwDD/Group-5-Rear-Axle.pdf) and [US PET 501-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241) distinguish the three M10 × 55 body screws per side from M14 × 1.5 pivot nuts. For comparison a [DIN 985 nut](https://docs.rs-online.com/4365/A700000011075154.pdf#page=1) is 14 mm high and a [15 × 28 washer](https://www.pgb-europe.com/en-gb/9770/flat-washer-din-125a-m14-a2-15-28-25) is 2.5 mm thick. The inner trial leaves only 0.5 mm beyond that example stack before chamfer and runout. The 9 mm outer cheek leaves 12 mm of stud, **2 mm short of the example nut alone**. Original locknut height, stud lengths, effective threads, washer placement and bracket thickness need direct measurement. This earlier study preserves the initial discrepancy.

### Reproduction

Build the prior body, arm and alignment studies first. Run [rear_jig.py](rear_jig.py) and [mount_check.py](mount_check.py) in FreeCAD Python. The [internal check](mounts-fit.json) and [external checks](mount-check.json) use reopened solids, bounding-box filtering and a 0.001 mm³ interference threshold. They cover the comparison parts and selected neighbors in one pose. The master has separate unresolved wheel and chassis conflicts. Run [mount_photo.py](mount_photo.py) with NumPy, [mount_sheet.py](mount_sheet.py) with Pillow and publish mounts with [cooler_web.py](cooler_web.py). The section plot uses different horizontal and vertical scales. The pivot details use equal scales. The seat sketch identifies the holes only.

## Trailing arms

[Right arm](https://tk0130.github.io/Open-914/#arms) · [Left arm](https://tk0130.github.io/Open-914/#armleft) · [Open the box](https://tk0130.github.io/Open-914/#armbox) · [Pivot](https://tk0130.github.io/Open-914/#armpivot) · [End plug and bushing](https://tk0130.github.io/Open-914/#armend) · [Outer bracket](https://tk0130.github.io/Open-914/#armbracket)

**Image reference CAD.** The [paired assembly](TrailingArms.FCStd) combines 34 new components with the existing 20 carrier and retainer parts. [FreeCAD](Arms.FCStd) and [STEP](Arms.step) contain the 34 additions. All dimensions below are in mm. The [console overlay](PivotComparison.FCStd) and [rail overlay](ArmRail.FCStd) deliberately preserve conflicts. Both sides are static studies outside the active vehicle assembly.

![Right pivot section and the outer bracket pattern overlaid on the current console](arms.png)

### Evidence for the model

* [US PET 501-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241) lists the arms with bearings as 914 331 057 03 left and 914 331 058 03 right. The component labels use the parent number. [Group 5 workshop data](https://www.ifixit.com/Document/NQBvv3AFBOJrXwDD/Group-5-Rear-Axle.pdf) specifies M14 × 1.5 pivot nuts, M10 × 55 body bolts and M18 × 1.5 lower damper nuts. The pivot ends show major-diameter envelopes and reliefs. The lower sleeve uses a trial 19.3 bore. The nuts and washers remain open.
* [Original arm photographs](https://www.ebay.com/itm/364911247744) show the seam, flared central barrel, scalloped brace, open axle throat, smaller pass-through, shock eye and folded line stays. The donor is identified as 1970–71. The mirrored stays, sheet gauge of 2.4, outer draws of radius 7, sleeve locations and gusset depth are estimates for review. The inner and outer skins close on the seam. The previous bearing carrier stays on its wheel datum, X 1940, Z 150. The 97 throat continues through the arm.
* [914Rubber describes the factory hollow shaft and welded ends](https://914rubber.com/solid-stainless-steel-trailing-arm-pivot-shaft-set). The model includes a hollow tube, separate shouldered end plugs and two bushings on each arm. [Elephant Racing installation photos](https://www.design911.co.uk/uploads/pdfs/2290002_Trailing-Arm-Rubber-Bushing-Instructions.pdf#page=3) show the flange orientation. [Bushing photos](https://914rubber.com/rear-trailing-arm-bushing-for-porsche-914) inform the bevel, lip and shoulder. Internal pilots, tube wall and elastomer section need measurement. Weld penetration, compressive fit and stiffness are unverified.
* The [Prekom comparison shaft](https://www.prekom-usa.com/wp-content/uploads/2021/11/PR98025P.jpg) is an aftermarket part. [Scale calculation](arm_scale.py) uses the dominant thread period in two end crops with the documented 1.5 pitch. The [two estimates](arm-scale.json) give 306–326 between shoulders and 26.3–28.1 across the journal. The 316 span and 28 journal are trial values. A nominal 14 crest checks at 12.92–13.79. Foreshortening, pixel resolution and the different part prevent a tolerance claim. The projected bushing body is about 38.3 at this scale. The trial uses 38 body, 52 flange and 28.24 bore.
* PET items 5 and 6 are the outer carriers 914 331 051 01 / 052 01 and clamping plates 914 331 515 01 / 516 01. The [exploded drawing](https://www.autoatlanta.com/pages/914-70-76-parts/501-00) supports a dropped pivot cheek, three slots and a stepped plate. [Installed carrier photographs](https://patrickmotorsports.com/products/sus914331052rtkwcbpms) show modified toe hardware. Only the general carrier form is used here. The three centres follow A, B and C of the [camber shim study](#rear-alignment-hardware). The pattern choice, slot direction, bracket depth and joggles require confirmation on original parts.

### What fits and what conflicts

[Console in 3D](https://tk0130.github.io/Open-914/#armfit) · [Rail in 3D](https://tk0130.github.io/Open-914/#armrail) · [Registration results](arms-registration.json) · [Internal checks](arms-fit.json)

The first box occupied absolute Y 548–620 and crossed the wheel and tire. The trial moves the box and brace 38 inboard to Y 510–582 at the side faces and lengthens the throat. This is a packaging assumption. At zero camber the revised outer pressing clears the wheel by 29.5 and the tire by 27.0. The brace clears the tire by 14.51. The CV outer race and cap each have 1.5 radial clearance to the sleeve. No common volume above 0.001 mm³ was found in the internal pairs or against the tested wheel-end parts and example shim.

| Comparison | CAD result and implication |
|---|---|
| Inner attachment | Axis X 1540, Z 74 shared by construction. The inboard shoulder sits at absolute Y 420. The trial 21 stud ends flush with the modeled boss, leaving no thread for the nut. Check boss depth and stud projection. |
| Outer pilot spacing | The widest slot centres are 85.90 apart. The largest console span is 58.14. A nominal 10 bolt can move at most 5 along and 1 across each 20 × 12 slot. Even allowing both centres to move by √26, at least **17.57** remains. No in-plane rotation or translation resolves that discrepancy on this three-hole hypothesis. |
| Vertical registration | With the 3 shim example the bracket stack reaches Z 122 against a Z 97 console land. The tube, bracket and pressure plate intersect the console. The required shim stack is unknown. |
| Longitudinal member | Each shell half overlaps the current rail by about 1,572 mm³ per side. The arm has no validated installed angle. The shock eye is a trial feature and has not been registered to a damper. |

**Measurements needed.** On an identified 1974 arm, record shoulder span and threaded projections, pivot-to-hub and pivot-to-shock-eye centres, and the perpendicular offset from the hub mounting face to the arm sides. On the body record the three M10 centres and their mounting plane relative to the inner pivot axis. Photograph the original bracket with the pressure plate and shim removed. These checks come before suspension travel or exhaust clearance work.

Run [arms.py](arms.py), [arm_check.py](arm_check.py) and [arm_case.py](arm_case.py) in FreeCAD Python after building the wheel ends, shims, registered body and master. Run [arm_sheet.py](arm_sheet.py) and `cooler_web.publish('arms')` in project Python. To reproduce the scale comparison, pass the original 800 × 533 PR98025P.jpg to [arm_scale.py](arm_scale.py).

## Rear bearing carriers

[Left end](https://tk0130.github.io/Open-914/#wheelends) · [Right end](https://tk0130.github.io/Open-914/#endright) · [Retainer](https://tk0130.github.io/Open-914/#endplate) · [Screw and ring](https://tk0130.github.io/Open-914/#endbolt) · [Hub assembly](https://tk0130.github.io/Open-914/#endstack) · [With disc](https://tk0130.github.io/Open-914/#enddisc)

**Image reference CAD.** [FreeCAD](WheelEnds.FCStd) and [STEP](WheelEnds.step) contain 20 solids. The [assembled left corner](RearCorner.FCStd) includes the existing hub, stub axle, double-row bearing and 72.5 mm rotor. These are upright static comparisons at the existing wheel datum. The [trailing arm study](#trailing-arms) includes the arm box, pivot tube and outer pivot bracket. Toe adjustment remains open. Keep these studies separate from the installed master until the suspension datums can be checked.

![Section through the right wheel end, showing the outer-ring shoulder, retainer and threaded fastening](wheelends.png)

### Catalog and dimensions

The [US PET illustration and list](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241) and [501-00 cross-check](https://www.autoatlanta.com/pages/914-70-76-parts/501-00) identify the parts. Dimensions below are in mm.

| Item | Porsche number | Evidence and limits |
|---|---|---|
| 1 | 914 331 057 03 L / 058 03 R | Partial wishbones. The [stripped 1970–71 arm](https://www.ebay.com/itm/364911247744) shows the sleeve, four projecting bosses and relieved brake ears. That earlier part only supports a shape comparison. The [replacement bearing](https://www.mecatechnic.com/en-GB/p/rear-wheel-bearing-for-porsche-914_RS90515) sets the 42 × 75 × 37 envelope. [PMB](https://pmbperformance.com/products/930-erx-brake-calipers-for-porsche-911-912-914-65-89) gives 3 inches (76.2) between rear caliper bolts. The 12.8 clearance holes use the M12 fastener on PET 603-00, row P258-17, as a guide. The 92 offset ahead of the axle, 12 ear thickness, shoulder depths, web contour, bore relief and cast transitions are provisional. |
| 11 | 914 331 213 00 | Two pressed housings. [Three views of an original retainer](https://www.ebay.co.uk/itm/364922266276) inform the curved perimeter, central return and rim. Model choices include a 98 maximum span, 62 aperture, four 9 holes, 2 sheet, 8.2 overall height and 6.5 central return. Gauge, installed orientation and radii need confirmation. |
| 12 | 900 075 078 03 | Eight M8 × 15 screws. [Hex-head comparison](https://lz-engineering.com/engineering-center/iso-4017/) for 13 across flats and 5.3 head height. [Metric thread profile](https://chipatlas.net/drawings-and-tolerances/iso-metric-threads/) for a 1.25 lead with rounded root and an end chamfer. Blind receiver holes show the thread envelope at 8.06 with an entry bevel and drill point. No female thread, strength class or engagement claim. |
| 13 | 900 027 015 03 | Eight [B8 spring rings](https://www.mavment.com/en/washers-spare-parts-porsche-356/2359-spring-ring-b-8-90002701503.html). The [comparison table](https://www.tme.eu/Document/69f44140e7a46d9df29a67012be0b475/BN585.pdf#page=1) informs the 8.3 bore, 14.5 outside and 2 section. The split and compressed state are assumptions. Both -03 selections are provisional. The alternative -02 lines remain open. |

### Scale and fit checks

[Photo picks and calculation](bearing_photo.py) · [Scale results](bearing-photo.json) · [Internal intersections](wheelends-fit.json) · [Wheel-end checks](bearing-check.json)

The four fixing centres define a square in each photograph. Rectifying each plane separately and fitting the known 75 bearing OD gives a 65.37 pitch estimate. The independent inner edge comes out at 42.95 against 42 nominal. That difference and about 0.66 radial RMS at the outer ring show why this is unsuitable as a machining template. The second photo suggests a 61.91 aperture and 8.69 fixing hole. The raised aperture lies above the plane of the screw holes, so the projection also includes parallax. The CAD uses 65 square pitch on both sides.

At X 1940 and Z 150 the outer ring spans absolute Y 661.25 to 698.25. The [face intersections](bearing-lands.json) on each side give a continuous 3.5 wide annulus at the shoulder (768.6 mm²) and a 2.4 wide annulus under the retainer (535.3 mm²). These areas describe geometric contact only. The closest modeled gap to the stub is 1.14. The plate clears the outboard seal by 1.08 and the hub by 3.38. The first screw clears the hub by 5.62. The 72.5 and 79.5 rotor options leave 9 and 2 respectively at the carrier. Neither value establishes which disc belongs on a particular car. The mounting pad location is inferred and the caliper is absent.

The internal check uses the actual 20 solids. The external check compares the new parts with the bearing, half-shaft joint, hub, stub, wheel, tire, fasteners and both rotor alternatives. It uses enclosing cylinders for screw interference against those external parts. Distances use the original BReps. The screw witness line at radius 3.6 confirms 1.25 pitch through the full turns after STEP import. There is no bearing press fit, fastener preload, motion or service clearance validation.

**For review**, measure both hole pitches and the diagonal on a 1974 arm, then measure from the bearing abutment to the retainer face and caliper mounting face. Include the arm casting identification and a square-on photograph with a scale at the machined face. A side-on photo of the removed plate with its gauge and both return heights would resolve the draw depth.

Rebuild with [bearing_photo.py](bearing_photo.py) in project Python, then [bearing_seats.py](bearing_seats.py), [bearing_check.py](bearing_check.py), [bearing_lands.py](bearing_lands.py) and [bearing_corner.py](bearing_corner.py) in FreeCAD Python. Run [bearing_sheet.py](bearing_sheet.py) and `cooler_web.publish('wheelends')` in project Python from this directory.

## Rear alignment hardware

[Kit in 3D](https://tk0130.github.io/Open-914/#shimkit) · [Shims](https://tk0130.github.io/Open-914/#camshims) · [Bolt and washer](https://tk0130.github.io/Open-914/#cambolt) · [Stopper](https://tk0130.github.io/Open-914/#camplug) · [FreeCAD](ShimKit.FCStd) · [STEP](ShimKit.step)

**Image reference CAD.** This bench study covers six previously unmodeled lines on [US PET plate 501-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=241). The 21 solids represent six sets of hardware plus one sample of each available shim thickness. The two rows of screws correspond to opposite sides of the car. Their display positions carry no chassis coordinates. The [factory explanation of rear alignment](https://bowlsby.net/914/Classic/zMan_1970-71_ServiceInformation.pdf#page=94) places shims between the outer bearing and the chassis. The required stack varies with the vehicle.

![Plate cutting profile, longitudinal bolt section and related hardware](shimkit.png)

| PET item | Part number | What the model represents |
|---|---|---|
| 2 | 900 074 192 01 | Six M10 × 55 hex bolts. The [DIN 931 comparison part](https://eshop.wuerth.de/Hexagon-bolt-with-shank-DIN-931-steel-88-plain-SCR-HEX-DIN931-88-WS17-M10X55/005110%2055.sku/en/US/EUR/) provides 17 across flats, 6.4 head height and a nominal 26 mm threaded end. The model uses a [coarse 1.5 mm pitch](https://chipatlas.net/drawings-and-tolerances/iso-metric-threads/), 60° flanks, rounded roots and a chamfered end. The lead termination, under-head fillet, finish and original fastener class are unverified. |
| 3 | N 015 375 1 | Six M10 lock washers. The [replacement kit](https://914rubber.com/914-trailing-arm-shim-hw-kit) shows split washers. A [DIN 127 comparison table](https://www.wasi.de/fileadmin/wasi/pdf/Kataloge/Kataloge/WASI_NORM-Katalog_2105_DE.pdf#page=47) informs the 3.5 × 2.2 section and 4.4 free height. The trial bore is 10.3. Gap angle and edge rounds are estimates. |
| 4 | PCG 331 520 00 | Six plugs. The [parts diagram](https://www.autoatlanta.com/pages/914-70-76-parts/501-00) and kit photograph support the count and visible cap. A roughly 14.6 mm lip follows the image. The reverse cavity, taper and retention bead are illustrative. |
| 9 | 914 331 533 03 / 04 / 05 | [PMB photos and thickness mapping](https://pmbperformance.com/products/camber-shims) agree with the 2, 3 and 4 mm PET options. The two forked ends, two unequal bores, elbow radius and long opening follow the [914Rubber kit photo](https://zmedia.zoeysite.com/zcom-media/sites/a0iE000000GY4ZFIA1/media/catalog/product/9/1/914tashwk_2.jpg). The vendor's additional 5 mm option has no matching line here. |

**Pattern check.** The [measured feature table](shim-check.json) stores the picks from the uppermost plate in the 1500 × 1500 vendor photograph. The lower round hole is the origin. The lower edge slope is about 0.02, and the adjacent nominal M10 shank is about 60 pixels across. The trial scale of 6.05 pixels/mm gives a blank about 106 × 89 mm. Length along the photographed 55 mm screw suggests a different scale, about 6.3 pixels/mm. Perspective, lighting and possible differences between the replacement and original parts limit this trace. Only the stock thicknesses have catalog support.

The [earlier console](https://tk0130.github.io/Open-914/#consolefit) has a three-pilot triangle with sides 26, 52 and 58.14 mm. Comparing sorted side lengths against every triple of A–D in the drawing gives a smallest worst-side difference of 13.62 mm. That comparison uses the two open slot roots and the two round centers. It excludes travel along the open slots and the long window. It cannot establish whether the parts assemble. The console and its [factory gauge](ConsoleGauge.FCStd) remain unchanged.

**Useful measurements** include a flat scan with a ruler, identification of which three openings take the bolts, distances between the threaded bosses, and a side view of the stopper with dimensions. Please include the side and model year in a [measurement report](https://github.com/TK0130/Open-914/issues/new).

**Rebuild and checks.** Run [shim_kit.py](shim_kit.py) and [shim_check.py](shim_check.py) in FreeCAD Python. Then run [shim_plate.py](shim_plate.py) and `cooler_web.publish('shimkit')` from this directory in the project Python environment. The [intersection report](shimkit-fit.json) covers the six bolt and washer pairs in their free state. The saved bolt and STEP reimport both show 1.50 mm pitch on a line at radius 4.52 through the threaded end. The contour and thickness checks use the native solids. There is no installed suspension or load case.

## Body registration

[Inspect the revised exterior](https://tk0130.github.io/Open-914/#corrected) · [286-part FreeCAD assembly](BodyFit.FCStd) · [Pillars and doors](https://tk0130.github.io/Open-914/#doorstations) · [Measured stations](body-fit.json)

**Provisional geometry.** The 1974 guard length and two pillar measurements agree with published dimensions. The front and rear split, absolute door location and suspension pivot are estimates. This separate exterior and rear structure study keeps both axle centers fixed. The complete car, drive and cabin files remain available at their earlier positions. Substituting these parts into those assemblies without reconciling the adjoining panels will create mismatches.

![Side elevation projected from the revised parts with overhangs and fixed-hub clearance readings](body-fit.png)

### What controls the fit

| Check in mm | Reference | Reopened study |
|---|---|---|
| Guard to guard | [1974 owner's manual](https://p914.org/p914_dim_74.htm) and [US technical data, p. 4](https://xr793.com/wp-content/uploads/2020/07/1974-Porsche-914-V2.pdf#page=4) give 4095 overall and 2450 wheelbase | X −1337 to +2758. The original guards spanned 4395.87. |
| Axles and tracks | [Factory technical table](https://www.thesamba.com/vw/archives/lit/1974_75_914_tech_german/1974_75%20914%20Technical%20German.pdf#page=3) gives 1343 front and 1383 rear on 5½J rims | Wheel centers retained at (−510, ±671.5, 150) and (1940, ±691.5, 150). X increases aft. |
| Door opening h | [Group 8 body dimensions](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=130) and [Auer, h and i](https://www.auer-automobile.de/914-service-und-information/karosseriema%C3%9Fe/) specify 1039 ±1 between the switch bulge and lock-plate recess | X 4.4 to 1043.4 on both sides, probed at absolute Y 710 and Z 386. The formed switch land follows the existing recess depth. Its diameter and draw are estimates. |
| Hinge pillars i | 1503 transversely between corresponding bores | Both levels at Y ±751.5, measured on cylindrical surfaces. The study retains the existing hole sizes and vertical pitch. |

**How the split was chosen.** The [raw projections](body-stations.json) use the manual side elevation and the [US brochure photograph](https://xr793.com/wp-content/uploads/2020/07/1974-Porsche-914-V2.pdf#page=1). Their unconstrained lengths differ from the printed value by +81 and −127 mm. Their estimates of front minus rear overhang are +39 and −21 mm. Giving those differences equal weight and imposing a sum of 1645 gives 827 front and 818 rear, rounded to whole millimetres. The guard shifts are +103.87 and −197 respectively. The projection spread rules out a tolerance claim.

**Door placement.** Fit the two lower skin corners in both images with the existing 1031 mm pressing. The four leading-edge estimates are −5.17, −26.52, +8.27 and −1.90 mm. Rounding their mean to a 20 mm station gives X 0. The door and glass package moves forward 104 mm. The revised wing and quarter edges are at X −4 and 1035. The 4 mm shut lines are modelling allowances. See [hinge pillar repair photographs](https://zyyz.com/motorsport/project_914_03_04.htm).

**Surfaces.** [Skins.step](Skins.step) contains the hinge posts, four flanks and both outer lid skins. The [station generator](stations_fit.py) moves the interpolation nets, retains the traced wheel lips and lamp lands, and reopens the lamp cuts. The front and rear lids are external lofts only. The grids, hems and luggage openings need separate registration. In particular, the front outer skin now spans about 867 mm in X. Group 8 dimension d measures 1074 from the cowl edge to the inner seal-bed flange. Those reference edges still need locating. The rear floor and tail flange check q (778), continuous gutter width r (1359) and diagonal s (1588) also remain open. The earlier width and height discrepancies remain. Do not use a skin bounding box as a substitute for any of these checks.

### Rear structure and console gauge

[Wheelhouse](https://tk0130.github.io/Open-914/#archfit) · [Console](https://tk0130.github.io/Open-914/#consolefit) · [Arches.step](Arches.step) · [Returns.step](Returns.step) · [Factory gauge reference](ConsoleGauge.FCStd)

* The [PP331](https://www.restoration-design.com/store/product/PP331) and [PP351](https://www.restoration-design.com/store/product/PP351) repair sections and [shell repair photographs](https://zyyz.com/motorsport/project_914_03_02.htm) inform the rail and inner wing construction. Both 372 mm beaded crowns and their cheek openings now share wheel X 1940, Z 150. The engine and luggage panels use 344 mm lower reliefs with shortened draws. The rail keeps its console land at absolute Y 608, then tapers to 598 across the wheel. Both open aft ends follow the rear guard correction. The shock pocket narrows at the foot while retaining the Ø30 upper opening, upper seat and mount contact. The two profile radii and the amount of relief are trial choices.
* The [outer console photo](https://www.restoration-design.com/store/product/PP318) informs the folded bracket and three raised bosses. The model retains Ø8.5 pilot holes for nominal M10 hardware and the Ø15.2 inner pivot bore. The fore/aft and lateral pilot pitches of 52 and 26 are estimates. Both consoles move together from X 1616 to 1540. The controlling inequality is X + 62 + 8 ≤ 1940 − 323, rounded down to a 10 mm station. The terms are the bracket reach, a trial margin and the radius of a [representative 165 SR15 tire](https://www.longstonetyres.co.uk/classic-car-tyres/peugeot/403/165sr15-michelin-xzx.html). This locates the bracket for static packaging only. There is no surveyed pivot axis or installed arm angle.
* [Group 8, sheet 18.1-3/1, dimension c](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=137) measures 846 from the form bead to the center of a test bolt head. The [gauge](console_gauge.py) selects the rear outboard pilot from the actual cylinders, finds the seat by two section cuts and projects the M10 axis 182 mm downwards. The resulting head centers are (1566, ±680.1, −85). The wires represent inspection datums. The bead coordinates and [residuals](console-gauge.json) remain blank. To compare a surveyed bead in the same frame run `console_gauge.py R X Y Z` with numeric coordinates using FreeCAD Python. Repeat on the other side with `L`. The 846 mm length alone cannot establish the console position.

### Static clearance checks

[Wheel and structure](https://tk0130.github.io/Open-914/#revisedwheel) · [Rail probe](https://tk0130.github.io/Open-914/#newrail) · [Earlier interference](https://tk0130.github.io/Open-914/#wheelcheck)

The [Group 5 tables](https://www.ifixit.com/Document/NQBvv3AFBOJrXwDD/Group-5-Rear-Axle.pdf) for 1973 and 1975 agree on −30′ ±20′ rear camber. Each test rotates the wheel about its own center with zero toe. The [full solid checks](static-wheels.json) include both rear rims and tires against 16 nearby parts per side, including the cabin study luggage floor, battery support and tray as additional context. At each setting 30 of 64 possible pairs require an exact intersection after the bounding-box test. All 120 candidate pairs across four settings had zero reported common volume.

| Camber | Old section gap | New section gap |
|---|---:|---:|
| 0 | 1.00 | 11.00 |
| −10′ | 0.27 | 10.27 |
| −30′ | −1.18 | 8.82 |
| −50′ | −2.65 | 7.35 |

These are lateral readings at X 1940 and Z 400 on the right side. They do not establish minimum clearance elsewhere, under suspension movement, tire deflection, toe or load. See [mount and rail measurements](returns-joints.json), [selected right-side seams and lamps](body-contacts.json) and the [rigid placement list](body-pose.json). Separate internal pair reports cover the [arches](arches-fit.json), [rear structure](returns-fit.json) and [outer panels](skins-fit.json). The 286-part assembly has no blanket interference certification. Exhaust routing and installed suspension travel remain on hold.

**Rebuild.** With the master and cabin inputs in place, run `returns_fit.py`, `arches_fit.py`, `stations_fit.py`, `body_fit.py`, `console_gauge.py`, `body_contacts.py`, `returns_check.py` and `static_wheels.py` with FreeCAD Python. Run `skin_mass.py` with the same OCP environment as the [rear body](../rear/README.md). Compare [adaptive STEP integration and edge samples](skins-exchange.json) after conventional quadrature flagged the four flanks. Run `body_review.py` and `cooler_web.py` with the project Python runtime. These comparisons test file fidelity.

## Rear wheel validation

The following results apply to the earlier cabin and body combination. See [Body registration](#body-registration) for the revised study.

[Rear tire interference](https://tk0130.github.io/Open-914/#wheelcheck) · [Rail gap](https://tk0130.github.io/Open-914/#railcheck) · [FreeCAD interference assembly](RearWheelCheck.FCStd) · [Wheel audit](wheel-audit.json) · [Section probes](rear-sections.json) · [Body stations](body-stations.json)

**The registered rear wheel does not clear the surrounding model.** The prior 1 mm result describes only an upright tire beside the revised rail. The wider check finds four other conflicts per side even with the wheels upright. At the reference camber of −30′ (−0.5°), the tire also crosses each rail. The [previous 64-pair comparison](#cabin-registration) covered different pairs and a different pose.

### Body to axle measurements

![Side projection from the exterior CAD with axle stations and two independent image traces](body-stations.png)

The [1974 owner's manual diagram](https://p914.org/p914_dim_74.htm) and the [1974 US brochure, p. 4](https://xr793.com/wp-content/uploads/2020/07/1974-Porsche-914-V2.pdf#page=4) establish the overall dimensions. The manual also gives the axle spacing and tracks on 5½ J rims. Distances are in mm. The CAD coordinate system uses X aft, Y right and Z up.

| Check | Published | CAD | Assessment |
|---|---:|---:|---|
| Wheelbase | 2450 | 2450 | Wheel centers at X −510 and +1940. This validates their separation only. |
| Front and rear track | 1343 / 1383 | 1343 / 1383 | Upright wheel midplanes. The ET40 rear wheel face is at absolute Y 731.5. |
| Overall length | 4095 | 4395.87 | **300.87 too long** across guards B03 and B07. Even the two bumper faces span 4209.61. |
| Combined overhang | 1645 derived | 1945.87 | CAD front 930.87 and rear 1015.00. The absolute split needs a body fixture reference. |
| Overall width | 1650 | 1658.48 at rear quarter skins alone | A section already exceeds the overall width. The skins remain provisional. |
| Empty height | 1230 | 1274.5 using a 323 radius | Conditional estimate from roof Z 1101.5 and hub Z 150. The loaded tire radius and hub-to-floor height remain unknown. |

[Trace calculation](body_stations.py) uses the 724 × 500 manual illustration and a separate [US brochure cover photograph](https://xr793.com/wp-content/uploads/2020/07/1974-Porsche-914-V2.pdf#page=1) rendered at 1800 × 1272. For each, X = −510 + 2450 × (column − front wheel column) / (rear wheel column − front wheel column). The photograph faces the opposite way. No length correction was applied. Their projected lengths differ from the printed length by +81 and −127. Both place the lower door corners roughly 100 mm ahead of the CAD. Perspective, scale and drawn edges prevent a precise adjustment. Keep the axle, door, guards and rear hard points fixed until measured. The upper mount is currently 135 aft of the axle and the inboard arm pivot 324 forward. Neither offset is confirmed.

### Rear tire and wheel

![Right rear wheel and longitudinal sections with camber sensitivity](wheel-section.png)

The [Porsche workshop manual, Group 5](https://www.ifixit.com/Document/NQBvv3AFBOJrXwDD/Group-5-Rear-Axle.pdf) gives −30′ ±20′ at curb weight and 0° to 15′ toe-in per wheel in the 1973 and 1975 tables. Those adjacent years agree. We use them as an alignment reference for 1974. We did not apply the 1975 full-load track or wheelbase. The [wheel study](../fitments/README.md#wheels-and-brakes) uses a representative 165 × 646 casing. Check the particular tire, rim and mounted width.

The viewer rotates the right wheel around its fixed center, with zero toe. FreeCAD opens the seven comparison solids at −30′ and ten upper mounting parts. The wheel view STEP link supplies the standalone wheel set. The camber control samples a line at X 1940 and Z 400. The right rail outer skin lies at Y 608. A negative difference means the inside tire surface is inboard of the rail face. The readout comes from the native CAD. The screen mesh is for inspection.

| Camber | Signed gap at probe | Additional result |
|---|---:|---|
| 0° | +1.00 | Upright comparison |
| −10′ | +0.27 | Probe only |
| −30′ | −1.18 | Rail penetration on both sides |
| −50′ | −2.65 | Probe only |

The [solid check](wheel_audit.py) tests each rim and tire against the revised longitudinal, consoles, shelves, tower, closing panels, luggage floor, battery stand and tray, rear wheelhouses, quarter and rocker. It retains the cabin trial and excludes superseded rails. At 0° and −30′ there are 32 candidate pairs per pose after bounding box rejection. Both rims clear the tested panels. Both tires intersect R08 (outer console pad), R12 (tower), R13 (luggage wall) and R14 (engine closing panel) in both poses. At −30′ add TubR06 on both sides. [Intersection regions and common volumes](wheel-audit.json) identify where to inspect. Volume is sensitive to tread cuts and is not the distance a panel must move.

Changing camber around the wheel center is a sensitivity test. Track at ground level, loaded radius, bushing deflection, toe, travel and CV articulation are outside it. The exposed error could come from the wheel, the body, or both. No panel has been cut to the tire envelope. For a useful [measurement report](https://github.com/TK0130/Open-914/issues/new), record tire model, inflation, vehicle load and alignment, measure hub center to floor and tower, then measure the inner sidewall to the rail and the hub to each bumper guard. Include a side photograph with a scale in the same plane.

### Rear spring and mounts

[Spring and plates](https://tk0130.github.io/Open-914/#strut) · [Upper bearing stack](https://tk0130.github.io/Open-914/#struthead) · [Right tower](https://tk0130.github.io/Open-914/#strutbearing) · [12 parts in FreeCAD](Strut.FCStd) · [STEP](Strut.step)

![Unloaded rear spring with upper mounting parts and two seats](strut.png)

[PET 502-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=244) supplies the part order and the four-cylinder spring set 914 333 901 00. This assembly shows one spring from that pair. The [Group 5 tables](https://www.ifixit.com/Document/NQBvv3AFBOJrXwDD/Group-5-Rear-Axle.pdf) agree on 471 free length, 95 mean coil diameter, 9.6 wire diameter, 11.5 total turns and 10 active. The pitch transitions, end grinding and handedness are estimated. The [lower ring](https://914rubber.com/rear-shock-mounting-bushing-articulated-ring), [upper ring](https://914rubber.com/rear-upper-shock-mounting-bushing-articulated-ring-upper) and [buffer and cover photos](https://old.stoddard.com/914/rear-suspension/rear-shocks-and-components.html) inform the shapes. The lower seat follows the Boge branch. The sleeve and locking nut use M12 × 1.5 envelopes. The four-cylinder nut has no confirmed number in this PET row.

The [reopened spring](rear-sections.json) spans 471 with both ground lands touching their seats. The two articulated rings bear on opposite faces of the provisional right tower at Z 578.8 and 581.0. The ten upper parts clear the tower in the static test. The unloaded coil and bottom seat are excluded from that tower fit. No installed spring length, preload, spring rate, damper or trailing arm is implied. [17 internal checks](strut-fit.json) pass the 0.001 mm³ limit. Standard STEP quadrature flagged the helix. [Edge sampling and adaptive integration](strut-exchange.json) reduce the measured differences to under 0.009 mm³ in volume and 0.000005 mm at the centroid. These checks establish file consistency. Spring and suspension fit still require physical verification.

## Cabin registration

[813-part assembly](https://tk0130.github.io/Open-914/#tubfit) · [Complete comparison car](https://tk0130.github.io/Open-914/#tubcar) · [FreeCAD assembly](CabinDrive.FCStd) · [11 revised parts in STEP](Tub.step) · [FreeCAD parts](Tub.FCStd) · [Previous interference view](https://tk0130.github.io/Open-914/#datumwall)

**Image reference CAD.** This alternative keeps the GA, gearbox, carrier pockets, rear hangers, wheel centers and consoles at their [revised coordinates](#mounting-datums). All 64 previously reported intersections clear at this one static setting. The axle-to-body relationship, seat position and shape of the longitudinal returns still need a survey of a 1974 shell. The baseline car stays available in [Service](https://tk0130.github.io/Open-914/#service).

[![Cabin and GA drivetrain with rail stations and the two seat support assemblies](tub.png)](https://tk0130.github.io/Open-914/#tubfit)

### What constrains the fit

X increases aft, Y to the passenger side, Z up. All distances are in mm. The flat pan top is Z 0. The front and rear axles remain at X −510 and 1940. The [1974 dimensions sheet](https://p914.org/p914_dim_74.htm) supports the 2450 wheelbase. Its 405–560 seat indication does not locate hinge bolts or establish the runner stroke.

| Interface | Evidence and construction | What is still assumed |
|---|---|---|
| [Floor and beam](https://tk0130.github.io/Open-914/#tubpan) | The [factory underbody checks](../README.md) retain a 1228 inner span. The 1184 and 1272 locating spans and 1760 diagonal imply a 1260.80 projected separation for level, centered recesses. [PP344](https://www.restoration-design.com/store/product/PP344), [PP345](https://www.restoration-design.com/store/product/PP345) and the [floor installation](https://restoration-design.com/blog/how-to-914-complete-floor-pan-installation/) inform ledges, rib fields, access rings and reinforcement lanes. | That projection cannot establish absolute floor ends. The former rear cut at 1340.8 ran through the new wall. Hold the pedal notch at the front, set the repair split to X 415 and re-space the pressings around the new beam and risers. The new straight rear edge is at 1058.8. Do not transfer this cut to a car. |
| [Seat frame](https://tk0130.github.io/Open-914/#tubseat) | The [installation sequence](https://restoration-design.com/blog/how-to-914-seat-frame-install/) locates the risers from the hinged frame squared to the beam. The [rail photograph and PET 808-00](../controls/README.md) and [support parts](../detail.md) guide the nested channels, leaves and reinforcements. | Move both complete seats, frames, hinges and floor reinforcements forward 135 as one trial group. This leaves room for the bare wall while keeping the forward edge of the offset beam bridge behind the fixed shifter housing. The bridge starts at 401 and the housing ends at 398. The frame position is a packaging choice. Check upholstery, back pad, full adjustment and pedal reach separately. |
| [Firewall and tunnel](https://tk0130.github.io/Open-914/#tubports) | The [factory heating view, p. 108](https://bowlsby.net/914/Classic/zMan_1970-71_ServiceInformation.pdf#page=108) supplies the approximate wall station and rake. Compare the [1973–76 outer wall](https://www.restoration-design.com/store/product/PP326) with the [early pressing](https://www.restoration-design.com/store/product/PP326A) used in the preceding study. The [tunnel photos](../controls/README.md) inform the conduit arrangement. | The exact two-stage draw and late port pattern remain uncertain. Trim the pan and tunnel to the inside of the pressing. Retain the front cover, three gearshift holes and existing selector. Move the rear inspection cover and last cable stay forward 282. Shorten the conduits and pierce the sheet on the three existing axes. The resulting 1 radial allowance around each conduit and 2.5 around the selector exclude boots and bushings. The inner firewall, seam sealer and weld flanges remain incomplete. |
| [Longitudinal members](https://tk0130.github.io/Open-914/#tubsides) | [PP352L](https://www.restoration-design.com/store/product/PP352L), [PP351](https://www.restoration-design.com/store/product/PP351), [PP331](https://www.restoration-design.com/store/product/PP331) and [repair photographs](https://zyyz.com/motorsport/project_914_03_02.htm) show the sill, stepped rail and separate consoles. | The inner section ends at 1100. The transition turns inboard below the door post and reaches the pocket plane by 1320. The passenger oval moves ahead of the beam foot. Recessing the ribs into the wheel-side web keeps the outer land at Y ±608. Confirm rib direction, web depth, heater passages, jack reinforcement and structural continuity physically. |

### Verification and limits

* [Mounting checks](tub-datums.json) intersect the cylindrical axes of all four tracks at Y ±220 and ±455. The front holes at X 417 and 447 and rear holes at 825.5 and 845.5 coincide with the beam and moving leaves. All four hinge axes are at X 860, Z 17.6. Five line probes meet the wall, including X 1079.8 at the pan center and 1069.8 at the tunnel crown.
* [Clearances](tub-space.json) include 38.96 from each fiberglass shell to the upper sheet, 48.80 to the lower sheet and 204.24 from the inlet to the tunnel. The model retains small gaps at the seat interfaces, including 1.64 from shell to inner slider and 0.20 from beam to outer lower runner. Fasteners, shims and load-bearing contact need inspection.
* **The upright tire has a 1.0 mm lateral margin at the rail only.** The [camber check](#rear-wheel-validation) finds interference. The rim has 3.5 mm. These are lateral envelope separations across X 1500–2400 in the static model. Tire flex, suspension motion and body tolerances could consume them. No road clearance or structural safety is established.
* The [previous 64 contacts](datums-space.json) each have a [replacement pair](tub-datums.json). Fifteen have disjoint exact bounds and 49 pass a solid intersection check. The [11 revised solids](tub-fit.json) pass 24 internal candidate pairs. Another 342 candidate pairs involving the changes or [62 moved occurrences](tub-placement.json) pass at 0.001 mm³. The comparison uses 1511 occurrences, excludes superseded geometry and skips unchanged pairs within the rigid seat group. It does not certify the whole car.
* The [813-part assembly](tub-assembly.json) was reopened and checked by name, solid count, volume and centroid. All 11 STEP parts reopened as valid solids. Standard quadrature flagged the tunnel at the compound trim. [Bidirectional edge sampling and adaptive integration](tub-exchange.json) compare 349 edges per solid and give differences below 0.001 mm³ and 0.000001 mm in centroid. These comparisons test the file exchange only.

**Most useful measurements** are the rear axle center to the firewall foot, the height and X of the four seat pivots, the front frame hole positions and a transverse section through each rear tire and rail. Please [report the year, side, seat setting and measurement method](https://github.com/TK0130/Open-914/issues/new). Exhaust and external shift linkage remain on hold.

## Mounting datums

[705-part assembly](https://tk0130.github.io/Open-914/#mounted) · [Carrier comparison](https://tk0130.github.io/Open-914/#mountcompare) · [Right mount](https://tk0130.github.io/Open-914/#casepads) · [Support locations](https://tk0130.github.io/Open-914/#datumbody) · [Cabin conflicts](https://tk0130.github.io/Open-914/#datumwall)

[Complete comparison in FreeCAD](MountedDrive.FCStd) · [43 revised occurrences in STEP](Datums.step) · [Revised parts in FreeCAD](Datums.FCStd) · [Drawing comparison](datum-chain.json) · [Vehicle check](datums-space.json)

**The revised assembly closes the 123 mm plate error while preserving CV alignment. The installation remains unverified.** This is one possible registration of the existing components. The factory illustrations help check proportions, but the sources below do not dimension the carrier from the rear axle. The installed master is unchanged. Do not use these coordinates to fabricate, drill or weld mounts.

[![Longitudinal sections through the revised assembly](datums.svg)](datums.svg)

### Reconstructing the stations

Keep the 2,450 mm wheelbase from the [1974 factory owner's manual diagram reproduced at P914](https://p914.org/p914_dim_74.htm). Use the existing front and rear wheel centers at X −510 and +1940. Positive X runs aft. Set the differential output at the rear axle for this static pose. The catalog and factory drawings do not specify zero CV angle in normal use.

| Dimension in mm | Scaled drawing estimate | Native CAD | Basis |
|---|---:|---:|---|
| Bell face forward of differential | 199.3 | 196 | Factory section in plan |
| Input above differential | 66.7 | 66 | Independent side section ratio applied to the plan estimate |
| Fork bolt aft of differential | 323.6 | 324 | Factory section in plan |
| Fork spacing across car | 393.7 | 394 | Corrected for the crop aspect ratio |
| Approximate fan front X | 1260 | 1277 at pulley | Side illustration, different visible edges |
| Port midpoint X | 1555 | 1538 and 1578 at the two cylinder banks | Approximate cross-check only |

1. The early [factory service information, PDF page 75](https://bowlsby.net/914/Classic/zMan_1970-71_ServiceInformation.pdf#page=75) gives the [plan section](#what-sets-the-geometry). Use 335 pixels to the bell face, 544 to the fork and 599 across the forks. A 158 pixel flange image is scaled using a nominal 94 mm CV, which may differ from the depicted flange. Varying this reference from 92 to 96 mm changes the bell estimate from 195.1 to 203.5 mm and the fork setback from 316.8 to 330.5 mm. These are sensitivity checks, not tolerance limits. The [output width discrepancy](../drive/README.md#datums-and-evidence) remains open.
2. On [page 85](https://bowlsby.net/914/Classic/zMan_1970-71_ServiceInformation.pdf#page=85), take the upper manual section. Render at 1415 × 2000, crop at (201, 270) to 1130 × 670 and scale uniformly to 80%. The input and output axes lie around rows 257 and 347. The differential and bell lie near columns 598 and 867. Their ratio gives a height difference of about 90/269 of the bell setback. Retain the current clutch, pilot and bearing stations. The [late gearbox photographs](https://356-5speed.com/wp-content/uploads/2018/07/wevo-356-5-speed-manual_180426.pdf#page=6) guide the forward-facing fork shape.
3. Use the four-cylinder upper illustration on [page 108](https://bowlsby.net/914/Classic/zMan_1970-71_ServiceInformation.pdf#page=108) as a separate side check. At the same render size, crop from (92, 435) to 1160 × 485. Take the wheel centers near columns 251 and 907, approximate fan edge at 725 and port midpoint at 804. The projection is −510 + (column − 251) × 2450 / 656. This is a heating diagram. A five-pixel landmark difference alone is 18.7 mm. The early car and the GA differ, and a line on this view may represent adjacent sheet metal.
4. With the bell at X 1744, the saved front case lands lie at 1392. Retain the 22 mm bracket offset estimated in the [carrier study](#engine-support). Subtracting it puts the carrier at 1370. The **894 mm** projected span to X 2264 follows from these assumptions. Moving the original carrier, plates and pockets forward 123 mm follows the case. Moving the whole drivetrain aft instead disengages the rear hangers and separates the outputs from the CVs. The [slider](https://tk0130.github.io/Open-914/#mountcompare) moves only the revised carrier components back to the previous station.

### Changes and remaining conflicts

[![Drivetrain, revised bar, right plate and mount stations](datums.png)](https://tk0130.github.io/Open-914/#mounted)

The crankcase now has four blind M8 clearance envelopes. The study revises the right mounting land, bracket toes and gussets to clear the fan housing and filter pad. The cast section follows the [side-shift bar photograph](https://forums.pelicanparts.com/uploads7/914%2BShift%2BLinkage1140904600.jpg) at the eyes, window and central bosses. A local 20 mm forward sweep on the filter side preserves the OC 28 envelope. That sweep is an inferred clearance solution. Neither its curvature nor the bore depth, heights or bracket offset is confirmed on a production part.

The trial interprets the lower vertical line near column 671 as the bulkhead, giving X 1059 rounded to 1060. The upper wall follows the approximate rake between (671, 283) and (721, 95). The forward rail rise moves with the lower wall. The rear console, axle and trunk stations stay fixed. The [factory floor check distances](../README.md#coordinates-and-evidence) constrain the floor locally. They do not fix the floor or the rail transition relative to either axle. The existing cabin still uses its old origin.

* The [local check](datums-fit.json) covers 106 candidate pairs. The [external check](datums-space.json) covers 375 candidate pairs against the retained drivetrain, cooling and rear support parts. Neither check found overlap above 0.001 mm³. Four plate samples have zero axial offset. Both seats contact the rails. The filter clears the bar by 3.57 mm and the brackets clear the scroll by 1.71 mm in CAD. No rubber displacement or torque reaction is simulated.
* The complete-car comparison found **61 intersections** between the revised structure and retained car parts, including the seats, floor, sills and rear wheels. Another three involve the cooling assembly against C03 and C12. The distinct [cabin view](https://tk0130.github.io/Open-914/#datumwall) shows a subset. The main master remains the baseline for these parts. This trial cannot establish a production firewall shape, floor length or body fit.
* The 705-part file combines 43 revised items, 363 retained GA parts, 209 retained drivetrain parts, 56 cooling items, the 32-piece rear support study, R02 and R05. The [STEP subset](Datums.step) contains just the 43 revised items. These alternatives reuse 22 existing BOM rows. The original case halves and TailCase are excluded from the combined file.

**Next measurement.** Project the engine carrier M10 axes and rear hanger M12 axes onto a common horizontal reference, then measure the fore-aft difference on both sides. Compare with 894 mm. Record the rear hub and gearbox output centers separately, the four floor locating recesses, the firewall step and the case-to-carrier offset in the same frame. Include height, side, gearbox stamping and uncertainty in a [fit report](../../CONTRIBUTING.md). Resolve those references before laying out the exhaust or shift rod.

## Engine support

[Carrier in 3D](https://tk0130.github.io/Open-914/#carrier) · [Drivetrain position](https://tk0130.github.io/Open-914/#mountfit) · [Fan clearance](https://tk0130.github.io/Open-914/#wallfit) · [FreeCAD](Carrier.FCStd) · [STEP](Carrier.step) · [38 occurrences](carrier.json)

**The two original mounting references disagree by 123 mm.** The [revised mounting study](#mounting-datums) closes the plate error and documents the remaining body conflicts. With the carrier registered to both chassis pockets, its support plates reach X 1515. The existing engine case face lies at X 1392. The bar position, bracket depth, case length and gearbox stations are all provisional. Neither the current layout nor the translated trial establishes the position of a real drivetrain. The installed master has not moved.

[![Side-shift carrier and pockets, support plates, isolators, hardware and firewall](carrier.png)](https://tk0130.github.io/Open-914/#carrier)

### Compare the two positions

Use **Move aft** in the two trial views. The engine, cooling assembly, clutch and transaxle move as one unit. The body, carrier and half-shafts stay fixed. The files contain 35 support components and three alternative panels. Load them at the existing origin with C05, R09L and R09R hidden. The slider is a diagnostic comparison. It does not model suspension travel or CV articulation.

| Model check | Existing axle alignment | Case against trial plates |
|---|---:|---:|
| Drivetrain translation | 0 mm | +123 mm |
| Gearbox output axis X | 1,940 mm | 2,063 mm |
| Fan rim gap at Y ±110, Z 216 | −68 mm | +55 mm |
| Lower tie gap at Y 0, Z 108 | −79 mm | +44 mm |
| Support and firewall intersections with moving unit | 31 | 8 |

The [solid comparisons and seven probes](carrier-space.json) use 457 moving parts. Four case samples agree on the same offset. All seven probes show positive gaps at full travel, while the gearbox case intersects 18 inner CV components and the tail housing crosses heat shield R05. Of the eight support conflicts at this end, four are bolts entering undrilled case material. The other four involve the oil filter and bar, both brackets against the fan casting, and the right bracket against the case. The [84 internal comparisons](carrier-fit.json) found no common volume above 0.001 mm³. Nine further candidate pairs with the retained stationary structure also cleared. Only the two endpoints were checked for intersections.

[![B-rep sections through the right support and right pocket](carrier.svg)](carrier.svg)

### Sources and open dimensions

* [Porsche USA plate 119-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=131) distinguishes carrier 914 375 161 05 and plates 039 199 221 and 222 from the early straight bar. The [loose side-shift assembly](https://forums.pelicanparts.com/uploads7/914%2BShift%2BLinkage1140904600.jpg) shows the flanges, two bosses, cored web and raised linkage opening. The eye centers at image columns 73 and 747 map to the model’s 900 mm pocket span. A roughly 88 pixel pitch between rubber mounts gives about 118 mm, rounded to 120 mm in the trial. This is a perspective estimate. Confirm the span, section thickness, aperture profile and loaded height on an original bar.
* [Inboard isolators](https://tk0130.github.io/Open-914/#isolators) use the [AASE photos of 039 199 231](https://www.aasesales.com/collections/porsche-914/products/h2c-u64-10i-101138) for unequal stud lengths and body proportions. The 44 × 30 mm body is estimated using M8 as a scale reference. The [side-shift mount description](https://forums.pelicanparts.com/12407565-post2.html) confirms the rubber inboard and solid outboard arrangement. Bracket gussets, 22 mm face offset, two bolt heights and the unloaded isolator shape require a sample. No threaded engagement, rubber compliance, strength or fatigue calculation is implied.
* [Right pocket](https://tk0130.github.io/Open-914/#outermount) follows [plate 801-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=293) and the [painted shell](https://images.squarespace-cdn.com/content/v1/61f95edf3a460c6aed398fb5/ec52e70b-5174-4001-b9b9-f7fa6c7fe72c/914-engine-bay-paint.jpeg). The trial keeps the 52 mm center opening and 70 mm screw spacing. The installed 7 mm holes cannot pass the catalog M8 × 20 fasteners, so only the comparison copies use 8.7 mm clearance. The offset base, retainer relief, washer variant and M10 × 85 bolt seating need inspection. The BOM uses one row per fastener position where the catalog lists alternatives.
* [Lower firewall](https://tk0130.github.io/Open-914/#lowerwall) retains the [floor reference network](../README.md#coordinates-and-evidence) and 1,228 mm span. The [repair panel](https://www.design911.co.uk/uploads/products/af5ab04d-3a71-4965-8a1a-a01f62da7d58/91450111910_1-3.jpeg) shows a shoulder across the tunnel pressing and two raised port seats. The inner step is about four-fifths of the outer width. The 11 and 21 mm draws and 1.2 mm sheet are estimates. This changes the lower probe by 4.6 mm and leaves the two rim probes unchanged. Check the panel suffix against the original car.

**Most useful measurements** — On a level, identified side-shift car, record the carrier through-bolt centers relative to the rear axle, the bar-to-case offset and the bell face to differential axis. Include the engine and gearbox codes, the loaded mount height, and a ruler across the two steps in the firewall. [Submit a fit report](../../CONTRIBUTING.md) before using these studies for fabrication or repair.

## Rear transmission mounts

[Assembly](https://tk0130.github.io/Open-914/#transmount) · [Right hanger](https://tk0130.github.io/Open-914/#transend) · [Bonded mount](https://tk0130.github.io/Open-914/#transcore) · [Fork casting](https://tk0130.github.io/Open-914/#fork) · [Contact trial](https://tk0130.github.io/Open-914/#tailfit) · [Trunk clearance](https://tk0130.github.io/Open-914/#tailfloor)

[FreeCAD](Transmission.FCStd) · [STEP](Transmission.step) · [32 occurrences](transmission.json) · [Contact by millimeter](transmission-contact.json) · [Vehicle check](transmission-space.json)

**Image reference CAD.** This study replaces the existing TailCase only in the rear support views. The installed master and the earlier engine support trial keep the old cover. The fork position sets the hanger position in this study. A clean fit here cannot independently locate the powertrain on an original body.

![Rear cover, trunk reinforcement, bonded insert and mounting hardware](transmission.png)

### What sets the geometry

* [US PET 302-05, pages 183–185](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=183) shows the paired mounts, upper base, dished lower washer and bolt head washer. Each side uses one M12 × 1.5 × 125 bolt from below and two M8 × 20 screws from above. The model follows the four-cylinder mount 914 375 025 00. It uses the first catalog choice at positions 38 and 42. Check the actual markings before ordering. Threads, lock inserts and rubber compression are omitted.
* The [factory manual gearbox section, page 75](https://bowlsby.net/914/Classic/zMan_1970-71_ServiceInformation.pdf#page=75) and [late side-shift photos, page 6](https://356-5speed.com/wp-content/uploads/2018/07/wevo-356-5-speed-manual_180426.pdf#page=6) show slots opening toward the engine. The original CAD opens them outboard. In the [same 1130 × 835 crop used for the differential](../drive/README.md#datums-and-evidence), the output axis is near (434, 410) and the fork marks are near (978, 108) and (979, 707). A 94 mm reference across 158 pixels gives about 324 mm aft. Correcting for the horizontal and vertical crop scales (0.764 and 0.844 source pixels per crop pixel) gives about 394 mm between mounts. This is an early gearbox drawing and the 94 mm reference is an assumption. The trial uses X 2264 and Y ±197, compared with X 2278 and Y ±191 on the previous model. The 13.6 slot width, 48 pad height, webs and radii remain provisional.
* [AASE](https://www.aasesales.com/products/noloc-s54-u64-691250) and [CIP1](https://www2.cip1.com/p-914-375-025-00/) show the flattened ends, rolled rim, sleeve and four rubber reliefs. In the AASE view the two holes span roughly 400 pixels against a projected center bore of about 60 pixels. An assumed 12.6 mm bore gives a pitch in the mid-80s. The model uses 86 mm, a 42 mm sleeve and an estimated internal bond. The three colored details on each side belong to one catalog mount. [WEVO](https://www.wevo.com/Products/ChassisProducts/WevoChassisProducts-914SSTransMounts.htm) distinguishes the hanging 914 design from the 911 substitute.
* [PET 801-10, item 10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=293) and [rear mounting photographs on the stripped shell](https://ollies914.blogspot.com/2014/01/and-onto-rotisserie-finally.html) show the transverse reinforcement and paired projections below the pressed floor. The steel rotisserie in the foreground is excluded. The channel and pockets are trial details tracked under R02, 914 507 015 10. No independent Porsche number is established for them. The 952 mm span, 2 and 3 mm sheet, access holes, fold radii, open ends and weld lands need confirmation. The rear lip ends at X 2336 to clear the bend on the modeled floor. The first trial at X 2346 overlapped R02 by about 3,014 mm³.

### What the fit check establishes

![Right hanger section and contact area over the first 45 millimeters](transmission.svg)

The [solid check](transmission-fit.json) found no overlap over 0.001 mm³ among 94 candidate pairs. The [exchange audit](transmission-exchange.json) checks the cover separately because standard volume integration differed by 27.60 mm³ after STEP export. Adaptive integration reduced that difference to 0.0004 mm³. The [vehicle test](transmission_check.py) removes the previous cover, retains the other 1,388 installed shapes and checks the new parts at both endpoints. It does not qualify the rest of the car.

| Modeled check | Aligned with axle | Moved aft to engine carrier |
|---|---:|---:|
| Output X relative to CV center | 0 mm | +123 mm |
| Right fork contact on bolt head washer | 437.4 mm² | 0 mm² |
| Minimum gap between that washer and the cover | 0 mm | 84.7 mm |
| Revised cover overlap with heat shield R05 | 0 mm³ | 3,081 mm³ |
| Channel overlap with R02 if the channel also moves | 0 mm³ | 2,867 mm³ |

The viewer keeps the hangers fixed. Its first zero contact sample is at +37 mm. The last row is a separate check of moving the entire reinforcement with the gearbox. Neither test supports translating the entire drivetrain by 123 mm. Contact area measures the CAD faces at each whole millimeter, without deformation or load. It cannot establish safe travel.

**Measurements needed.** With the car supported safely, record both rear M8 hole pairs relative to the rear wheel centerline and to the forward engine bar bolts, including the vertical step. Measure each slot center from the output axis and record both mounting pad heights and the compressed stack. Include an overhead photo with a scale, model year, transmission stamping and measurement uncertainty. These dimensions can distinguish body location error from gearbox or engine length error.

## Design evidence

| Source | Application and limits |
|---|---|
| [1974 Porsche US brochure, technical data](https://dev.stuttcars.com/wp-content/uploads/2021/05/Porsche_US-914_1974.pdf#page=4) | GA study uses 94 mm bore and 71 mm stroke. The [saved-model measurements](stations.json) give 1,970.897 cm³ swept volume. The chamber and dished crown have not been adjusted to reproduce the published compression ratio. The 93 × 66 mm EC is a separate variant. |
| Porsche US catalog [111-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=76), [112-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=82), [112-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=86), [113-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=88) and [198-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=139) | Exploded views and [catalog lines](../../bom/1.jsonl) establish the split, bearing sequence, shell counts, 70/50 mm saddle families, five M12 × 1.5 × 25 bolts and upper/lower M10/M12 studs at 172.5/221.5 mm. Threads use clearance envelopes. P077-08 gives no verified case number. |
| [Type 4 main and rod journals](https://rodpenroseracing.com.au/blog/technical-articles/case-crank-and-conrod-bearings-sizing-information), [914 workshop reference](https://www.scribd.com/document/968307588/Porsche-914-Owners-Workshop-Manual), [SCAT catalog](https://scatvw.com/wp-content/uploads/2016/06/10313-16scatvw_cat_vol48_ed3-80pg%2BCover.compressed.pdf#page=22) and [rod discussion](https://shoptalkforums.com/viewtopic.php?t=103841) | Nominal 60 mm mains, 40 mm nose, 50 mm crankpins, 131 mm centres and 24 mm pins. The crank webs, rod sections, bearing widths and axial stations are reconstructed. Rod and cap are a single solid. |
| [BBT cylinder kit](https://shop.bbt4vw.com/catalogue/5-motor/2-motorblok/zuiger-en-cilindersets/zuiger-en-cilinderset-t4-914-2000cc-94-mm/), [AA replacement kit](https://aapistons.com/collections/aa-performance-products/products/vw-porsche-2-0-94mm-piston-cylinder-kit-914-type-4), [Type 4 case measurement](https://www.thesamba.com/vw/forum/viewtopic.php?p=9081119) | 100 mm case and 105 mm head barrel ODs. The 35.2 mm pin-to-crown height comes from a replacement flat-top kit. Dish, ring pack, fins and skirt are estimates. The provisional 124 mm pitch is from another Type 4 case. Verify on a GA. |
| [AA 039 101 351 E head photographs](https://aapistons.com/products/aa-2-0l-porsche-914-912e-aircooled-cylinder-head-3-stud) | Both faces inform the rounded casting, three intake stud holes, paired chambers and rocker opening. The head has paired insert recesses, guide bores and raised spring platforms. Simplified intersecting passages, fins and plug holes need sections or a scan. |
| [914-4 flywheel comparison](https://www.ddk-online.com/phpBB2/viewtopic.php?p=101343&sid=7f14329485fe7097fa35757c170ae58b) and [clutch construction](../drive/clutch.py) | Provisional 130-tooth rim with straight facets. The pilot, friction and cover planes follow the existing gearbox and 215 mm clutch. Tooth form, balance, bolt circle and starter engagement need measurements. |

The [94 installed register lines](../../BOM.html) include parent sets. The project uses 039 198 075 for the piston study and PCG 198 175 for the ring set. The US fitment split against 039 198 075 A remains unresolved. The rod and pin selections use the overlapping catalog range GA0 006 766 through GA0 016 000. Verify markings and serial number before applying those entries to a car.

## Checks and open work

The model places the main axis at Y 0, Z 216. The provisional crank midpoint is X 1558 and the bell face is X 1744. At outer dead centre the pin is 166.5 mm from the axis, the crown is at 201.7 and the barrel ends at 203.1. The 40 mm bank stagger, case width, barrel base at 110 mm, cover planes and 1.4 mm deck gap are layout assumptions. The [fan trial](#air-cooling) now shows where these assumptions conflict with the body.

* [Static check](interference.json) covers all 1,340 overlapping bounding-box pairs involving the engine in the active master. No pair exceeded 0.001 mm³ common volume. [18 separations](dimensions.json) include 0.10 mm at the clutch lining, 0.08 mm at the pilot and 0.20 mm at the bell. These are intentional CAD gaps. No clamping loads or running fits are represented.
* [Motion samples](motion.json) check five solid pairs at nine angles on the forward right throw. The rod, crank, piston, case and barrel use the same slider-crank dimensions as the viewer. The bush and pin centres must coincide. This excludes continuous sweep, other throws, tolerances, oil films, flex, balance and valve timing.
* [Mesh audit](checks.json) and [STEP audit](exchange.json) check reproduction of the model. The exchange audit compares both sets of trimmed boundaries and independently integrates volume and centroid where the initial STEP comparison exceeds tolerance.
* On the four intake rocker sockets, the CAD kernel reports different integrals across the seam of the same spherical cap. The [socket audit](socket_mass.py) reads the sphere and circular trim independently in each file, integrates the remaining faces with a disk over the opening and subtracts the exact cap volume and first moment. It also checks the result against the native solid's original integral. The report preserves the raw discrepancies alongside the corrected values. These are export checks only.
* The pushrod tube retaining wires, complete oil circuit, fasteners beyond the illustrated subset, remaining cooling ducts, injection, exhaust, confirmed support positions, internal transmission gears and EC engine remain open. Please contribute scaled photos of the case split and head faces, cylinder-base to deck measurements, crank journal station widths and bell-to-fan dimensions through [a fit report](../../CONTRIBUTING.md).

## Rebuild

From the root, use the [master environment](../master/README.md#rebuild-and-check). Run the following before the master export.

```powershell
& $fc cad/ga/assembly.py
& $fc cad/ga/section.py
& $fc cad/ga/pair.py
& $fc cad/ga/valve_drive.py
& $fc cad/ga/oil_export.py
& $fc cad/ga/oil_check.py
python cad/ga/oil_plate.py
& $fc cad/ga/cooler.py
& $fc cad/ga/cooling.py
python cad/fitments/exchange.py Cooling
& $fc cad/ga/carrier.py
& $fc cad/ga/transmission.py
python cad/fitments/exchange.py Transmission
& $fc cad/ga/carrier_sections.py
& $fc cad/ga/axis_check.py
python cad/ga/pushrod_plate.py
& $fc cad/ga/valve_sections.py
python cad/ga/valve_plate.py
& $fc cad/ga/motion.py
python cad/ga/drawing.py
```

After the master export, rebuild the two pose checks, carrier sections and detached browser entries in this order.

```powershell
& $fc cad/ga/carrier_check.py
python cad/ga/carrier_plate.py
& $fc cad/ga/transmission_check.py
& $fc cad/ga/transmission_sections.py
python cad/ga/transmission_plate.py
& $fc cad/ga/datums.py
& $fc cad/ga/mounted_drive.py
& $fc cad/ga/datums_check.py
& $fc cad/ga/datum_sections.py
python cad/ga/datums_plate.py
& $fc cad/ga/tub.py
python cad/fitments/exchange.py Tub
& $fc cad/ga/tub_assembly.py
& $fc cad/ga/tub_check.py
& $fc cad/ga/tub_datums.py
blender --background --factory-startup --python-exit-code 1 --python cad/cabin/studio.py -- GAtub GApans GAhinges GAports
python cad/ga/tub_plate.py
& $fc cad/ga/wheel_audit.py
& $fc cad/ga/strut.py
python cad/fitments/exchange.py Strut
& $fc cad/ga/rear_sections.py
& $fc cad/ga/wheel_case.py
python cad/ga/body_stations.py
blender --background --factory-startup --python-exit-code 1 --python cad/cabin/studio.py -- GAstrut GAstack GAcup GAhat
python cad/ga/rear_plates.py
python cad/ga/cooler_web.py
# After tessellating the master, render the inspection plates.
blender --background --factory-startup --python-exit-code 1 --python cad/cabin/studio.py -- GAfull GAbare GAhalf GAhead GArocker GAcylinder GAvalves GAseats GAexhaust GAkeepers GAcomponents GATrain GArock GAcam GAbridge GAtube GAoil GApump GArotors GApumpopen GAcup GAfilter GAplate GAcontrol GAcooler GAcoolface GAair GAfanSplit GAimpeller GAairFlaps GAstat GAtins GAcarrier GAend GAendOpen GAplatePair GAmount GAwall GAtransmount GAtransfork GAtranscore GAtransend GAtranssplit GAregister GAregisterBar GAregisterPad GAregisterBay
python cad/ga/board.py
```

Also run `& $fc cad/ga/check.py`, `& $fc cad/ga/cooler_space.py`, `& $fc cad/ga/cooling_space.py` and `python cad/ga/cooling_plate.py`, then `python cad/fitments/exchange.py GA20 ValveDrive Lubrication Open914` with OCP. The master guide covers tessellation, preview generation and viewer checks.
