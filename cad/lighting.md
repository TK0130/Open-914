# R09 · US exterior lighting and mirrors

[Combined FreeCAD](chassis.FCStd) · [Lighting FreeCAD](lighting.FCStd) · [Lighting STEP](lighting.step) · [Closed headlamps](headlights-closed.step) · [Raised headlamps](headlights-raised.step) · [BOM mappings](lighting-manifest.json)

The complete assembly shows the lamps stowed. The two headlamp STEP files include the revised F07 pockets and revised E07 lids in the same vehicle coordinates. Substitute one position at a time. In the complete native file, toggle **LampPodsModule**, **LampDrivesModule**, **FrontSignalsModule**, **RearLightsModule** and **DoorMirrorsModule**. E07 stays in LidsModule and F07 in FrontModule.

## Evidence and confidence

| Feature | Basis | What still needs measurement |
|---|---|---|
| Beam envelope | [SAE J571d, figure 1](https://law.resource.org/pub/us/cfr/ibr/005/sae.j571.1976.pdf#page=3) provides a dimensioned 7-inch reference. The [US catalog](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=444) specifies the 60/50 W sealed beam after the 1973 change. | Check the installed lamp manufacturer, terminal indexing, aiming pads and reflector profile. The published drawing postdates the car and is a dimensional cross-check. |
| Pocket and lift | The [1974 raised front view](https://www.vertexautosales.com/used-vehicle-1974-porsche-914-c-85.htm), [closed view](https://smclassiccars.com/porsche/719777-1974-porsche-914-140hp-20l-removable-hard-top-leather-interior.html) and [original carriers](https://www.ebay.com/itm/374919931043) show the surround, cross tube, pressed webs and rear opening. The workshop 776 mm reference locates the two pocket walls. | Survey both bearing centers, motor face and bolt circle, rod length, stops, cover contour and clearances independently. |
| Signals and markers | [PET 905-05](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=449), [US amber lens](https://914rubber.com/front-turn-signal-lens-amber), [lens fluting](https://patrickmotorsports.com/products/bod91463193411), [original pan](https://www.ebay.com/itm/405143431266) and [marker kit](https://914rubber.com/914-side-marker-diy-kit-amber) establish the arrangement. | The aperture, seal, lens and hole locations inherit estimated E01 geometry. Capture full-size outlines. |
| Rear lamps | The [gridded photograph](https://cimg8.ibsrv.net/gimg/rennlist.com-vbulletin/1200x1600/img_20220926_103035485_bf1709be628611ef338ef07da11f57694c5b5593.jpg) shows a roughly 16 inch projected width, just over four inches in height and four optical sections. The [back of the housing](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/1118244-914-rear-tail-lights.html) shows the wrap and rear mounting arrangement. | Perspective, lens height above the mat and corner curvature limit scaling. Check the tangent, end return and stud spacing against an original housing. |
| Mirrors | [PET 809-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=358), [mirror variants](https://www.p914.org/p914_mirrors_side.htm) and [housing photos](https://www.design911.co.uk/porsche/914-1970-76/genuine-porsche-and-reproduction-mirrors-and-parts/) inform the late stem, shaped back, separate pad and glass. | Verify door insert pitch, aim, glass contour and convex radius. This build includes the optional right mirror. |

## Sealed beams and lifting mechanism

![Exploded right headlamp](../docs/headlamp.png)

L01 uses a 178 mm outside diameter within the drawing's A range of 175.82–178.58 mm, a 168 mm lens root within D, a 9.52 mm flange dimension E and a spherical front radius T of 152.4 mm. The modeled rear projection is 75 mm, inside the 88.9 mm F limit. The three blade sections use 7.72 by 0.76 mm. Their location is estimated. L02–05 separate the three-ear retaining ring, pierced bucket, surround with side cheeks and hinged carrier. The ring uses the through-1974 PET position. The optical pattern, hidden hardware and adjuster details remain open.

![Crank, rod and bearing assembly](../docs/lift.png)

The [factory layout](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=443), [actuator photos](https://www.rixaircooled.com/store/p82/914_Headlight_Push_Rod.html) and [manual knob and motor view](https://www.theautopian.com/the-porsche-914s-pop-up-headlights-had-a-grisly-secret/) guide L06–13. Each side has its own crank, rod, two sleeves, inboard and outboard journals, motor case and manual knob. The model covers the external drive. The electrical circuit, gear train, seals and travel stops remain unmodeled.

The [parameter file](lighting-dimensions.json) gives the assumed pivot and drive locations in millimetres. X points aft, Y right and Z up. The raised angle is an estimated 60°. With the rod ends aligned at each dead centre, the crank radius is half the difference between the two motor-to-rocker distances. The rod length is half their sum. This gives about 38.61 mm and 152.68 mm respectively. A circle intersection at each crank angle locates the moving joint. The lid, beam, carrier and upper sleeve rotate together.

The [nine recorded positions](lift-checks.json) cover the outward stroke. Both sides are tested stowed and raised. Intermediate positions use the right-hand mirrored geometry. The first trial caught the rear lid fold contacting the bracket shoulders partway up. The revised shoulders clear the sampled positions at the project's 0.01 mm³ common-volume threshold. The tests do not establish continuous clearance, physical end stops, minimum operating gap or motor torque.

## Sheet metal and light housings

![Front lens, gasket, pan and round side lamp](../docs/signals.png)

* F07 gains the shaft register and three adjustment slots. E07 has a set-back, folded trailing edge. The revised lid-to-hood seam and hinge mounting heights need a direct survey.
* E01 and L14–18 share the front signal center, marker bore and fixing pitch. The oval pan follows the curved wing's local tangent. The amber lens has two recessed screw seats and longitudinal ribs. The side lamp uses separate horizontal body holes and vertical lens seats.

![Right rear housing and US lens](../docs/tail-lamp.png)

The [grid observations](rear-lens-survey.json) record the reference pixels for both lenses. I treated each numbered square as an inch and interpolated within adjacent grid lines to compensate for changing scale across the image. The two projected widths are approximately 411 and 418 mm. The lamp sits above the mat and the camera is off axis, so these are scale estimates. The paired observations come from one photo. They do not provide independent validation.

| Distance from the inboard lens edge | Upper lens estimate | Lower lens estimate | R09 |
|---|---:|---:|---:|
| Reverse boundary | 70 mm | 70 mm | 70 mm |
| Second boundary | 140 mm | 139 mm | 140 mm |
| Outboard turn boundary | 269 mm | 270 mm | 269 mm |
| Projected width with wrap | 411 mm | 418 mm | 416 mm |

R04 has four reinforced mounting lands per side. E02 has an enlarged relief through the upper shoulder for the lens return. L19 includes socket openings, four mounting studs and dividers. L20 and L21 represent the clear reverse and red wraparound regions of **one** lens per side. The cavity walls, lens ribs and reflector surfaces are simplified. No beam pattern or luminous intensity has been calculated.

![Exploded right door mirror](../docs/mirror.png)

E03 has two holes per door aligned with the formed pad and countersunk foot. L22–26 include the pad, pedestal, pivot, hollow housing, rim and glass. The left glass is flat. A shallow cylindrical curve approximates the optional convex passenger glass. The arm uses a circular section swept through a tangent bend. The generator checks the span from the two-hole foot to the swivel so that a partial shape cannot pass as a complete arm. The right mounting pad is an additional instance for that option. The catalog quantity is preserved.

## Reproduction and limits

Follow the [build order](rear.md#build-order). Rebuild front, rear and exterior after changing their interfaces. Run [lighting.py](lighting.py) last. Use `--trial` to test isolated STEP exchange in the ignored build folder or `--check` to test installed and moving geometry without replacing released models. The normal build reopens the native and STEP outputs. [Verification](../scripts/verify.py) also checks link lengths, group membership and catalog links.

The [BOM](../bom/README.md) marks 30 additional catalog rows as studies. It keeps the complete headlamp assemblies P444-02 and P444-09 open because components are still missing. Parts without a printed number retain their source occurrence. The [survey sheet](../docs/survey.md) records outstanding measurements. Do not use this study to cut panels, drill a door, aim lamps, establish mirror coverage or certify road equipment.
