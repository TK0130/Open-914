# R08 · Glass, manual regulators and exterior trim

[Complete FreeCAD](chassis.FCStd) · [Complete STEP](chassis.step) · [Glazing module](glazing.FCStd) · [Module STEP](glazing.step) · [Regulators STEP](regulators.step) · [Catalog mappings](glazing-manifest.json)

The 1974 US study has six clear panes, including a laminated windshield and a plain rear window. Tinted panes, a heated rear window and other trim finishes remain alternatives. The bright targa mouldings and dark facings represent one optional appearance package. Verify the options and markings on the actual car.

In the complete FreeCAD file, use **Fit all** and toggle **FixedGlassModule**, **DoorGlassModule**, **RegulatorsModule**, **WeatherstripsModule** or **BrightworkModule**. The standalone file uses the same group names without the Module suffix. Glass is shaded blue for identification in the previews. The inboard door pressing and windshield layers are separated only in the detail views. The CAD retains installed coordinates.

## Windshield and backlight

![Windshield stack with trim joints](../docs/windshield.png)

[PET 805-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=333) distinguishes two catalog occurrences for clear laminated glass. G01 represents both P334-27 for GA and the unnumbered P334-30 for EC. The tracker links both rows to a single shape and leaves the non-US tempered row excluded. G02 and G08 represent the bonding beads within their respective sealing kits. Other kit contents remain unmodeled.

The windshield and [U03–04](upper.md) share the same outline construction. The glass has a shallow cylindrical crown across the car. Its projected perimeter uses short chords to stabilize STEP exchange along the curved edge. The estimated 6 mm thickness is a normal offset in the local frame plane. The 12 mm bow and bond depth need measurement. G03–06 separate the three reveal strips, two corner connectors and upper splice. The [installed upper corner](https://www.europeancollectibles.com/vehicles/1249/1974-porsche-914-2-0) and [loose trim set](https://www.aasesales.com/products/d8i-101510) inform the part breaks and overlaps. The retaining clips are outstanding.

![Rear glass and exterior sail trim](../docs/backlight.png)

The [U09–10 seat](upper.md) supplies the rear glass plane, opening height and virtual corner diagonal. G07–09 model a radiused pane, seal and two setting blocks. Check the actual taper and corner radii before specifying glass. [PET 810-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=363) and the [rear three-quarter photo](https://smclassiccars.com/other-makes/717121-1974-porsche-914-20-convertible-blue-rwd-automatic-20.html) show the relative locations of the targa bar strip, curved edges and lower sail mouldings. G40–44 follow the inclined U12 faces and U07 crown. Several four-cylinder option rows have no printed number. The register preserves those blanks.

## Door glazing and seals

![Window in guides with the inner door panel offset](../docs/door-glass.png)

* G10–13 separate each fixed triangle, moving window, setting rubber and divider cap. The [triangle seal photograph](https://914rubber.com/triangle-window-seal-set-for-porsche-914-1) shows the L section. [PET 805-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=335) identifies the late item 18 pane and lower sash assembly. G32 uses that same row.
* G14–17 model front and rear guide channels with separate liners and slotted metal feet. The runs turn down inside the door. [PET 804-10](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=330) shows the later channels at positions 15–18. G18–20 add the pierced outer retainer, scraper blade and inner belt felt.
* G35–39 and G45 cover the nested door perimeter seals, forward roll-bar strips, windshield header and pillar runs and the rear roof seal. G38 and G45 share one [1974-on header seal](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=368) record. The side roof seals remain with E13. Seal profiles are uncompressed approximations. Corner joints, drainage and seal compression need a physical survey.

## Manual window lifts

![Right side scissor lift with the sash track](../docs/regulator.png)

The [1973-on illustration](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=328) shows a hand crank and crossed arms. The English catalog describes the assemblies as “Power windows”. P329-06 and P329-07 retain that source wording. The [AASE regulator photos](https://www.aasesales.com/products/f1o-118480) show the toothed sector, pierced bridge, long arm and crossing lever. The [second teardown view](https://airboxer.com/parts.html) shows the pivot layout. E04 gains a formed spindle boss, rear relief, fixing hole and two adjustment slots in the upper return. These details are estimates based on the existing [bare door](exterior.md) and the lift layout.

G21–30 separate the bracket, toothed sector, arms, pivots, drive boss and three rollers within each service assembly. G31 is the stationary track, G33 the crank and G34 the escutcheon. The [regulators STEP](regulators.step) includes 13 solids per door. The moving sash channel G32 stays with the glazing. The mechanism is shown raised. Gear pitch, pinion teeth, counterbalance springs, stops, hardware and dynamic clearance remain unresolved. The shapes cannot predict hand effort or window travel.

## Rebuild and limits

Run the [build sequence](rear.md#build-order). The [dimensions](glazing-dimensions.json) also drive the revised [door pressing](exterior.py). Rebuild that module first when changing the crank or guide locations. [glazing.py](glazing.py) checks each new part against the other new parts and the six preceding modules. Use `--check` for intersections or `--trial` for an isolated STEP comparison in the ignored build folder.

The 80 solids cover 50 catalog occurrences. Subcomponents within a service assembly do not increase the purchase quantity. Passing the [numerical checks](detail.md) establishes digital consistency only. All new dimensions are estimated. Record [measurements](../docs/survey.md) before making templates, ordering glass, drilling, forming sheet metal or relying on these parts for visibility, retention or weather sealing.
