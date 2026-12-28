# Open 914 master assembly

[Launch the browser viewer](https://tk0130.github.io/Open-914/) · [GitHub 3D preview](Open914-preview.stl) · [FreeCAD](Open914.FCStd) · [STEP, gzip](Open914.step.gz) · [Occurrence list](parts.json)

[![Assembled car with transparent glass and installed road wheels](review.png)](https://tk0130.github.io/Open-914/)

The browser opens with the [GA fuel and induction study](../ga/README.md#ga-air-cleaner-and-controls). Its FreeCAD link opens the [1,084-part cabin and drivetrain subset](../ga/InductionDrive.FCStd). The STEP button in this view downloads the complete car. The [14 fuel loop parts](../ga/FuelLoop.step) remain available separately. See the [heater study](../ga/FlowDrive.FCStd) for the earlier registration. The [earlier exhaust assembly](../ga/HangerDrive.FCStd) and [40 revised exhaust solids](../ga/HungExhaust.step) remain available. The [pump hardware STEP](../ga/PumpHardware.step) is also available from the rear plumbing views. The original master downloads above correspond to the **Original master assembly** view.

### STEP downloads

[Complete 914](https://github.com/TK0130/Open-914/releases/download/1974-us-2026-12-28/Open914-complete.step) · [Without drivetrain](https://github.com/TK0130/Open-914/releases/download/1974-us-2026-12-28/Open914-without-drivetrain.step) · [File sizes, SHA-256 digests and selection](step-release.json)

The complete download contains 1,782 installed occurrences. It combines 1,084 registered solids from InductionDrive, 697 from Open914 and the lower windshield strip from DashSeal. The original master above is an earlier assembly. Separate comparison studies, alternative configurations and loose service parts are excluded from both downloads.

The 937-solid variant omits the GA engine and its accessories, engine bar, clutch, gearbox, half-shafts and CV joints, side-shift linkage, engine fuel and exhaust systems, blower and heater ducts. It keeps the cabin controls, tunnel lines, rear hubs and wheel bearings, body-mounted support hardware, pressed shelves and firewall. Both models use millimetres and the same coordinate frame. The [selection code](release_step.py) specifies each exception. Reimport and count checks verify file contents only. Inherited geometry discrepancies and interference remain.

To reproduce the files from the release revision, run `node --max-old-space-size=4096 cad/master/step-inventory.cjs` and use FreeCAD Python to run `cad/master/release_step.py complete` and `cad/master/release_step.py roller`. Run each again with `--check` to verify the product keys and reimport all solids. Outputs go to `build/`.

### Explode one assembly

Choose a scope next to **Explode**. Drag the slider up to 300% to separate just that assembly or part group. Switching the scope transfers the same amount of separation to the new group. Choose **Entire vehicle** to move everything or **Reassemble** to restore all positions. The list adapts to visible parts. Motion views keep their own sliders. Exploded positions are illustrations and do not describe removal paths.

### Inspect a part

Click a part in the main model or the navigator. The list stays in place. Scroll down to the **Detail viewer** for the part, its ID and dimensions. Use its menu to show the selected part’s group, the current visible assembly or any named assembly. Named assemblies load independently of the upper filters. Click another part to return to individual inspection. The lower viewer has its own orbit, pan, zoom, reset and 0–300% assembly explosion. It shows static geometry for motion studies.

Use **All CAD categories** to filter both the 3D scene and the part navigator by [evidence category](../../README.md#how-to-read-the-cad-categories). Counts include the separate references. A scan opens in its own coordinate system. **Reset** clears the category. Select a part and use **Report fit** to open a prefilled issue draft. You can edit it before submitting. [How to contribute](../../CONTRIBUTING.md)

Hover over the model to see the name and Porsche number. Parts with no verified number show the BOM row and “P/N unconfirmed”. Parts such as seat covers, wishbone bushings and caliper castings can carry their parent assembly number. The windshield, rear window, quarter lights and door glass are transparent in the viewer. Click a pane and choose **Hide** to pick parts behind it. In FreeCAD, run [ApplyFinishes.FCMacro](../windshield/ApplyFinishes.FCMacro) on the active native document to apply the windshield display colours.

Drag to orbit, Shift-drag or right-drag to pan and scroll to zoom. Click a surface or a search result to see its key, BOM reference and approximate axis-aligned extents in mm. Search accepts Porsche numbers with or without spaces. Double-click or press **Isolate** for a single part. **Return** restores the group. Use **Hide** to expose internal details and **Explode** to separate components. These offsets illustrate assembly relationships and are independent of service removal paths.

| View | Contents |
| --- | --- |
| [Complete car](https://tk0130.github.io/Open-914/#service) | 1,782 occurrences with GA induction, fuel routing and heater connections |
| [Panel tapping screws](https://tk0130.github.io/Open-914/#petpanelscrews) | Compare 1970 B and BZ threads and [check the point and recess assumptions](../catalog/README.md#panel-tapping-screws). |
| [Radial retaining clips](https://tk0130.github.io/Open-914/#petretainers) | The [headlamp pin check](../catalog/README.md#radial-retaining-clips) finds insufficient pin diameter and exposed length on both sides. |
| [Split cotter pins](https://tk0130.github.io/Open-914/#petcotters) | Compare [hole diameter, straight leg length and eye section](../catalog/README.md#split-cotter-pins). |
| [Signal and interior lamps](https://tk0130.github.io/Open-914/#petsignallamps) | Compare cap keys, solder contacts and [light centers behind clear glass](../catalog/README.md#signal-and-interior-lamps). |
| [Headlamp and fog bulbs](https://tk0130.github.io/Open-914/#petroadlamps) | Five separate lighting options with cap keys, beams and terminals. [Dimensions and limitations](../catalog/README.md#headlamp-and-fog-bulbs). |
| [Raised countersunk tapping screws](https://tk0130.github.io/Open-914/#pettrimscrews) | 80° conical seats with helical threads. Compare both sides of the 1973 trim change. [Size references](../catalog/README.md#raised-countersunk-tapping-screws). |
| [Metric machine screws](https://tk0130.github.io/Open-914/#petmachinescrews) | M3 to M6 with rounded thread roots. [Head references and paired nut gauges](../catalog/README.md#metric-machine-screws). |
| [Wide washers](https://tk0130.github.io/Open-914/#petwidewashers) | Six wide washers and [eight seating trials](../catalog/README.md#wide-washers) for body, trim and accessory hardware. |
| [Curved and wave washers](https://tk0130.github.io/Open-914/#petformedwashers) | [Steering wheel trial](../catalog/README.md#curved-and-wave-washers) shows 0.28 mm radial interference at the upper shaft even with the B18 washer flattened against the nut. |
| [Toothed lock washers](https://tk0130.github.io/Open-914/#pettoothedwashers) | The [bumper trial](../catalog/README.md#toothed-lock-washers) shows J8.2 tooth contact with the M8 fillet at all three tested heights. |
| [Differential side bearings](https://tk0130.github.io/Open-914/#petcarrierbearings) | Explode the two 32010X service references and inspect [15 adjusting rings](https://tk0130.github.io/Open-914/#petcarrierrings). See [seat trials](../catalog/README.md#differential-side-bearings-and-adjusting-rings). |
| [Generator ball bearings](https://tk0130.github.io/Open-914/#petgeneratorbearings) | Separate both seals, races and riveted cages on the [6201 and 6203 reference bearings](../catalog/README.md#generator-ball-bearings). |
| [Engine studs](https://tk0130.github.io/Open-914/#petenginestuds) | Compare [oversize replacements](https://tk0130.github.io/Open-914/#petrepairstuds). The [eight GA port trials](../catalog/README.md#engine-studs-and-oversize-repairs) found no M8 engagement in the 8.30 head holes. |
| [Cylinder sealing rings](https://tk0130.github.io/Open-914/#petcylinderrings) | [Four GA cylinder checks](../catalog/README.md#cylinder-sealing-rings) show 0.74 mm missing per side if both free rings are included. |
| [Radial shaft seals](https://tk0130.github.io/Open-914/#petradialseals) · [Engine kit O-rings](https://tk0130.github.io/Open-914/#petkitrings) | Explode any shaft seal to inspect the spring and insert. [Dimensions and variants](../catalog/README.md#radial-shaft-seals). |
| [Hose cross sections](https://tk0130.github.io/Open-914/#pethosestock) | Compare 13 stock numbers at the same scale. [Editable lengths](../catalog/index.md#straight-hose-lengths) and [routed size checks](../catalog/README.md#hose-stock-and-developed-lengths). |
| [Clutch cable forks and pin](https://tk0130.github.io/Open-914/#petclevisforks) · [Woodruff keys](https://tk0130.github.io/Open-914/#petwoodruffkeys) | [Clutch fit checks](../catalog/README.md#clutch-cable-clevis) and [two crank key conflicts](../catalog/key-section.svg). |
| [Compression rings](https://tk0130.github.io/Open-914/#petcompressionrings) · [Oil control rings](https://tk0130.github.io/Open-914/#petoilcontrol) · [93 mm set](https://tk0130.github.io/Open-914/#petringpack) | [Check groove widths and alternative ring heights](../catalog/README.md#piston-rings). All four GA piston studies have excessive side clearance. |
| [Main bearings](https://tk0130.github.io/Open-914/#petmainsets) · [Main repair sizes](https://tk0130.github.io/Open-914/#petmainjournals) · [Rod shells](https://tk0130.github.io/Open-914/#petrodshells) | [Dimension checks](../catalog/README.md#crankshaft-bearings). |
| [Dowels, sleeve and rivet](https://tk0130.github.io/Open-914/#petlocatingpins) | [Dowel seat checks](../catalog/README.md#locating-pins-and-pedal-stop-rivet). |
| [Rubber service parts](https://tk0130.github.io/Open-914/#petservicerubber) · [Damping stock](https://tk0130.github.io/Open-914/#petmatstock) | [Dimensions and stock conflict](../catalog/README.md#rubber-service-parts-and-damping-stock). |
| [Drivetrain and lamp nuts](https://tk0130.github.io/Open-914/#petdrivenuts) | [Two adjuster sizes](../catalog/README.md#valve-adjuster-generator-and-m10-nuts). |
| [Rear wheel bearing](https://tk0130.github.io/Open-914/#petrearbearing) · [Rear axle hardware](https://tk0130.github.io/Open-914/#petaxlehardware) · [Stabilizer mount](https://tk0130.github.io/Open-914/#petrearsupport) | [Bearing, CV joint and support checks](../catalog/README.md#rear-wheel-bearing-and-axle-hardware). |
| [Spring hardware](https://tk0130.github.io/Open-914/#petsplitrings) | Inspect [wave washers](https://tk0130.github.io/Open-914/#petwaverings), [spring pins](https://tk0130.github.io/Open-914/#petpins) and [the free-state assumptions](../catalog/README.md#spring-washers). |
| [Threaded nuts](https://tk0130.github.io/Open-914/#pethexnuts) | Inspect M4 through M8 internal threads and [the special 7 mm washer](https://tk0130.github.io/Open-914/#petwashers). [Profile and lead checks](../catalog/README.md#threaded-nuts). |
| [Crankshaft seals](https://tk0130.github.io/Open-914/#petshaftseals) | [Six end play shims](https://tk0130.github.io/Open-914/#petendfloat) and [trial shaft interference](../catalog/shaft-check.json). No installed changes. |
| [Socket head screws](https://tk0130.github.io/Open-914/#petsocketheads) | Inspect [the coiled pedal pin, gearbox pins, dowels and detent ball](https://tk0130.github.io/Open-914/#petpins). Diameters refer to free components where applicable. |
| [Hex bolts](https://tk0130.github.io/Open-914/#pethexbolts) | [Flat washers](https://tk0130.github.io/Open-914/#petwashers), [O-rings](https://tk0130.github.io/Open-914/#petorings) and [flat seals](https://tk0130.github.io/Open-914/#petsealrings). Search any supported occurrence or part number. See [evidence and exceptions](../catalog/README.md). |
| [GA exhaust section](https://tk0130.github.io/Open-914/#heatcut) | Inspect [the exchangers](https://tk0130.github.io/Open-914/#heatpair), [elbows](https://tk0130.github.io/Open-914/#heaterduct) and [258-part fixture](../ga/ThermalFit.FCStd). Static checks clear. [Partial seal support and service collisions](../ga/README.md#ga-exhaust-joints) keep these parts out of the installed engine. |
| [GA bail flex](https://tk0130.github.io/Open-914/#pivotflex) | Compare [heater contact](https://tk0130.github.io/Open-914/#pivotheat) and [eight tube routes](../ga/README.md#ga-service-access). [PivotFit](../ga/PivotFit.FCStd) and [TubeAccess](../ga/TubeAccess.FCStd) are inspection studies. Exhaust flange clashes prevent integration. |
| [GA tube cutaway](https://tk0130.github.io/Open-914/#clipsection) | [224-part bench study](../ga/ClipFit.FCStd), [tube spring](https://tk0130.github.io/Open-914/#clipwire) and [cover bail](https://tk0130.github.io/Open-914/#clipbail). The right forward inlet tube clears the bench assembly. The rigid bail strikes the cover at 1°. [Evidence and limits](../ga/README.md#ga-retaining-wires) |
| [Revised GA housing](https://tk0130.github.io/Open-914/#railhead) | [220-part FreeCAD trial](../ga/RailFit.FCStd), [exploded seal](https://tk0130.github.io/Open-914/#railbox), [rocker socket](https://tk0130.github.io/Open-914/#railarm) and [revised tube trials](https://tk0130.github.io/Open-914/#railpull). The modeled cups clear the cover. The small margins still need physical measurement. |
| [GA rocker motion](https://tk0130.github.io/Open-914/#linkcycle) | [220-part FreeCAD trial](../ga/LinkFit.FCStd), [rocker sets](../ga/LinkGear.step), [left head](https://tk0130.github.io/Open-914/#linkhead) and [angled tube trials](https://tk0130.github.io/Open-914/#linkpull). Cup contact with the gasket and cover prevents installation. |
| [Inclined GA valves](https://tk0130.github.io/Open-914/#slopefit) | [184-part FreeCAD trial](../ga/InclinedFit.FCStd), [cylinder 1 motion](https://tk0130.github.io/Open-914/#slopecycle), [tube obstruction](https://tk0130.github.io/Open-914/#slopepull) and [sources and checks](../ga/README.md#ga-inclined-valves). The angle and shaft height need measurement. |
| [GA head stud grid](https://tk0130.github.io/Open-914/#gridfit) | [124-part static assembly](../ga/GridFit.FCStd), [shaft interference](https://tk0130.github.io/Open-914/#gridlimit), [tube travel](https://tk0130.github.io/Open-914/#gridpull) and [measurement notes](../ga/README.md#ga-head-stud-grid). The current valve gear clashes with the raised fixture. |
| [Car with GA head trial](https://tk0130.github.io/Open-914/#portcar) | [582-part engine](../ga/PortFit.FCStd), [tube withdrawal](https://tk0130.github.io/Open-914/#portpull), [stud interference](https://tk0130.github.io/Open-914/#shaftclash) and [measurement notes](../ga/README.md#ga-head-passages). The alternative shaft pattern remains on the bench. |
| [Car with revised GA engine](https://tk0130.github.io/Open-914/#boxcar) | [Registered drivetrain](../ga/BoxDrive.FCStd), [720° engine study](https://tk0130.github.io/Open-914/#boxfit), [covers and cork](https://tk0130.github.io/Open-914/#boxpress), [rocker travel](https://tk0130.github.io/Open-914/#boxstroke) and [measurement notes](../ga/README.md#ga-stamped-rocker-boxes). The outer exhaust pushrod clearance needs physical verification. |
| [GA valve motion](https://tk0130.github.io/Open-914/#valvecycle) | [200-piece cycle study](../ga/ValveCycle.FCStd), [piston clearance](https://tk0130.github.io/Open-914/#valveone), [cam timing](https://tk0130.github.io/Open-914/#camphase) and [rocker interference](https://tk0130.github.io/Open-914/#covertravel). [Timing evidence and limits](../ga/README.md#ga-valve-motion) |
| [GA cooling and services](https://tk0130.github.io/Open-914/#bankservice) | [582-part study](../ga/BankService.FCStd) with [cooling tin](https://tk0130.github.io/Open-914/#revisedtin), [heater](https://tk0130.github.io/Open-914/#bankheater), [pushrods](https://tk0130.github.io/Open-914/#bankrod), [ignition](https://tk0130.github.io/Open-914/#bankwires) and [fuel hoses](https://tk0130.github.io/Open-914/#bankfuel). [Measurements and limitations](../ga/README.md#ga-bank-cooling-and-services) |
| [GA cylinder bank registration](https://tk0130.github.io/Open-914/#bankfit) | [223-part comparison](../ga/BankFit.FCStd) with [crank rotation](https://tk0130.github.io/Open-914/#bankcrank), [intake](https://tk0130.github.io/Open-914/#bankinlet) and [exhaust](https://tk0130.github.io/Open-914/#bankout) |
| [Fan-end oil filler](https://tk0130.github.io/Open-914/#oilpath) | [192-piece fit trial](../ga/BreatherFit.FCStd) with the [crankcase](https://tk0130.github.io/Open-914/#towercase), [air distributor](https://tk0130.github.io/Open-914/#freshplenum) and [idle hoses](https://tk0130.github.io/Open-914/#revisedair) |
| [Inclined plug review](https://tk0130.github.io/Open-914/#plugreview) | [132-piece comparison](../ga/PlugReview.FCStd) with [cylinder 4](https://tk0130.github.io/Open-914/#plugbank) and [plug detail](https://tk0130.github.io/Open-914/#sparkplug) |
| [Oil filler and breather](https://tk0130.github.io/Open-914/#oilfiller) | [Intake conflict](https://tk0130.github.io/Open-914/#fillerfit) and [PCV valve](https://tk0130.github.io/Open-914/#pcv) |
| [Ventilation hoses](https://tk0130.github.io/Open-914/#vaporlines) | [Charcoal canister](https://tk0130.github.io/Open-914/#canister) and [flashback arrestor](https://tk0130.github.io/Open-914/#flashback) in service layouts |
| [First ignition and vacuum fit](https://tk0130.github.io/Open-914/#sparkfit) | [108-part comparison](../ga/SparkFit.FCStd) with surrounding engine, cooling tin and fuel parts |
| [Ignition](https://tk0130.github.io/Open-914/#ignition) | [Distributor](https://tk0130.github.io/Open-914/#distributor), [coil](https://tk0130.github.io/Open-914/#igncoil) and [high tension leads](https://tk0130.github.io/Open-914/#plugleads) |
| [Vacuum connections](https://tk0130.github.io/Open-914/#vacuum) | [Manifold pressure sensor](https://tk0130.github.io/Open-914/#mps), [deceleration valve](https://tk0130.github.io/Open-914/#decel) and late 1974 hose layout |
| [Exhaust with hanger](https://tk0130.github.io/Open-914/#newexhaust) · [Hanger seats](https://tk0130.github.io/Open-914/#gahanger) | 488.95 mm between the inner bolt edges. Upper pitch and axial registration are estimates. |
| [Pump straps](https://tk0130.github.io/Open-914/#pumpmount) · [Clip detail](https://tk0130.github.io/Open-914/#clipdetail) · [Fuel circuit with clips](https://tk0130.github.io/Open-914/#rearplumbing) | Inspect the two straps, mounting studs and four S12/9 clips. |
| [Heater blower](https://tk0130.github.io/Open-914/#blower) · [Fuel circuit](https://tk0130.github.io/Open-914/#fuelplumbing) | 11 blower and duct parts, 34 fuel system parts |
| [Earlier hanger conflict](https://tk0130.github.io/Open-914/#hangerfit) | Comparison only, omitted from the car |
| [Shift travel](https://tk0130.github.io/Open-914/#shifttravel) · [Original socket](https://tk0130.github.io/Open-914/#shiftoriginal) | 15 estimated positions, no verified gear stops |
| [GA exhaust](https://tk0130.github.io/Open-914/#gaexhaust) | [Exchangers and muffler under the car](https://tk0130.github.io/Open-914/#exhaustfit) / [Rear fuel system](https://tk0130.github.io/Open-914/#fuelrear) |
| [Original master](https://tk0130.github.io/Open-914/#baseline) | 1,389 active solid occurrences |
| [Front wheel and hub](https://tk0130.github.io/Open-914/#wheel) | One wheel, front disc, caliper, splash plate and bearings. See [all four corners](https://tk0130.github.io/Open-914/#running). |
| [GA 2.0 engine](https://tk0130.github.io/Open-914/#engine) | [Crankcase](https://tk0130.github.io/Open-914/#gacase), [rotating assembly](https://tk0130.github.io/Open-914/#crank), [single piston](https://tk0130.github.io/Open-914/#piston), [right bank](https://tk0130.github.io/Open-914/#gabank), [head](https://tk0130.github.io/Open-914/#gahead), [flywheel](https://tk0130.github.io/Open-914/#flywheel) and [powertrain](https://tk0130.github.io/Open-914/#powertrain). Move **Crank** in the piston and crank views. See [design evidence](../ga/README.md) for limitations. |
| [Oil service parts](https://tk0130.github.io/Open-914/#oil) | [Underside](https://tk0130.github.io/Open-914/#oilfit), [pump](https://tk0130.github.io/Open-914/#oilpump), [gears](https://tk0130.github.io/Open-914/#pumppair), [filter](https://tk0130.github.io/Open-914/#oilfilter), [strainer](https://tk0130.github.io/Open-914/#strainer), [temperature sender](https://tk0130.github.io/Open-914/#sender) and [pressure valves](https://tk0130.github.io/Open-914/#pressure). |
| [Body registration](https://tk0130.github.io/Open-914/#corrected) · [New rail section](https://tk0130.github.io/Open-914/#newrail) | [BodyFit.FCStd](../ga/BodyFit.FCStd) combines 24 new or revised solids with 262 positioned parts. [Published dimensions and provisional positions](../ga/README.md#body-registration). |
| [Earlier rear wheel check](https://tk0130.github.io/Open-914/#wheelcheck) · [Rail section](https://tk0130.github.io/Open-914/#railcheck) | [17-part FreeCAD interference assembly](../ga/RearWheelCheck.FCStd). The tire intersects five parts per side at −30′. [Body stations, sources and limits](../ga/README.md#rear-wheel-validation). |
| [Trailing arms](https://tk0130.github.io/Open-914/#arms) · [Pivot conflict](https://tk0130.github.io/Open-914/#armfit) | [Paired arms](../ga/TrailingArms.FCStd) and [registration checks](../ga/README.md#trailing-arms). Static comparison only. |
| [Rear bearing carrier](https://tk0130.github.io/Open-914/#wheelends) · [Hub stack](https://tk0130.github.io/Open-914/#endstack) | [Carrier kit](../ga/WheelEnds.FCStd) and [static checks](../ga/README.md#rear-bearing-carriers). The carrier kit alone omits the arm boxes. |
| [Rear alignment hardware](https://tk0130.github.io/Open-914/#shimkit) · [Shim profiles](https://tk0130.github.io/Open-914/#camshims) | [Bench CAD](../ga/ShimKit.FCStd) and [evidence notes](../ga/README.md#rear-alignment-hardware). Console registration remains open. |
| [Rear spring](https://tk0130.github.io/Open-914/#strut) · [Upper mount](https://tk0130.github.io/Open-914/#struthead) · [Tower](https://tk0130.github.io/Open-914/#strutbearing) | [FreeCAD](../ga/Strut.FCStd) · [STEP](../ga/Strut.step). The free spring and seats are a bench study. |
| [Cabin registration](https://tk0130.github.io/Open-914/#tubfit) · [Car comparison](https://tk0130.github.io/Open-914/#tubcar) · [Seat mounts](https://tk0130.github.io/Open-914/#tubpan) | [813-part FreeCAD assembly](../ga/CabinDrive.FCStd) · [11 STEP parts](../ga/Tub.step). The static fit clears the previous 64 conflicts. The [1 mm tire margin and trial seat position](../ga/README.md#cabin-registration) require a physical survey. |
| [Mounted drivetrain](https://tk0130.github.io/Open-914/#mounted) · [Plate offset](https://tk0130.github.io/Open-914/#mountcompare) · [Cabin interference](https://tk0130.github.io/Open-914/#datumwall) | The 705-piece registration study keeps the outputs aligned with the rear CVs. [FreeCAD](../ga/MountedDrive.FCStd) includes the assembly. [STEP](../ga/Datums.step) contains only the 43 revised parts. [Read the body fit limitations](../ga/README.md#mounting-datums). |
| [Rear mounting study](https://tk0130.github.io/Open-914/#transmount) · [Fork contact](https://tk0130.github.io/Open-914/#tailfit) · [Trunk clearance](https://tk0130.github.io/Open-914/#tailfloor) | Six views use the [revised rear cover and mounts](../ga/README.md#rear-transmission-mounts). Move the gearbox aft to see the right washer contact area. The first zero sample is at 37 mm. Downloads contain the 32 study parts. |
| [Engine support](https://tk0130.github.io/Open-914/#carrier) · [Drivetrain trial](https://tk0130.github.io/Open-914/#mountfit) · [Rim clearance](https://tk0130.github.io/Open-914/#wallfit) | Move the engine and gearbox aft from 0 to 123 mm. The upper limit registers the case to the trial plates and disconnects the CV joints. All seven support views download the separate [carrier study](../ga/README.md#engine-support). |
| [Air cooling study](https://tk0130.github.io/Open-914/#cooling) · [Engine trial](https://tk0130.github.io/Open-914/#airfit) · [Body conflict](https://tk0130.github.io/Open-914/#airspace) | The [56 cooling parts](../ga/README.md#air-cooling) are separate from the installed car. Explode the body conflict view to pull the firewall and tunnel forward. These views download Cooling only. |
| [Oil cooler](https://tk0130.github.io/Open-914/#cooler) | A separate study in local coordinates. The trial core intersects the [firewall and bulkhead](../ga/README.md#oil-cooler). The two download links in this view point to the standalone cooler. |
| [Cam to valves](https://tk0130.github.io/Open-914/#timing) | [Camshaft](https://tk0130.github.io/Open-914/#camshaft), [gears](https://tk0130.github.io/Open-914/#camgears), [tubes](https://tk0130.github.io/Open-914/#pushrods), [one lifter and rod](https://tk0130.github.io/Open-914/#follower), [rocker shafts](https://tk0130.github.io/Open-914/#rockerarms) and [installed rockers](https://tk0130.github.io/Open-914/#rockerfit). [Static study](../ga/README.md#camshaft-to-rocker-arms) with estimated cam profiles. |
| [Valve gear](https://tk0130.github.io/Open-914/#valves) | [Chambers](https://tk0130.github.io/Open-914/#chambers), [intake](https://tk0130.github.io/Open-914/#intake), [exhaust](https://tk0130.github.io/Open-914/#exhaust) and [keeper pair](https://tk0130.github.io/Open-914/#locks). See [section drawings and assumptions](../ga/README.md#valves-and-springs). |
| [Drivetrain](https://tk0130.github.io/Open-914/#drivetrain) | [Transaxle](https://tk0130.github.io/Open-914/#transaxle), [differential](https://tk0130.github.io/Open-914/#diff), [clutch](https://tk0130.github.io/Open-914/#clutch), [drive axle](https://tk0130.github.io/Open-914/#shaft), [CV joint](https://tk0130.github.io/Open-914/#cvjoint), [ball cage](https://tk0130.github.io/Open-914/#cvcore), [hub](https://tk0130.github.io/Open-914/#rearhub), [wheel bearing](https://tk0130.github.io/Open-914/#rearbearing) and [rotor fit](https://tk0130.github.io/Open-914/#rearfit). See the [210-solid study](../drive/) for estimated sections and missing components. |
| [Floor and controls](https://tk0130.github.io/Open-914/#lower) | [Pedals](https://tk0130.github.io/Open-914/#pedals), [boards](https://tk0130.github.io/Open-914/#boards), [side shift](https://tk0130.github.io/Open-914/#shifter), [tunnel](https://tk0130.github.io/Open-914/#tunnel), [parking brake](https://tk0130.github.io/Open-914/#handbrake) and [seat rails](https://tk0130.github.io/Open-914/#runners). See [placement and limits](../controls/). |
| [Door release](https://tk0130.github.io/Open-914/#release) | [Passenger pull](https://tk0130.github.io/Open-914/#grab) and [crank](https://tk0130.github.io/Open-914/#winder) |
| [Through the windshield](https://tk0130.github.io/Open-914/#dashglass) | Inspect the [hood without glazing](https://tk0130.github.io/Open-914/#dashback) and [lower windshield strip](https://tk0130.github.io/Open-914/#dashstrip). See [visibility results](../cabin/README.md#windshield-sightlines). |
| [Injector and seals](https://tk0130.github.io/Open-914/#injector) | [Rail alignment](https://tk0130.github.io/Open-914/#injection) and [regulator](https://tk0130.github.io/Open-914/#fuelreg). Bench only. |
| [Heater connections](https://tk0130.github.io/Open-914/#flowfit) | [Explode the air path](https://tk0130.github.io/Open-914/#heaterflow) with open end plates and revised J-pipes. |
| [GA induction](https://tk0130.github.io/Open-914/#breathing) | Inspect the [runner pair](https://tk0130.github.io/Open-914/#induction), [retainers](https://tk0130.github.io/Open-914/#retainer) and [throttle body](https://tk0130.github.io/Open-914/#throttle). The [revised return hose](https://tk0130.github.io/Open-914/#loopfit) clears the intake. |
| [Air cleaner](https://tk0130.github.io/Open-914/#airbox) | [Auxiliary air circuit](https://tk0130.github.io/Open-914/#idleair), [cold-start feed](https://tk0130.github.io/Open-914/#coldstart) and [throttle linkage](https://tk0130.github.io/Open-914/#linkage). |
| [Earlier heater trial](https://tk0130.github.io/Open-914/#branches) | [Check interfaces](https://tk0130.github.io/Open-914/#branchfit) with the fan, engine bar, J-pipes and exchanger plates. The trial has gaps and overlaps. |
| [D-Jet distributors](https://tk0130.github.io/Open-914/#fuelrails) | Both rails, test plug and sealing ring on the bench. See [assumptions](../ga/README.md#d-jet-fuel-distributors). |
| [Cabin fittings](https://tk0130.github.io/Open-914/#cockpit) | [Dashboard](https://tk0130.github.io/Open-914/#dashboard), [carrier and controls](https://tk0130.github.io/Open-914/#dashpanel), [instruments](https://tk0130.github.io/Open-914/#instruments) and trim on the [driver](https://tk0130.github.io/Open-914/#doorleft) and [passenger](https://tk0130.github.io/Open-914/#doorright) doors. [89 parts and fit notes](../cabin/) |
| [Driver seat](https://tk0130.github.io/Open-914/#driver) | Eleven solids. Inspect the [continuous fiberglass shell](https://tk0130.github.io/Open-914/#shell), [foam pads](https://tk0130.github.io/Open-914/#padding) and [upholstery](https://tk0130.github.io/Open-914/#trimseat). See both seats in the [open cabin](https://tk0130.github.io/Open-914/#interior). |
| [Cowl and air intake](https://tk0130.github.io/Open-914/#cowl) | Grille panel and air trough. Check the [installed transition](https://tk0130.github.io/Open-914/#cowlfit) and [section comparison](../windshield/cowl.png). |
| [Windshield surround](https://tk0130.github.io/Open-914/#surround) | Inspect the [left corner](https://tk0130.github.io/Open-914/#post) where the painted header, bright reveal and seal meet. Explode the surround to expose the A-post rails. |
| [Windshield and trim](https://tk0130.github.io/Open-914/#windshield) | Eight pieces. Compare the [installed profile](https://tk0130.github.io/Open-914/#glassfit) and [before and after sections](../windshield/README.md). The seal depth is estimated. |
| [Domed signal lens](https://tk0130.github.io/Open-914/#signal) | US indicator lens with internal prisms, two screw recesses and an oval mounting rim. |
| [Front trunk](https://tk0130.github.io/Open-914/#frontpan) and [rear trunk](https://tk0130.github.io/Open-914/#rearpan) | Inspect the floor edges and wheelhouses. Compare the [footwell](https://tk0130.github.io/Open-914/#footwell) and [door posts](https://tk0130.github.io/Open-914/#sillshell) with the [drawings, photos and station checks](../seams/). |
| [Body and fittings](https://tk0130.github.io/Open-914/#body) | 371 components including the [118-piece structure](https://tk0130.github.io/Open-914/#structure), panels, roof, glass, seals, trim, lights and mirrors |
| [Removable targa top](https://tk0130.github.io/Open-914/#targa) | Nine components. Inspect the [underside](https://tk0130.github.io/Open-914/#roofunder) or the [assembled roof and glass](https://tk0130.github.io/Open-914/#roofline). |
| [Left front brake](https://tk0130.github.io/Open-914/#discfit) | Separate the [fixed caliper](https://tk0130.github.io/Open-914/#caliper), pads, pistons and [splash plate](https://tk0130.github.io/Open-914/#splash). Also inspect the [wishbone bushings](https://tk0130.github.io/Open-914/#pivots). |
| [Front axle and steering](https://tk0130.github.io/Open-914/#frontaxle) | The [front suspension](https://tk0130.github.io/Open-914/#suspension) and [spindle](https://tk0130.github.io/Open-914/#spindle) views show how the bearings, stub axles, wishbones and struts fit together. |
| [Steering](https://tk0130.github.io/Open-914/#steering) | Follow the [steering wheel](https://tk0130.github.io/Open-914/#handwheel), [column](https://tk0130.github.io/Open-914/#column), [universal joint](https://tk0130.github.io/Open-914/#universal) and [rack](https://tk0130.github.io/Open-914/#rack). Inspect the [installed shaft](https://tk0130.github.io/Open-914/#columnfit) through the bulkhead and pan. |
| [Rocker covers](https://tk0130.github.io/Open-914/#rockers) | [Left](https://tk0130.github.io/Open-914/#leftsill) and [right](https://tk0130.github.io/Open-914/#rightsill) longitudinal assemblies with 36 components per side. Use Explode to inspect the fasteners and [jack receiver](https://tk0130.github.io/Open-914/#jackpoint). |
| [Engine access lid](https://tk0130.github.io/Open-914/#hatch) | 24 parts. Inspect the [hinges and springs](https://tk0130.github.io/Open-914/#hatchunder) and the [rain tray](https://tk0130.github.io/Open-914/#rain). |
| [Rear bumper](https://tk0130.github.io/Open-914/#rearbumper) | Six parts including the lower valance. Inspect the [inside](https://tk0130.github.io/Open-914/#bumperback) for guard studs and mounting bridges. |
| [Rear fenders and trunk](https://tk0130.github.io/Open-914/#trunk) | 41 parts including the [rear quarters](https://tk0130.github.io/Open-914/#quarters), [lid and inner frame](https://tk0130.github.io/Open-914/#deck), lamps and bumper |
| [Front fenders and hood](https://tk0130.github.io/Open-914/#nose) | 55 parts including the [two front fenders](https://tk0130.github.io/Open-914/#wings), lamps, moving covers, fixed eyebrows and bumper |
| [Front bumper](https://tk0130.github.io/Open-914/#bumper) | Seven parts including both US guards, two horn grilles and the lower valance. Inspect the [turn signal detail](https://tk0130.github.io/Open-914/#corner) where the rubber cap meets the fender. |
| [Front corner](https://tk0130.github.io/Open-914/#front) | One integral disc and hub plus 24 inner and 17 outer bearing pieces per side |
| [Rear corner](https://tk0130.github.io/Open-914/#rear) | One disc and two retaining screws per side |
| [Curved skins](https://tk0130.github.io/Open-914/#skins) | 16 separate photo-based body surfaces in a separate study frame |
| [38 mm](https://tk0130.github.io/Open-914/#seal38) and [40 mm](https://tk0130.github.io/Open-914/#seal40) seal studies | Two mutually exclusive options, each with three components per side |
| [Rear height study](https://tk0130.github.io/Open-914/#rearalt) | Two alternative 79.5 mm discs in place of the 72.5 mm pair |
| [Trunk roller](https://tk0130.github.io/Open-914/#roller), [driver seat](https://tk0130.github.io/Open-914/#seat) and [seat foam](https://tk0130.github.io/Open-914/#foam) | One existing solid and two original scan meshes retained in local coordinates |

### What the files represent

* **FreeCAD** contains 1,422 entries in switchable groups. It opens with 1,389 visible solids and 33 hidden references or alternatives. Display one study at a time. The closed body combines [the reviewed vehicle](../review/chassis/Vehicle/Vehicle.FCStd) with [the front fender revision](../fenders/README.md), which replaces 19 solids and adds two fixed eyebrows. The [rear revision](../rear/README.md) replaces both quarters, the lid skin, its inner pressing and the bumper top. The [late roof](../targa/README.md) replaces seven components and adds two rear seal retainers. The [wheel, seat and signal revision](../fitments/README.md) adds 28 wheel and 12 seat components, replaces both front lenses and shortens the rocker covers at the rear wheel openings. The [windshield revision](../windshield/README.md) replaces the pane, bonding envelope, three trim runs and three joint sleeves. The [new frame](../windshield/README.md#windshield-surround) replaces the hollow box and three regions of the main seal and adds the left and right retaining strips. The cowl skin, air trough and glass ledge use the same reference surface for installation checks. The [lid and bumper study](../tail/README.md) supersedes the rear pad, updates 19 other existing solids and adds the seven grille letters, two spring bars and latch hook. The [rocker revision](../rockers/README.md) supersedes the shortened covers, seats both jack caps, revises four mating flanges and adds 58 fastener components. Each occurrence has a CADCategory property. The [curved panels](../review/outer/Outer.FCStd) need registration and interface checks before replacing the body panels. Prior revisions, cutaways and motion poses remain in their source folders.
* The [cabin study](../cabin/) adds 89 solids. The [controls study](../controls/) updates the tunnel, two window cranks and their rosettes, then adds 69 more solids. It locates the existing seats at X 598, Y ±337.5, Z 146 over the hinge pairs. These are provisional placement coordinates for the seat model origins.
* The [front axle study](../axle/README.md) adds 145 solids and revises the pan to clear the steering shaft. The assembly is shown straight ahead. No suspension movement or steering travel has been verified.
* **STEP** contains all 1,389 active solids with unique labels. The [export script](compact.py) shares identical point and direction definitions without rounding coordinates. The generator reopens the compacted file for validation and checks a byte-for-byte gzip round trip. Unpack the repository download once before import. The STEP button in the browser viewer decompresses it automatically. Each occurrence represents one geometric component. Both sides and all individual bearing rollers count separately. These counts differ from the [BOM](../../bom/README.md), which includes unmodeled parts and variant rows.
* **Browser** includes 3,768 entries, comprising 30 [matched Koni damper solids](../ga/README.md#koni-dampers), 98 [late brake circuit solids](../ga/README.md#brake-circuit), 41 [brake supply and pushrod solids](../ga/README.md#brake-hydraulics), 132 [rear wheel, brake and parking linkage studies](../ga/README.md#rear-brake-installation), 24 [rear caliper solids](../ga/README.md#rear-caliper-trial), 23 [rear brake and comparison solids](../ga/README.md#rear-brake-hardware), 19 [rear mount and crown variants](../ga/README.md#outer-mount-fit), 14 [rear pivot pieces](../ga/README.md#rear-pivot-fit), 385 [loose service parts](../catalog/index.md), 20 [GA exhaust and heater variants](../ga/README.md#ga-exhaust-joints), four [port section solids](../ga/PortSection.step), four [GA pivot variants](../ga/README.md#ga-service-access), 12 [GA retainer and bearing variants](../ga/README.md#ga-retaining-wires), two [tube opening sections](../ga/TubeSection.step), 14 [GA housing and rocker variants](../ga/README.md#ga-rocker-housing), 36 [GA rocker variants](../ga/README.md#ga-rocker-linkage), 92 [inclined GA valve, case and tube variants](../ga/README.md#ga-inclined-valves), 56 [GA cylinder stack and hardware variants](../ga/README.md#ga-head-stud-grid), 46 [GA service passage and shaft variants](../ga/README.md#ga-head-passages), 20 [GA rocker box and installation variants](../ga/README.md#ga-stamped-rocker-boxes), one [timed GA cam](../ga/README.md#ga-valve-motion), 53 [GA cooling and service parts](../ga/README.md#ga-bank-cooling-and-services), 16 [revised GA bank parts](../ga/README.md#ga-cylinder-bank-registration), 27 [alternate breather and intake parts](../ga/README.md#ga-breather-and-intake-fit), 1,422 master items, 24 oil cooler parts, 56 air cooling parts, 38 carrier and firewall parts, 32 rear support parts, 43 revised mounting parts plus 11 revised cabin parts, 12 rear spring and mount parts, 24 body trial parts, 21 rear alignment kit items, 20 rear carrier parts, 34 trailing arm parts, 8 [rear mount alternatives](../ga/README.md#rear-mount-study), 18 [rear hardware solids](../ga/README.md#rear-suspension-hardware), 25 [rear stabilizer occurrences](../ga/README.md#rear-stabilizer), 16 [front seal and gutter pieces](../ga/README.md#front-trunk-seals), 16 [damper pieces](../ga/README.md#boge-rear-dampers), 23 [front hood and drain pieces](../ga/README.md#front-lid-hardware), 15 [lock, cable and spring pieces](../ga/README.md#lower-hood-lock), 20 [cross panel and latch components](../ga/README.md#front-cross-panel), 15 [front trunk floor, lamp well and cable pieces](../ga/README.md#front-trunk-floor-and-lamp-wells), 45 [headlamp and pivot pieces](../ga/README.md#headlamp-mounts-and-travel), ten [spare wheel and towing pieces](../ga/README.md#front-tow-bracket-and-spare-wheel), 43 [fuel tank and mounting pieces](../ga/README.md#fuel-tank-and-filler), 41 [front compartment service parts](../ga/README.md#front-compartment-services), 13 [revised bar and mount parts](../ga/README.md#installed-engine-and-gearbox-supports), 43 [external wiper and circuit parts](../ga/README.md#wiper-sweep-and-front-circuits), 47 [rear service parts](../ga/README.md#rear-services), 62 [exhaust and filter solids](../ga/README.md#ga-exhaust-and-fuel-filter), 27 [rear connection solids](../ga/README.md#rear-connections-and-shift-travel), 64 [revised exhaust and pump solids](../ga/README.md#ga-hanger-and-pump-hardware), one [windshield strip](../ga/README.md#windshield-and-instrument-hood), four [fuel distributor pieces](../ga/README.md#d-jet-fuel-distributors), 36 [injector and pressure regulator pieces](../ga/README.md#ga-injectors-and-regulator), 16 [revised heater parts](../ga/README.md#heater-air-path), 73 [inclined plug, breather and vapor system solids](../ga/README.md#ga-inclined-spark-plugs), 97 [ignition and vacuum solids](../ga/README.md#ga-ignition-and-vacuum), 14 [fuel loop pieces](../ga/README.md#ga-fuel-loop), 28 [air cleaner and control parts](../ga/README.md#ga-air-cleaner-and-controls), 30 [induction and throttle parts](../ga/README.md#ga-induction), ten [lower heater components](../ga/README.md#lower-heater-branches) and two [revised hinge arms](../ga/README.md#hinge-profile), as reduced meshes with per-part position quantization. The [standalone viewer](../../viewer/index.html) works offline after downloading the viewer directory and opening index.html in a modern browser with WebGL 2 and DecompressionStream support. The smaller STL provides a single-color GitHub preview of only the active set. [Triangle ranges](preview-index.json) identify every component in the STL.
* **Positioning** uses millimeters. Axle stations are X −510 and 1940 with static Z 150. Wheel centers are Y ±671.5 front and ±691.5 rear. The rotor and wheel mounting faces coincide at Y ±711.5 and ±731.5 respectively. **Rear wheel clearance is unresolved.** See the [interference report](../fitments/README.md#wheels-and-brakes). The [brake notes](../discs/README.md) and [bearing notes](../front-bearings/README.md) identify the measured or published inputs and assumptions. No complete vehicle clearance or factory tolerance validation has been performed. Do not use display meshes for measurement or fabrication.

[![Seat shell, foam, covers and exploded view](../fitments/seat-layers.png)](https://tk0130.github.io/Open-914/#driver)

### Rebuild and check

From the repository root, use FreeCAD 1.1 with NumPy, a separate Python with NumPy and fast-simplification 0.2.0, Blender 3.5 for the lightweight STL and Node.js for the tracker tests. The build reads the checked-in source documents, seat archives, [display settings](body-display.json) and BOM. Update the expected counts in the generators and checks when extending the assembly.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
# First build the hatch and bumper as described in cad/tail/README.md.
# Generate Rockers.FCStd and the standalone STEP per cad/rockers/README.md.
# Rebuild Bucket.FCStd using cad/fitments/README.md.
# Generate the standalone front axle as described in cad/axle/README.md.
& $fc cad/cabin/assembly.py
& $fc cad/controls/assembly.py
& $fc cad/drive/assembly.py
& $fc cad/drive/sections.py
python cad/drive/drawing.py
# Generate Seams.FCStd and Seams.step per cad/seams/README.md.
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
& $fc cad/master/make_master.py step
& $fc cad/ga/check.py
& $fc cad/ga/cooler_space.py
& $fc cad/ga/cooling_space.py
python cad/ga/cooling_plate.py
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
python cad/fitments/exchange.py GA20 ValveDrive Lubrication Open914
& $fc cad/drive/check.py
& $fc cad/controls/check.py
& $fc cad/cabin/check.py
& $fc cad/cabin/measure.py
& $fc cad/seams/audit.py
& $fc cad/seams/stations.py
& $fc cad/axle/fit.py
& $fc cad/axle/clearance.py
python cad/fitments/exchange.py Drivetrain Open914
python cad/fitments/exchange.py FrontAxle Open914
& $fc cad/axle/surfaces.py
& $fc cad/rockers/check.py
& $fc cad/tail/fit.py Hatch
& $fc cad/tail/fit.py Bumper
python cad/fitments/exchange.py Hatch Bumper Open914
& $fc cad/tail/surfaces.py
& $fc cad/fitments/audit.py vehicle
python cad/fitments/exchange.py Road Bucket Signals Open914
& $fc cad/windshield/audit.py
# For a fresh build, generate standalone comparison files as described in cad/windshield/README.md.
python cad/fitments/exchange.py Windshield Open914
python cad/fenders/mass.py
python cad/rear/mass.py
& $fc cad/rear/surfaces.py
python cad/targa/interchange.py mass
& $fc cad/targa/interchange.py surfaces
& $fc cad/master/tessellate.py
python cad/seams/collect.py
python cad/master/pack.py
blender --background --factory-startup --python-exit-code 1 --python cad/master/pack.py -- --stl
python scripts/verify.py
python cad/master/browser-test.py
```

Open `build/master-test.html` in a WebGL 2 browser to exercise picking, hiding, search, isolation, view counts and the explode slider. The header reports the result.

For the adaptive volume checks in [the fender guide](../fenders/README.md), use Python with OCP bindings. The generator reopens the native document and checks each STEP solid after export. Offline tests compare the saved documents, mesh payloads, preview ranges and part keys. The public GitHub Pages branch `codex/914-viewer` serves only the contents of [viewer](../../viewer). Publish that directory as the root of the Pages branch after updating the models.
