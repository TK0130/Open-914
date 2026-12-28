# 914 service parts by number

[December 27 review and measurements still needed](review-2026-12-27.md)

[Review each number and its PET pages](index.md) · [Hex bolts](https://tk0130.github.io/Open-914/#pethexbolts) · [Washers](https://tk0130.github.io/Open-914/#petwashers) · [O-rings](https://tk0130.github.io/Open-914/#petorings) · [Flat seals](https://tk0130.github.io/Open-914/#petsealrings)

![Three review trays of hardware and seals](review.png)

**Image reference CAD.** These are individual nominal geometry studies. Each tray has one entry per distinct part number with its PET occurrences recorded in FreeCAD and searchable in the browser. Positions in the tray have no vehicle meaning. Some kit lists span several engines including the 914-6. A matching callout does not establish applicability, material, finish, tolerance, grade, supersession, vehicle quantity or interchangeability. The vehicle master does not include these trays.

## Evidence

On 27 December 2026 the [online Porsche US PET 570](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf) matched the pinned 24 July 2017 edition by SHA-256. Re-extraction from the download reproduced all 6,707 records across ten groups after normalizing line endings. [Each occurrence](index.md) links to its own PDF page. The model inputs use the number and dimension callout together. Dimensions are in mm.

### Rear wheel bearing and axle hardware

[Explode the bearing](https://tk0130.github.io/Open-914/?v=98#petrearbearing) · [Inspect the nut and CV screw](https://tk0130.github.io/Open-914/?v=98#petaxlehardware) · [Inspect the stabilizer mount](https://tk0130.github.io/Open-914/?v=98#petrearsupport) · [Left and right fit results](axle-check.json)

![Exploded double-row bearing, threaded castle nut and twelve-point CV screw](rear-axle-review.png)

The [US PET rear axle drawing](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=241) places the bearing at 10 and the CV screws at 31. These are alternatives to existing studies. No additional parts have been installed in the vehicle.

**999 053 035 00 · P242-27.** [Design911](https://www.design911.co.uk/p/porsche-911-rear-wheel-bearing-99905303500/) gives the 42 × 75 × 37 envelope. Its [replacement listing](https://www.design911.co.uk/parts/99905303500/) also links 999 053 034 00. A [914 teardown](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/2459-rear-wheel-bearings.html) describes the split inner race. The [SKF first-generation hub unit section, p. 215](https://cdn.skfmediahub.skf.com/api/public/0941c5affd030090/pdf_preview_medium/0941c5affd030090_pdf_preview_medium.pdf#page=215) guides the two angular-contact rows, cages and seals. SKF's illustration describes a family of bearings. It does not dimension the internals of this Porsche number.

![Aligned radial half-section from the native rear bearing](bearing-section.svg)

[Wheel bearing generator](wheel_bearing.py) · [Native file](RearBearing.FCStd) · [STEP](RearBearing.step) · [Inspection data](RearBearing.json)

* The 37 solids include two staggered rows of 14 balls on a 58.4 pitch circle, two crown cages, three races and two seals with separate metal inserts. Ball size, count, spacing and pitch follow the existing drivetrain study. The 25° contact angle, groove radius of 0.52 ball diameters, cage pockets, seal sections and blends are estimates.
* After STEP reimport the audit checks all 56 race contacts and normal inclinations, the 28 pocket gaps and the two seal interfaces with each race and reinforcement. The two cage volume integrals differ by less than 0.08 mm³. Both directional Boolean differences were empty for each cage. The [exporter](carrier.py) retains the numerical residuals and the cage-specific check.
* [Trial placement](axle_check.py) uses the original bearing centers and aims local +Z outboard. On both sides the [42 mm bore](https://www.mecatechnic.com/en-GB/p/rear-wheel-bearing-for-porsche-914_RS90515) now meets a nominal Ø42 journal. The [914 hub discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/75568-stub-axle-removal-print.html) describes a press fit. Nominal coincident surfaces deliberately omit interference, elastic deformation and preload. Do not machine a hub to this model.
* Both outer rings seat against the carrier and retainer. The adjacent seal faces clear by 0.32. The two half-races meet at 679.75 between shoulders at 661.25 and 698.25. The hub nose is relieved 0.20 from the stub face. All nine tested pairs per side have zero solid overlap. The stepped stub now has a real M20 × 1.5 helical thread through the cross drilling.

**Review the assembled alternative** · [44-part FreeCAD](../drive/RearAxleFit.FCStd) · [STEP](../drive/RearAxleFit.step) · [Native and STEP contact areas](../drive/axle-seats.json)

[RearAxleFit](axle_fit.py) substitutes the 035 00 bearing and 806 00 nut at the right-hand vehicle datums. It includes the carrier, retainer, hub, stub, washer and split pin. The vehicle retains the 034 00 and 806 01 variants. Both studies are unverified. The alternate inboard race touches the stub over only **25.23 mm²**, compared with 140.29 mm² in the installed study. The difference follows from the estimated bearing corner radius and stub shoulder. Measure the flat shoulder diameter, edge radius and race relief before relying on that narrow land.

**893 407 237 · P243-16.** [Allzim](https://store.allzim.com/c-v-joint-bolt-12pt-914-924-944-t-s-s2-968.html) supports M8 × 1.25 × 45 with an 8 mm twelve-point drive. [914Rubber](https://914rubber.com/cv-joint-bolt-m8-x-45) sells a drilled replacement. The trial omits the retrofit safety-wire hole. Head Ø13 × 8, 2 mm plain neck, 0.35 fillet, 4.65 recess depth and the interpretation of drive size across opposite tips are estimates. The [thread and socket checks](axle_hardware.py) sample the helix, twelve tips, twelve valleys and socket floor.

| Length below head | Bridge through joint | Reach beyond receiving face |
| --- | ---: | ---: |
| 45 per PET | 36.90 | 8.10 |
| 48 replacement comparison | 36.90 | 11.10 |

[Febi 03004](https://superparts.pl/sruba-przegubu-m8x48-febi-bilstein-03004-893407237-156214) is also cross-listed under this number. The 48 length is a sensitivity check only. All 16 existing bolt axes have Ø8.56 bridge, Ø8.60 cap, Ø8.60 race and Ø8.16 receiver passages. The receiver is smooth in the model. The 0.094 radial gap to the trial thread crest and the reach calculations establish neither engagement nor bottoming clearance. Check the real tapped depth, underhead relief and any additional locking washer thickness.

The previous bolt head floated 0.11 above the plate and the trial fillet fouled the sharp edge. The 2.25 plate now seats on the 34.15 cap face. Its Ø8.56 through bore opens to Ø9.20 at 45° on the head side. [Kerr Lakeside’s M8 fillet transition table](https://kerrlakeside.com/wp-content/uploads/page35-44metricshcs.pdf#page=3) supplies a comparison envelope for a metric cap screw. The XZN relief remains an estimate. The opposite inner edge has a 0.45 × 45° break to clear the flared cap. Without this second relief, seating the plate caused 0.486 mm³ interference per plate.

![CV screw and cap relief sections](cv-section.svg)

The trial heads now bear on 66.26 mm² each without neck interference. The installed screws also seat at all 16 positions. Gasket and liner occupy the existing 0.50 and 0.43 spaces from the flange to the race and from the race to the cap. These are assembled thickness assumptions. Confirm original layers, any locking washer and the cap profile.

**901 332 806 00 · P242-47.** [Original nut listing](https://www.aasesales.com/collections/porsche-911-axles-steering/products/c6d-104916) supports the number. [Related early axle measurements](https://forums.pelicanparts.com/porsche-911-technical-forum/630453-loose-rear-wheel-bearings-help.html) suggest M20 × 1.5 and 30 across flats. The [DIN 935 high section](https://www.schrauben-lexikon.de/download/tiso_7035.pdf#page=1) overlapped the straight pin by 153.17 mm³ on the old stack. The [DIN 979 M20 limits](https://www.trojansf.co.uk/standards/din-979) and [fine pitch entry](https://www.fasteners.eu/standards/din/979/) support testing the thin form. The selected values are 16 overall, 10 to the slot floor, Ø28 crown and six 4.5 slots. The identification of the Porsche nut with this standard remains provisional.

![Actual thread section and split pin in the low nut](axle-section.svg)

The 3.4 washer now seats at 730, so the nut bears at 733.4. The Ø4.32 cross drilling stays at 747. A full Ø4 gauge clears the slot floor at 743.4 by 1.60, with 0.25 per side and 0.40 to the top of the crown. The stub projects 5.10 beyond the low nut. The separately modeled 01 nut also clears the gauge. All distances are in mm, positive outboard from the car center.

The low nut and stub threads have a chosen start angle at the seated position. Both left and right Boolean checks show zero common solid with the pin or shaft. A line parallel to the axis at radius 9.5 crosses alternating male and female lands at 1.5 pitch. Its minimum axial clearance is about 0.029. This is one static thread phase. The 01 nut retains a smooth bore. No torque, indexed alignment under load or hardware substitution is validated. The low nut STEP volume quadrature differs by 0.0047 mm³. Both directional solid differences are empty.

#### Rear stabilizer support

![Split support in three orientations](stabilizer-mount-review.png)

**901 333 793 04 · P246-05.** [PET 502-00, item 24](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=244) shows the retaining lips and formed strap. [FVD's 911 and 914 replacement](https://www.fvd.net/en-us/shop/rubber-mounting-911-914-stabiliser-rear-axle-16mm-90133379304eq-90133379304~p313593) gives 16 mm. Its 45 × 40 × 37 listing lacks dimension datums. Only the 37 span is used as a trial. A [911 cross-reference](https://www.ricambiporscheepoca.com/cataloghi/51-porsche-911-%2874-90%29-coupe-1975_2.7-catalogo.pdf#page=28) also groups this number with a 15 mm replacement. Confirm bar diameter and suffix.

The [related 01 photograph](https://www.mecatechnic.com/img/photos/zoom/RS11583.jpg) guides the centered side slit, approximately 2.1 bore diameters across the flange and rounded backing corners. The 04 trial takes its R14 waist and 12 flat offset from the existing strap and base. The 30.4 seat span, tapered split, entry bevels and corner radii are estimates. [STEP checks](RearSupport.json) find contact with the bar, strap and base on both sides without solid overlap, 0.20 per shoulder and 5.49 minimum distance to the adjacent fasteners. This represents a mounted profile without a rubber compression model.

**Open rear axle numbers.** [Plate 502-00](https://914catalog.com/diagram/502-00) pairs rear Koni PCG 333 051 50 with front insert PCG 341 903 50. Measure eye center to upper shoulder at both limits, eye sleeve, stem and seat datums. For Bilstein 914 333 521 04 and 914 333 533 01 obtain the dish depth, spring register, support ring section and damper groove. The [Bilstein 24-001793](https://cart.bilsteinus.com/shock-24-001793.html) extended and collapsed lengths describe a different product and cannot establish those dimensions.

### Valve adjuster, generator and M10 nuts

[Inspect four numbers](https://tk0130.github.io/Open-914/#petdrivenuts) · [STEP and native file](index.md#drivetrain-and-lamp-nuts) · [Eight adjuster checks](adjuster-check.json) · [Interference section](adjuster-section.svg)

![M8 valve adjuster nut, M10 nut and M14 generator nut](drivenut-review.png)

**Do not interchange the two adjuster sizes.** The [US PET page 93](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=93) lists 900 078 011 00 as M8 × 1 alongside the M10 × 1 alternative 028 109 453. [Cool Air](https://www.coolairvw.co.uk/product/nutm810013-8mm-valve-adjusting-screw-nut/) gives 13 across flats for the M8 type. A 6.5 high section is provisional. [The geometric check](adjuster_check.py) reopens BankService and measures all eight screw diameters at 10 and the old smooth nut bores at 10.12. At every original nut center a 6.4 long annulus of radii 4.40 and 4.95 lies entirely inside both the alternate nut material and the original screw. This establishes at least **103.39 mm³ interference per station**. Verify engine number, rocker tapping and screw before selecting an alternative. Leave 039 109 451 open until its length, tip and slot can be established.

| PET reference | Dimensions and confidence |
| --- | --- |
| N 101 552 10 and N 011 010 6 · pages 182 and 448 | [Eurospares](https://www.eurospares.co.uk/parts/n10155210/porsche) identifies the former as M10 DIN 934. The [period dimensions](https://andrewsfasteners.uk/standards/din-934-hexagon-nuts-basic-dimensions/) give pitch 1.5, flats 17 and height 8. Both PET positions list the other M10 number as well. Reuse of that envelope is an estimate. Check finish, height and thread on the original. |
| 900 078 005 01 · page 402 | [Generator position 5](https://www.design911.co.uk/diagrams/d/49479/022903023A) gives M14 × 1.5. [Würth](https://eshop.wuerth.com.mt/hexagon-nut-with-fine-thread-5) and [Dresselhaus](https://eshop.dresselhaus.de/de/Alle-Produkte/Normteile%3A-DIN-931-988/DIN-934-ISO-4032-Sechskantmuttern/Sechskantmuttern-Feingewinde-Kl.10/MU-6KT-DIN934-ST10-00001-M14X1-5-a10005754/) support a DIN 934 trial at 11 high with 22 flats. |

All four STEP bores passed a total of 113 helical root and crest probe pairs. FreeCAD reported five C0 continuity flags on each generated M8 and M10 thread profile. The builder accepts only this specific sweep continuity diagnostic after topology validation. Thread class, locking performance and installed engagement remain unverified.

### Rubber service parts and damping stock

[Rubber parts](https://tk0130.github.io/Open-914/#petservicerubber) · [Radial seals](https://tk0130.github.io/Open-914/#petradialseals) · [Uncut mat](https://tk0130.github.io/Open-914/#petmatstock) · [CAD and STEP](index.md#rubber-service-parts)

![Springless shaft seal and its insert, oil passage seal, and pump pad](rubber-review.png)

| Number | Evidence and limits |
| --- | --- |
| 999 704 173 50 | PET 135 gives 26 outside, 19.5 bore and 8.5 height. [Porsche Motorsport plate 1.15, item 3](https://www.carreracup.com.au/wp-content/uploads/2017/02/2014-991-Cup_Parts-Catalogue_H.pdf.pdf#page=29) shows the same number, full dimensions and annular section. The [supplier listing](https://en.hoffmann-speedster.com/sealing-ring-oil-cooler-oil-pump-911-big) gives 8 high. Verify free height and compression before choosing a substitute. The 0.42 edge radii are estimates. Keep this service kit part separate from GA oil cooler seals. |
| 999 025 106 50 | PET 459 and the [radio parts list](https://www.design911.com/diagrams/d/49498/0) give 10 × 3.8 × 4, interpreted as outside, bore and thickness. A nominal M4 shank would require 0.10 radial stretch. The M4 callout is nearby on the page. The pairing and 0.12 edge radii need verification. |
| 000 043 129 00 | [Pump bracket diagram 904-20, item 13](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=441) and [Design911](https://www.design911.co.uk/parts/00004312900/) show a 25 × 20 × 2 pad. A trial centered 6.4 opening follows the M6 × 15 bolt and B6.4 washer on that axis. Confirm whether this opening is punched before fitting. |
| PCG 556 902 00 | [US PET plate 807-10](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=346) shows the trim shapes. Page 347 repeats one 1000 × 500 × 2.6 service blank across twelve lines. [Porsche Classic, page 16](https://files.porsche.com/f/332100/b47f1cac19/originale-01-porsche-classic-teile-special-superlowres-en-us.pdf#page=16) prints 2.3 for that number. Both gauges are recorded in the source. The single PET blank has 0.5 m² area and 1.3 L volume. **All vehicle cut patterns remain open.** |

The STEP check remeasures all three openings and contacts a matching cylindrical gauge with zero solid overlap. No compression, torque or installed clearance is inferred.

### Locating pins and pedal stop rivet

[Inspect four parts](https://tk0130.github.io/Open-914/#petlocatingpins) · [Profiles](locating.py) · [STEP and FreeCAD](index.md#dowels-sleeve-and-rivet) · [Seat inventory](locating-check.json)

![Crowned gearbox dowel, slotted pin and pedal stop tubular rivet](locating-review.png)

The [dowel check](locating_check.py) found no 10 mm seat among the axial cylindrical faces of the intermediate plate. Its 8.8 holes carry fasteners. The two locating pins need separate positions. If centered, the 50 long cylindrical section would extend 12.7 beyond the 37.3 plate in total. None of the five GA main shells or five standard kit pieces has a 4.98 dowel pocket. The radial holes at 4.8 and 4.0 are oil feeds. Keep both dowels loose until a case and plate can be measured.

| Number and PET position | Source and interpretation |
| --- | --- |
| 111 101 123 · 111-05/38 | [Paruzzi](https://www.paruzzi.com/en/bearing-dowel-pins/2096) gives 4.98 × 8 for the standard pin. [Hoffmann](https://en.hoffmann-speedster.com/dowel-pins-main-bearing) lists the 914. Five required. End bevels estimated at 0.30. |
| 900 012 028 00 · [302-00/24](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=179) | Read 10 M 6 X 50 as a 10 m6 dowel. [DIN 7 drawing, page 2](https://www.jcfasteners.com/wp-content/uploads/DIN-7-Dowel-Pin-B3E01-SS303.pdf#page=2) gives 10.006–10.015 limits, nominal 10 crown radius and a 50 cylindrical land. [Pinstructure](https://www.pinstructure.com/Products/DIN7h8_Unhardened_Dowel_Pins) also distinguishes the land from overall length. The basic diameter and R10 construction give 52.679 overall. Verify the Porsche end style. |
| 900 197 002 00 · [303-05/46](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=188) | 4 × 28 nominal. Trial [DIN 1481 slotted section](https://www.wasishop.de/pdf_datenblatt/din1481_en.pdf) uses 4.4 minimum free OD, 0.8 wall and 0.65 lead at both ends. End diameter 3.8 and gap 1.4 estimated. A 4 bore requires 0.20 radial contraction. Confirm seam versus coil on an original. |
| 900 121 017 20 · [702-00/66](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=280) | Four [accelerator stop rivets](https://914rubber.com/tubular-rivet-for-pedal-stop-accelerator-base). [DIN 7340](https://www.fasten.it/en/norms/norm/din_7340) gives 7.5 head and about 1 rise for 5 tube with 0.75 wall. Follow [Form B section](https://www.rivet-fore.fr/uploads/PDF/en/Tubular_Rivets.pdf) for the rounded lip only. Use the PET wall, 3.5 bore and 10 below head. Curl radii are trial values. The tail remains unset. |

### Crankshaft bearings

[Four main sets](https://tk0130.github.io/Open-914/#petmainsets) · [Individual repair bearings](https://tk0130.github.io/Open-914/#petmainjournals) · [Connecting rod shells](https://tk0130.github.io/Open-914/#petrodshells) · [CAD inputs](records.py) · [Fit checks](plain-check.json)

![Thrust faces, exploded split main and locating tang on a connecting rod shell](plain-review.png)

**Hold installation.** The [GA20 inspection](plain_check.py) measured the four bare big ends at 54.00. Each is 1.20 larger in diameter than the 52.80 reference. The existing half shells measure 53.94 outside. The small end bores at 24.08 also exceed the 24.015–24.024 range quoted by [Nord Stern PCA, January 2006, p. 33](https://website.nordstern.org/wp-content/newsletters/2006/200601.pdf#page=33) from the 914 technical specifications. Confirm the torqued rod and cap, shell projection and pin bush before revising these parts.

The five standard main bodies at the original four centers returned zero solid intersection in 15 comparisons with the crank and two case halves. The existing thrust relief spans 20 between flanges. The trial uses 22.10 around a nominal 22 saddle. Zero overlap cannot confirm axial location, oil supply or bearing crush. The three repair grades would interfere radially with the current unground crank by 0.080, 0.205 and 0.330 respectively. The [browser](https://tk0130.github.io/Open-914/#petmainsets) separates the center halves along their parting normal. Display spacing does not represent the crank stations.

| Evidence | Geometry and limits |
| --- | --- |
| [Porsche plate 112-00](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=82), pp. 84–85 and 140–141, [Ahnendorp photos pp. 22–24](https://www.ahnendorp.com/pdf_katalog/type-4-english.pdf#page=22) | One thrust bearing, two halves at station 2 and two sleeves. Keep the US listing 021 105 519 A. The four standard pieces already represented on GA20 appear together under the service kit here. The twelve individual main repair numbers use the same generator as the sets. |
| [Cool Air](https://www.coolairvw.co.uk/product/02119848-crankshaft-main-bearing-set/), [Werk34](https://www.werk34.de/en/main-bearing-set-std-std-std-fits-type-4-engines-198-021-481.html), [0.25](https://www.ssaircooled.com/kolbenschmidt-vw-main-bearings-standard-case-010-crank-standard-thrust-021198483a), [0.50](https://en.hoffmann-speedster.com/main-bearing-set-std.-0.50-2.0-8.69-steel), [0.75](https://hotrod.nl/shop/contents/nl/p3072_Krukas_lagers_t2_4%2C__0.00_-0.75_krukas%2C_22_mm_-_021198487A.html) | Nominal journals and housings 60/70 and 40/50. Only the journals decrease. The 0.75 thrust bearing listing gives a 59.34 bore, 59.22–59.24 journal and 22.10 shoulder spacing. Transferring the 0.09 increment over nominal grind diameter to all positions is a trial assumption. |
| [Nord Stern](https://website.nordstern.org/wp-content/newsletters/2006/200601.pdf#page=33), [Pauter](https://pauter.com/parts/rods/porsche/), [LN Engineering](https://docs.lnengineering.com/article/66-vw-and-porsche-main-and-rod-journal-diameters), [Ahnendorp](https://www.ahnendorp.com/VW-Type-4---Porsche-914-engineparts-and-machining/Bearing-Sets-60/Rod-Bearing-Sets/), [039 105 713](https://www.ge-ma-classics.de/Pleuellager-Satz-050-Typ4-Motor-20L-fuer-VW-Bus-T2-T3-411-914-CO-MAHLE) | Bare eye and pin diameters 57.8/55 for 1.7 and 1.8, 52.8/50 for 2.0. The 57.81 aftermarket eye supports the former. The 60 × 27 product dimensions for [021 105 701 A](https://www.volkswagen-classic-parts.com/catalog/en_de/part/021105701A) cannot establish installed diameter. The shell model represents a constrained half with a trial 0.06 diametral allowance. |

[Shell profiles](plain.py) retain estimated or inherited widths, thrust rim, edge relief, feed size and clocking, groove section and pressed tang. Locating dowels and shell crush need measurements. Each drilled body is compared with its STEP solid by cutting in both directions. Both differences must contain less than 0.000001 mm³ of solid material. Default numerical integration around the intersecting cylinders varies slightly on reload. We retain the raw volume and centroid deltas and cap those at 0.03 mm³ and 0.000025 mm respectively for these bodies only.

### Piston rings

[Compression rings](https://tk0130.github.io/Open-914/#petcompressionrings) · [Oil rings](https://tk0130.github.io/Open-914/#petoilcontrol) · [93 mm engine set](https://tk0130.github.io/Open-914/#petringpack) · [Editable dimensions](records.py) · [Component numbers and downloads](index.md#compression-rings)

![Slotted oil control ring, steel rails with spacer and the ring pack for four pistons](ring-review.png)

**Hold installation.** The [groove inspection](piston_check.py) extracted all twelve groove widths from the cylindrical surfaces on the four GA pistons, checked the barrel axes and centered the thinner 94 mm set in the grooves. [All four pistons](piston-check.json) gave the same result. The solids clear the piston, but the side play exceeds the [914 workshop manual, chapter 1, page 12](https://www.scribd.com/document/968307588/Porsche-914-Owners-Workshop-Manual) even with the thicker Goetze alternative.

| GA study | Groove width | Modeled height | Side play | Other listed height | Other side play | Manual upper value |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Top | 1.90 | 1.50 | 0.40 | 1.75 | 0.15 | 0.12 |
| Second | 2.15 | 1.75 | 0.40 | 2.00 | 0.15 | 0.10 |
| Oil | 4.15 | 4.00 | 0.15 | 4.00 | 0.15 | 0.10 |

The [PET component lists](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=140) identify each number within its bore family. [Goetze's section drawings](https://www.drivparts.com/content/dam/marketing/emea/fmmp/brands/catalogues/goetze-catalogue-2015-2016.pdf#page=7) distinguish taper, upper inside chamfer, inside step, scraper hook, slotted oil control and the VF spacer. Use the individual numbers to compare options. A kit shown in the viewer reuses the same component definitions.

| Bore | Top / second / oil heights | Basis and limits |
| --- | --- | --- |
| 90 | 2 / 2 / 5 | [NE 120050002700](https://www.kmotorshop.com/en/article-detail/view/91131/piston-ring-set-120050002700-ne-021107351b-021107361-021107371) lists all three numbers. The [Goetze 08-397900-00 VW W-engine drawing codes](https://www.drivparts.com/content/dam/marketing/emea/fmmp/brands/catalogues/goetze-catalogue-2015-2016.pdf#page=1260) supply the equivalent 005 IF, 026 and 236 sections. |
| 90.5 and 91 | 2 / 2 / 5 trial | [PET 198-00](https://www.autoatlanta.com/pages/914-70-76-parts/198-00r) lists the six separate repair numbers and oversize bores. Heights and sections carried over from 90 mm require a repair piston or ring measurement. |
| 93 | 2 / 2 / 4 | [NE 120050002800](https://www.kmotorshop.com/en/article-detail/view/91133/piston-ring-set-120050002800-ne-021107351f-021107361a-021107371b) and [Goetze 08-398800-00](https://www.drivparts.com/content/dam/marketing/emea/fmmp/brands/catalogues/goetze-catalogue-2015-2016.pdf#page=863). Three-piece 712 oil ring. The 021 198 175 A tray shows the four-cylinder contents on PET 140 at display spacing. |
| 94 | 1.5 / 1.75 / 4 | [Goetze 08-318600-10 and 08-399100-00](https://www.drivparts.com/content/dam/marketing/emea/fmmp/brands/catalogues/goetze-catalogue-2015-2016.pdf#page=864) both appear under GB. [FCP Euro](https://www.fcpeuro.com/products/porsche-engine-piston-ring-set-912-914-06143004292) confirms the first set's heights. [Volkswagen](https://www.volkswagen-classic-parts.com/catalog/en_de/part/022107371A) confirms the 94 × 4 oil ring. The thinner 005 IW pair and 231 scraper are trial references for the GA comparison. Identify the original piston and measure its grooves before choosing between the two sets. |

[The generator](ring_parts.py) preserves the project's preliminary 3.26 and 3.86 radial sections. The taper uses a trial M2 value of 30 arcminutes from [ISO/DIS 6622-1, table 3](https://cdn.standards.iteh.ai/samples/73248/cc655430c9494fb6ac188c1f982fea5e/ISO-DIS-6622-1.pdf#page=12). The 0.40 gap is a bore-constrained comparison value within both the inch and metric ranges in the workshop manual transcription. The printed upper bounds disagree. Widths of hooks and rebates, 24 drains, spring envelope, 48 corrugations, rail gauge, bend shapes and clocking remain estimates. No free tension, bedding, expansion or running performance is modeled.

STEP checks measure split faces and tapers, probe drains and bridges and test the coil envelopes for contact and overlap. The three-piece rings use axial bounds for rail contact. Their spacers use straight transitions between flat crests. Check the expander against an original before interpreting contact pressures.

### Clutch cable clevis

[Inspect the forks and folding pin](https://tk0130.github.io/Open-914/#petclevisforks) · [STEP, FreeCAD and PET references](index.md#clutch-cable-clevis) · [Pin engagement checks](fork-check.json)

![Cable fork, folding pin and timing key in the inspection viewer](fork-review.png)

[Porsche 702-00](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=280) shows the fork, folding pin and control lever separately. PET 283 specifies G 6 × 24 at position 55 for both 900 166 002 02 and 900 166 002 01. [Partswise](https://www.parts-wise.com/knowledge-base/workshop-guides/clutch-cable-replacement-porsche-911/) lists both previous numbers and [the 02 replacement](https://replicaparts.co.uk/collections/cables-pedals-levers/products/porsche-356-all-911-930-912-1950-1989-clutch-cable-clevis-replaces-90016600202) gives 6 × 24. The two studies share one nominal shape.

The [Jäger G6×24 drawing](https://ftp.nw-eshop.com/eshop/s-jaeger/mimes/Downloads/Internationaler_Katalog_2025_digital.pdf#page=473) and [JW Winco long fork](https://live-catalog.jwwinco.com/pdf/winco/US/751.pdf#page=1) give the 12 square body, 6 slot, 6 pin, 36 pin station, 24 from web to pin, 10 × 9 stem and M6 thread. The construction takes 43 to the virtual 120° cone apex. The slot leaves 41.268 overall at the inner ear tips. Check this interpretation, the shoulder radii, 10 mm full tap and relief against an original. The tapped hole uses the same basic right-hand helix as the nut studies.

For position 56, [Sierra Madre](https://sierramadrecollection.com/products/porsche-clutch-cable-clevis-pin-356-356a-356b-356c-911-914-999-166-001-02) lists 999 166 001 02 as 6 × 24. [FVD](https://www.fvd.net/en-us/shop/clutch-cable-clevis-pin-at-pedal-assembly-99916600102~p239515) gives a 40 × 17 × 13 overall envelope. The [Jäger FKB 6×24](https://ftp.nw-eshop.com/eshop/s-jaeger/mimes/Downloads/Internationaler_Katalog_2025_digital.pdf#page=483) and [Gebert](https://www.gebert-kg.de/de/produkte/federklappbolzen-es-bolzen.php) identify 24 as the fork dimension. These references support 40 overall, 35 to the pin, 14 grip, 16 over the head and a 6.5 wide curl. The 40 × 16 × 11.7 model is smaller than FVD's envelope. The curl angle, 0.8 spring stock, 0.05 radial allowance, round head and strap transition are trial dimensions. The swaged parts form one solid.

The two imported forks each passed 59 thread profile samples. A 6 mm pin gauge and 6 mm flat blade fit, while both 6.1 gauges hit. The [assembly check](fork_check.py) measures zero overlap at nominal alignment and 5.03 mm³ for 0.10 lateral offset in either direction. Pulling the folded assembly 1 mm without flex creates 6.71 mm³ interference. No allowance for pin tolerances, spring stress, pedal bush wear or actuation is included. Native topology, closed meshes and STEP checks passed. The optional full Boolean diagnostic on the threaded fork did not finish. Verify the thread before machining.

### Woodruff keys

[Both keys in 3D](https://tk0130.github.io/Open-914/#petwoodruffkeys) · [Dimensions and downloads](index.md#woodruff-keys) · [All six trial positions](key-seats.json)

![Two solid sections through the crank, showing separate bearing and seal overlaps](key-section.svg)

[ISP West 111 105 213](https://vwispwest.com/crank-timing-gear-woodruff-key-111105213/) specifies 8 × 13 × 32 for the timing key. [AASE N 012 708 2](https://www.aasesales.com/products/noloc-new-woodruff-key-4x5mm) agrees with both 4 × 5 entries. The [Jäger DIN 6888 drawing, p. 424](https://ftp.nw-eshop.com/eshop/s-jaeger/mimes/Downloads/Internationaler_Katalog_2025_digital.pdf#page=424) explains the length variation in listings. The 32 and 13 dimensions are cutter diameters. True circular segments give flat lengths of 31.43 and 12.65 mm. Both native and STEP preserve these arcs.

[Standard key-seat depths](https://normtorial.com/keys-and-pins/din-6888/) of 10.2 and 3.5 mm set the trial radii. The shaft and gear do not yet have keyways. [The check](key_check.py) tries both limits and the midpoint where the center-plane contact chord stays on each cylindrical land. It compares the original and revised GA crank, two main bearings, drive gear, fan hub and seal. Hub and crank overlaps indicate where slots would be needed.

The 29.823 mm contact chord leaves only 0.177 mm to move along the 30 mm timing land. At all three trial positions the key crosses the fourth main bearing by **280.86 mm³**. At the 32 mm nose the smaller key crosses the fan hub O-ring by **9.71 mm³**. The flat faces point up in this study. Axial and angular location, exact seat depths and the bearing, gear and sealing stack need measurement on an original crank. Cutting the current crank alone would leave both conflicts. The alternator shares the small key number and was not included in this test.

### Hose stock and developed lengths

[Compare sections in 3D](https://tk0130.github.io/Open-914/#pethosestock) · [Stock models](index.md#hose-cross-sections) · [Editable straight lengths](index.md#straight-hose-lengths) · [Route measurements](hose-check.json)

![Three 32 mm samples from the browser, framed individually](hose-review.png)

The browser tray shows thirteen 32 mm samples for comparing bores and wall sections. Sample length has no installation meaning. In [HoseLengths.FCStd](HoseLengths.FCStd), expand a cut and edit the outer cylinder's Height to change the length. The cutting tool tracks it. The eight separate [STEP solids](HoseLengths.step) show one instance of each referenced length, including 5 m of stock. Keep the quantity in the index, including two pieces at position 35. The different tank layouts in [201-05](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=149) must be read separately.

| Stock | ID × OD in mm | Evidence |
| --- | --- | --- |
| N 020 349 1, N 020 344 1 | 21 × 26, 20 × 25 | Read positions 15A and 17 on [PET 99](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=99) and [100](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=100) directly. The text extraction missed the diameter and 2.5 wall. 1.8 applications. |
| N 020 343 1 | 18 × 23 | PET 100 and 117 agree with [Volkswagen Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_uk/part/N%20%200203431). |
| PCG 020 353 5 | 3.5 × 7.5 | PET 124 and 127 specify 3.5 × 2 wall × 5000. [Type 911](https://type911shop.co.uk/911-1972-83-Air-Vacuum-Hose-35x20-Per-Metre) also lists 3.5 × 2. Do not use the roll length as an installed dimension. |
| N 020 371 1, N 020 359 2 | 14 × 19, 9 × 14 | [Sierra Madre](https://sierramadrecollection.com/products/porsche-vacuum-hose-14x19mm-914-912e-70-76-n-020-371-1), [Schrauberkontor](https://schrauberkontor.de/teil/n0203592-schlauch) and [914Rubber's ID and wall convention](https://wiki.914rubber.com/doku.php?id=vacuum_hose). |
| N 020 375 1, N 020 376 1 | 4.5 × 9.5, 9 × 15 | [PET 127](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=127) gives 2.5 and 3 walls. See [4.5 vacuum hose](https://germansupply.com/vacuum-hose-4-5mm-green.html) and [9 mm Continental listing](https://www.autohausaz.com/pn/N203761). |
| 999 181 145 40 | 15 × 19 | [Overflow hose](https://914rubber.com/fuel-tank-overflow-hose-for-porsche-914) and PET 149. PVC 720 appears on the material line. The separate position lengths are 140, 560 and 880. |
| 999 181 308 40 | 3.15 × 5 trial | [PET 150](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=150) gives 5 × 3.15 and 3550 long. A [1974 owner reports 5 mm rigid tubing](https://914rubber.com/vent-line-angle-bushing-for-porsche-914). Interpreting 5 as OD gives 0.925 wall. Measure both diameters and the shelf grommet before use. |
| N 020 359 1 | 9 × 15 | [9 mm fuel hose](https://sierramadrecollection.com/products/porsche-braided-hose-bulk-9mm-n-020-359-1) and PET 152. A [replacement](https://www.design911.com/p/braided-fuel-hose-9-3mm-id-15-3mm-od-sold-by-the-metre-for-porsche-911-carrera-turbo-914-924-928-pcg020359a-1/) specifies 9.3 × 15.3. |
| 999 180 030 50 and 999 180 030 5A | 7 × 12 | [PET 152–154](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=152) specifies C 7 × 12 on both [50](https://www.design911.co.uk/parts/99918003050/) and [5A](https://www.design911.co.uk/parts/9991800305A/). Shared envelopes retain separate part numbers. |

[The route check](hose_check.py) reopens four GA documents. Dividing the cylindrical and toroidal outside area by circumference recovers all nine fuel cut lengths within 0.00001 mm. The 65 mm tee link has an **8.24 mm minimum bore**. The 150, 210 and 820 mm routes have **7.3 mm** bores. Those exceed 7 mm stock by 1.24 and 0.30 mm respectively, before any larger local sockets. The 101.6 mm canister link shares the 4 × 2.5 stock of position 35, but is 178.4 mm shorter than a 280 mm cut. Verify whether these positions serve the same installation before changing any routes. No routing has been changed. Braid texture, inner layers, pressure capability, fuel compatibility, stretch and clamp compression are outside these studies.

### Radial shaft seals

[Inspect ten seals in 3D](https://tk0130.github.io/Open-914/#petradialseals) · [STEP, FreeCAD and PET positions](index.md#radial-shaft-seals) · [Section generator](radial.py) · [Contact checks](RadialSeals.json)

![Oil-side views with the front hub seal separated for inspection](seal-review.png)

Dimensions are nominal shaft × housing × width. The rubber lip, folded insert and spring envelope can be separated using the detail viewer. This illustrates the structure of a bonded seal. The insert cannot be removed like this in service.

| Number | mm | Dimension and section evidence |
| --- | --- | --- |
| PCG 201 301 00 | 12 × 18 × 3 | Kit page 220 plus [Porsche 307-05, position 14](https://files.porsche.com/f/332100/b73edacfce/kat070-e-914-76-katalog.pdf#page=193), G section. Sportomatic reference only. |
| 999 113 057 52 | 65 × 85 × 10 | PET 134 and [Elring 494.500](https://www.kmotorshop.com/en/article-detail/view/76120/shaft-seal-crankshaft-494-500-elring-999-113-057-50-999-113-057-51-999-113-057-52), single lip. Six-cylinder kit. |
| 999 113 049 52 | 30 × 50 × 10 | PET 134 and [Elring 347.922](https://eeuroparts.com/product/elring-347922-engine-crankshaft-seal-front), single lip. Keep separate from the GA fan end. |
| 999 113 036 50 | 10 × 18 × 6 | PET 184 specifies BA. [Speedometer drive](https://www.fcpeuro.com/products/porsche-gasket-oem-supplier-99911303650) agrees with both kit entries. |
| 900 112 029 50 | 14 × 24 × 7 | PET 220–221 and [Elring 029.106](https://www.kmotorshop.com/de/article-detail/view/149353/dichtring-029-106-elring-01160488-11037140-90011202950), single lip. |
| 999 113 058 50 | 45 × 65 × 10 | PET 220 and [Elring 370.703](https://eeuroparts.com/product/elring-370703-axle-differential-seal), single lip. |
| 477 405 641 | 45 × 62 × 10 | [Six-cylinder front hub application](https://www.fcpeuro.com/products/porsche-wheel-seal-front-por-477405641) and [Elring 043.451](https://eeuroparts.com/product/elring-043451-wheel-seal) with dust lip. |
| PCG 113 071 50 | 25 × 35 × 6 | [Partworks lists both 999 and PCG prefixes](https://partworks.de/Wellendichtring-Getriebe-fuer-PORSCHE-911-914-6-99911307150). Section A assumed. |
| 999 113 286 40 | 22 × 35 × 7 | [Partworks cross-reference to 286 41](https://partworks.de/Gearbox-shaft-seal-for-PORSCHE-911-F-G-99911328641). Section A assumed. |
| 999 113 189 40 | 45 × 60 × 7 | [Sportomatic freewheel](https://d911api.datadial.net/p/porsche-911-914-sportomatic-gearbox-shaft-sealing-ring-99911318940/), section A assumed. |

The [Dichta A and AS section illustrations, page 6](https://hlgroup.fi/wp-content/uploads/Dichta-tuoteluettelo.pdf#page=6) guide the chamfers, web, insert bend, lip angles and spring pocket. These proportions are estimates scaled independently in radius and depth. The spring uses a circular envelope. Actual insert stock, free lip undersize, OD press fit, pumping ribs, compound and preload need original specimens. Colors aid inspection.

The **G section** has a single lip with no garter spring. [SKF G 12X18X3](https://documents.klium.com/857fd829-60b1-4d16-ba53-3ae6a4dbdc10/en/technical-data-sheet-skf-g-12x18x3-g-12x18x3-en.pdf) confirms the nominal envelope and sheet reinforcement. The [INA cutaway, page 7 and figure 2 on PDF page 10](https://www.brg-catalogues.com/Catalogue_store/INA%20FAG/TPI%20128%20Sealing%20rings.pdf#page=10) guides the angled core, return lip and four outer reliefs. The scaled offsets and 0.33 steel gauge remain estimates. On STEP reload the five outer lands stay within an 18 cylinder, the lip touches a 12 shaft and the steel clears the shaft radially by 1.09. None of the three pairs overlaps.

For each of the nine spring-equipped STEP assemblies, the six distance and common-volume pairs are lip to insert, spring and journal, then insert to journal, spring to journal and insert to spring. All 54 pairs gave zero overlap. The first three contacts are intentional. A cylindrical gauge tests the nominal journal only. At the [P181-02 output seal](../drive/hubs.py) the 65 mm kit OD would leave **1.5 mm radial clearance** in the 68 mm seat. The six-cylinder front seal is **5 mm larger in radius** than the [four-cylinder 52 mm mounting diameter](../front-bearings/build_parts.py). No substitution or installation follows from these checks.

### Engine kit O-rings

[Inspect the three rings](https://tk0130.github.io/Open-914/#petkitrings) · [Download and trace to PET](index.md#engine-kit-o-rings)

P134-13 and P134-15 both give 50 × 4. [Rose Passion](https://www.rosepassion.com/en/90017406840-p11922-o-ring-bearing-n-8-r50x4-mm-P11922) cross-lists 900 174 041 40 and 900 174 068 40 for bearing 8. Both records retain their original numbers. The red 021 109 349 uses the [VW Type 4 callout of 23.5 × 3.5](https://oemwolf.com/volkswagen/usa/type_3_type_4/1969_type_4/engine/camshaft_valves.html) and the 23.5 diameter on PET 137. It is an early pushrod tube option. Verify the engine serial and tube ends before selecting a ring. All three models are free circular sections.

### Cylinder sealing rings

[Four rings in 3D](https://tk0130.github.io/Open-914/#petcylinderrings) · [STEP, FreeCAD and five PET positions](index.md#cylinder-sealing-rings) · [All four GA seats](cylinder-check.json)

![Section through the right front GA cylinder and trial rings](cylinder-section.svg)

[US PET illustration 113-00](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=88) shows the base and head positions separately. The printed numbers and sizes are preserved in the [dimension file](CylinderRings.json). The CAD uses finer published service dimensions when available. These are free envelopes. Lamination, surface treatment, compression, prior machining and which sealing method is appropriate to an individual engine remain open.

| Porsche number | PET ID × OD | Service ID × OD × thickness | Reference |
| --- | --- | --- | --- |
| 021 101 341 A | 100 × 109 | 100 × 109 × 0.14 | [Heritage](https://www.heritagepartscentre.com/uk/021101341a-cylinder-base-gasket-type4-all.html) and [Mecatechnic](https://www.mecatechnic.com/en-GB/p/under-cylinder-shim-thickness-014-mm-1700-2000-engines-1-item_C133651) |
| 021 101 343 | 90 × 99 | 90.4 × 99.6 × 0.70 | [Elring 187.330](https://www.kmotorshop.com/en/article-detail/view/69820/gasket-cylinder-head-187-330-elring-021101343-021-101-343-10074900), kit reference only |
| 021 101 343 A | 93 × 104 | 93.4 × 104.6 × 0.70 | [Porsche Poitiers](https://www.boutiqueporschepoitiers.fr/produit/021101343a-anneau-joint-porsche/) and [VW Classic Parts nominal dimensions](https://www.volkswagen-classic-parts.com/catalog/de_de/part/021101343A?ct=2&epis=039&f=industriemotor&g=industriemotor) |
| 039 101 343 B | 94 × 105 | 94.4 × 104.6 × 0.70 | [Elring listing](https://www.fcpeuro.com/products/porsche-engine-cylinder-head-gasket-elring-039101343b) and [nominal replacement](https://www.coolairvw.co.uk/product/039101343b-type4-cylinder-head-gasket/) |

**GA stack conflict.** The [solid check](cylinder_check.py) finds the same result at each bore of [GridCase](../ga/GridCase.step), [GridBarrels](../ga/GridBarrels.step) and [PortJoints](../ga/PortJoints.step). The barrel flange and case meet at 110 from center. The barrel deck reaches 203.10 and the head seat is at 203.20. Inserting both free rings at those coordinates overlaps the barrel by 206.83 mm³ at the base and the head by 956.52 mm³ per cylinder.

For the [section drawing](cylinder_section.py), the barrel moves out 0.14 and the head moves out 0.74 **in the fixture only**. This clears the four local interfaces with 1,436.44 mm² of base contact on the case and 1,498.92 mm² of head ring contact on the barrel. The latter is about 94% of the head ring face after the two barrel chamfers. These areas describe flat contact in CAD. They do not predict sealing. Verify the original gasket stack, deck and compressed thickness before moving any installed geometry or evaluating valve travel with this stack.

### Engine studs and oversize repairs

[Standard ends](https://tk0130.github.io/Open-914/#petenginestuds) · [Stepped repairs](https://tk0130.github.io/Open-914/#petrepairstuds) · [14 standard numbers](index.md#engine-studs) · [14 repair numbers](index.md#oversize-repair-studs)

![M8 exhaust and two stepped stud references](stud-review.png)

[US PET 111-05](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=77) and the [online crankcase list](https://www.design911.co.uk/diagrams/d/49381/021101131E) identify both ends and the length by number. [113-00](https://www.design911.co.uk/diagrams/d/49384/0/) identifies the 38 intake and 56 GA exhaust studs. Each number in the index links to its own catalog line. Measure these studies tip to tip. The larger thread of a CM repair faces the casting. No stud is assigned to a vehicle hole.

* Evidence for overall length includes the [42 mm case stud](https://www.paruzzi.com/en/oil-pump-and-case-studs/4091), [44 mm VW stud](https://volkswagen.steingruppe.de/classic-parts/hinterachse/cp-n0145551/classic-parts-stiftschraube-n-014-555-1), [M6 × 21](https://www.heritagepartscentre.com/us/n0145421-stud-m6x21-oil-cooler.html), [M6 × 36](https://www.justkampers.com/air-cooled-vw-parts/beach-buggy-and-baja/engine/general-engine-parts/n0145452-longer-oil-sump-stud-m6-x-36mm-vw-beetle-1950-1998-vw-t2-bay-1967-1979.html), [M8 to M6 × 21](https://www.en.hoffmann-speedster.com/fastening-bolt-6x8x21mm) and [914 M8 × 56 replacement](https://resto9.nl/en/product-category-2/motor-parts/). The catalog is the dimensional source where no separate supplier measurement was found. The N numbers retain their final revision digit.
* The lengths of threaded sections are estimates. The [DIN 835 illustration and table](https://www.ullner.de/wp-content/uploads/Befestigungstechnik.pdf#page=142) supply 12, 16 and 20 for the small, medium and large casting engagements, and 18, 22 and 26 as starting values for nut ends. Longer head stud trials use 32 and 45. Short variants shorten these sections for the central land. A [different M8 × 38 revision](https://www.clipsandfasteners.com/M-8-1-25-x-38mm-Double-End-Stud-VW-N14-443-8-p/pm60001.htm) uses 16 at both ends. Oversizes retain the original thread depth as a hypothesis. None is identified as an exact DIN 835 part.
* [Both right-hand helices](studs.py) have rounded roots, entrance chamfers and runout. Unmarked pitches use metric coarse. The 12 and 14 ends use the printed 1.5 pitch. [Thread limits](https://www.rcfastener.com/documents/RC_Specs/Metric_Socket_Threads_5G_6G_ISO965.pdf) and [ISO tables](https://www.bossard.com/-/media/bossard-group/website/documents/technical-resources-old/metric-iso-threads.pdf#page=3) supply the trial external major diameters. Confirm original interference threads, reduced shank diameters, shoulder blends, finish and class.
* The STEP readback probes 20 radial profile locations per end on all 28 solids. Four [paired trials](stud-pairs.json) on both ends of the 36 and 56 studs check 256 rays against the M6 and M8 reference nuts. All 32 deliberate half-pitch offsets gave interference. The sampled nominal radial gaps of 0.013 and 0.014 do not establish thread fit.
* P077-61 stays open because the 12 length is unresolved. The [37 mm, 1.25 pitch listing](https://www.coolairvw.co.uk/product/n0144832-exhaust-twin-port-inlet-manifold-stud/) for N 014 483 2 conflicts with [38 mm](https://serial-kombi.com/en/s/stud-exhaust-port-o-size-1600cc-to-repair-m8-m10-x-38mm/). The [stepped exhaust replacement](https://www.en.hoffmann-speedster.com/bolt-heat-exchanger-m9x8x56mm-type-4) is distinct from the straight M8 GA study. Verify length and engine application before using the EC callout. Existing pump and filter studs were not duplicated.

**GA port finding.** A [separate trial](stud_ports.py) reads the eight flange and head bores in [PortJoints](../ga/PortJoints.step). With 16 inserted above the 96.5 pad, the opposite tip reaches 56.5 and the thread extends past the 74 sleeve face to 78.5. The 8 mm smooth envelope clears the primary pipes and 8.70 sleeves. The head holes are smooth at 8.30, leaving **0.164 radial clearance to the trial thread crest**. None provides M8 engagement. Measure the tapped pads, original stud protrusion and nut seats before installing the exhaust.

The [previous 13 across flats hardware](../ga/ga_exhaust.py) and [12 across flats replacement for 311 101 463](https://serial-kombi.com/en/s/hexagon-nut-copper-self-locking-for-exhaust-system-m8-for-12mm-wrench-4/) were checked as external envelopes against both pipes. The reduced trial uses an [analogous 8 mm height](https://www.tudetic.com/mototic/en/fasteners/404086-febi-bilstein-nut-for-exhaust-manifold-m8x125-sw12-m8x125-sw12-3829124-4027816036876.html). Both use the [existing end bevel](../ga/carrier.py) with no washer or tool allowance. On the two outer A positions, the [one-degree sweep](stud-ports.json) finds 8 of 60 orientations per side touching for the larger hex and 3 of 60 for the smaller. Peak intersections are about 0.00201 and 0.00011 mm³. These tiny model contacts are below photographic reconstruction accuracy. They warrant a physical check of the bend and socket clearance.

### Generator ball bearings

[Explode the 6201 and 6203](https://tk0130.github.io/Open-914/#petgeneratorbearings) · [FreeCAD, STEP and both PET rows](index.md#generator-ball-bearings) · [Checks](GeneratorBearings.json)

![Generator housing bearing, pressed pockets with rivets, and the full separated seal stack](generator-review.png)

[Plate 902-05](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=401) places item 11 at the housing end and 12 behind the pulley. [The SKF automotive interchange](https://www.mondialtecnica.eu/wp-content/uploads/2018/09/SKF-457013.pdf#page=183) lists 021-903-221 as 6201-2RSJ and 021903221A as 6203-2RSJ. See also the [201SS Porsche cross-reference](https://www.finditparts.com/products/4289105/national-seals-201ss), [6203 Volkswagen cross-reference](https://www.finditparts.com/products/3549610/skf-6203-2rsh) and [Type 4 front bearing](https://www.paruzzi.com/en/alternator-front-bearing/4963). The A suffix changes the size. Verify the alternator tag, seats and shield markings on the original unit.

| PET reference | Bore × OD × width | Recesses d₂ / D₂ | Balls | Reference mass |
| --- | --- | --- | --- | --- |
| 021 903 221 | [12 × 32 × 10](https://www.skf.com/uk/products/rolling-bearings/ball-bearings/deep-groove-ball-bearings/productid-6201-2RSH) | 16.2 / 27.34 | [7 × 5.953](https://www.nsk.com/engineering/6201ddu-apn.html) | 37 g |
| 021 903 221 A | [17 × 40 × 12](https://docs.rs-online.com/0afb/A700000008284563.pdf#page=1) | 21.75 / 34.98 | [8 × 6.747](https://www.nsk.com/engineering/products/bearings/ball-bearings/deep-groove-ball-bearings/single-row-deep-groove-ball-bearings/6203ddu-apn.html) | 67 g |

These are sealed service studies. The [model](deep.py) combines SKF recess references and the 6203 cutaway with NSK ball complements and pressed steel cage construction. The 0.60 boundary radii use the catalog chamfer dimension. The midpoint pitch circles, race radii of 0.52 ball diameter, drawn pocket stock, joining rivets and seal lips are estimates. Each seal is one body without a separate stiffener. The exploded illustration moves the races through the balls for inspection. It is not an assembly path.

The 42 STEP solids include all balls and rivets. Both raceways touch each ball in the nominal model. Sampled cage clearance at every upper pocket is 0.09. Minimum cage to seal distances are 0.646 and 1.199. Both seal beads and lips seat without solid overlap. Applying steel density to the entire volume gives 38.4 and 68.5 g as a rough scale check, including the seals. No grease volume, internal clearance class, interference fit or service rating is established.

### Differential side bearings and adjusting rings

[Explode the bearings](https://tk0130.github.io/Open-914/#petcarrierbearings) · [Compare the 15 ring sizes](https://tk0130.github.io/Open-914/#petcarrierrings) · [Bearing downloads](index.md#differential-side-bearings) · [Ring downloads](index.md#differential-adjusting-rings)

![32010X assembled, exploded and a separate trial ring](carrier-review.png)

Select a bearing in either viewer and use Explode to separate both races from the cage and rollers. The slider shows how the parts relate. It does not simulate disassembly. The two PET numbers share one service design, shown once under each number for lookup. They are alternatives. Each STEP occurrence has a cone, a cup, a formed window cage and 23 individually named tapered rollers.

* [999 059 027 00](https://www.vankesselsportscars.com/en/versnellingsbak/lagers/99905902700-differentieellager-911-928-en-914.htm) has a [Timken 32010X cross-reference](https://rolling.hu/termek/94046-xaa-32010-x-tim). [999 059 027 02](https://www.fcpeuro.com/products/audi-porsche-carrier-bearing-fag-99905902702) also cross-references to 32010X. [Patrick Motorsports](https://patrickmotorsports.com/products/tra99905902702) gives the 914 application and 50 × 80 × 20 boundary. No original maker or running clearance is assigned.
* The [Timken X32010X and Y32010X drawing, pages 2 and 5](https://externalassets.unilogcorp.com/ASSETS/DOCUMENTS/ITEMS/EN/Timken_32010X_90KA1_Specification_Sheet.pdf#page=5) gives the 20 cone, 15.5 cup, 23 rollers, 2.5 cage projection and 0.5 setback. The [SKF section](https://externalassets.unilogcorp.com/ASSETS/DOCUMENTS/ITEMS/EN/SKF_32010X_Specification_Sheet.pdf#page=1) agrees on the boundary dimensions. Keep maker sections separate. SKF lists a shoulder near 65.95. The Timken outline used here scales to 65.28.
* Using the 20 mm width as the scale, the vector drawing places roller face centers at approximately (2.2135, 30.7047) and (15.8478, 34.1920) in axial, radial coordinates. [The construction](../front-bearings/build_parts.py) uses a common apex with a 14.347° roller axis and a 14.0733 length. The extra digits preserve reconstruction of tangency. Roller crowning, case depth, guide relief, cage lip and punch radii are estimates. At 7.85 g/cm³ the trial is 0.363 kg against a catalog value rounded to 0.4 kg. The [STEP checks](CarrierBearings.json) found contact with both races on every roller within 0.00001 mm and a minimum 0.126 mm window gap. These are geometry checks under zero load.
* [US PET page 197](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=197) and [page 200](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=200) agree on the 14 thicknesses of 915 332 265 00 through 13, 2.4 through 3.7 in 0.1 steps. See also [the manual transmission list](https://www.design911.com/diagrams/d/49417/0), [2.6](https://teile.com/en/porsche-parts-shop/model-924/17/Transmission-clutch/305-Differential-gear/11/305-00-Rear-axle-differential/Adjusting-ring-26mm/102180) and [3.5](https://sierramadrecollection.com/products/porsche-differential-spacer-3-5mm-914-70-76-915-332-265-11). Page 200 provides the 0.25 thickness of 915 332 263 00. [AASE](https://www.aasesales.com/collections/porsche-911-axles-steering/products/da3h-b52-15i-200384) gives 51 ID for that thin ring. Some online catalogs substitute a later 263 01. That number is outside this study.
* **Provisional ring outlines.** The plain annuli follow illustrations 305-00 and 305-05. The 51 ID on the thick rings is inferred. All use a trial 62 OD from [reported setup shims](https://forums.pelicanparts.com/porsche-911-technical-forum/683971-installing-lsd-915-diy-project.html). Those mock-up shims had a 50 ID. [Puller reliefs vary](https://forums.pelicanparts.com/porsche-911-technical-forum/1128863-915-wavetrac-shim-question.html). Measure both diameters and check the original edges and reliefs before using the geometry.

The [seat check](carrier_check.py) puts each loose ring at the large cone face on a 50 mm gauge. The modeled radial gap is 0.50. The available face contact is 892.09 of 976.25 mm² after the bore radius. All 14 thick options were also checked with the 0.25 ring in both orders, since the two illustrations reverse the sequence. Combined thickness ranges from 2.65 to 3.95. Reversing the bearing places the projecting cage in the 3.7 ring by 473.40 mm³, a deliberate interference control. [Results](carrier-check.json) describe this isolated test only. No installed order, shimming prescription, backlash or preload follows from it.

### Headlamp and fog bulbs

[Inspect five lamp options](https://tk0130.github.io/Open-914/#petroadlamps) · [STEP, FreeCAD and all eight PET positions](index.md#headlamp-and-fog-bulbs)

![Dual beam bulbs and cabled H3](road-review.png)

![H1, F2 and P43t cap detail](fog-review.png)

These are 12 V service examples. PET lists alternatives and accessories, including European lighting and exclusions for the 1.8. No replaceable bulb has been put in the US sealed beam. P446-29 prints 6/12 V. P448-17 specifies 12 V for the same H3 number.

| PET and replacement references | Glass Ø × body length | Datum and features |
| --- | --- | --- |
| [900 631 130 90](https://www.alleuro.com/Parts/Flosser/072601-012400) · Flösser 3329 F2, 35 W | 36 × 67 limits | BA20s. Unequal 4.5 and 3 keys project 2 from the 20.1 shell. Light center 30 above the key face. |
| [900 631 125 90](https://www.design911.co.uk/parts/90063112590/) · [OSRAM H1 64150](https://www.osram.com/ecat/ORIGINAL%20LINE-Halogen%20headlight%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057023/ZMP_61208/) | 8.5 × 62.5 | P14.5s, 24 flange with chord and 14.4 axial-view pin separation along the major direction. Filament starts at 25 and spans 5. |
| [900 631 126 90](https://www.design911.co.uk/p/halogen-bulb-h3-12v-55w-90063112690/) · [OSRAM H3 64151](https://www.osram.com/ecat/ORIGINAL%20LINE-Halogen%20headlight%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057023/ZMP_61217/) | 11.5 × 42 excluding lead | PK22s 22.2 keyed flange. Transverse 5 filament centered at 18. [Ushio 1000789](https://prolight.info/pdf_specs/Ushio_Graphic_Arts.pdf#page=35) supplies the 110 lead reference. The free bend follows two tangent arcs. |
| [999 631 202 90](https://www.delawareporscheparts.com/oem-parts/porsche-bulb-99963120290) · [OSRAM H4 64193](https://www.osram.com/ecat/ORIGINAL%20LINE-Halogen%20headlight%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057023/ZMP_61180/) | 17 × 82 | P43t, 43 flange, 38 register, 7.95 and 6 keys. The driving filament runs from 22.3 to 26.8. Passing filament starts at 28.5. |
| [900 631 109 90](https://sierramadrecollection.com/products/porsche-euro-headlight-bulb-12-volt-45-40w-p45t-900-631-109-90) · Flösser 3940 R2, [45/40 W length reference](https://wlw-1-company-facts-media20191122174836234900000006.s3.eu-central-1.amazonaws.com/0b5bf115-7c8b-4ded-86a0-86f4ad0a64db.pdf#page=91) | 41 × 75 | P45t with 47, 44.8 and 41.3 steps and 2.9 slot. U-shaped driving coil envelope. Passing filament starts at 28.5. |

The [Flösser drawings and product photographs, PDF pages 14, 17, 19 and 34](https://flosser.com/fileadmin/user_upload/50-downloads/2024/Floesser_Katalog_2024_A4_16_08_23.pdf#page=34) guide the globe, sealed tips, retainers and terminals. [Tungsram PDF pages 8 and 17](https://www.lamptech.co.uk/Documents/Components/Tungsram%20-%20Lamp%20Components%20-%20Caps%20-%20199x%20HU.pdf#page=17) dimension the caps. [UN R37, sheets H1, H3 and H4](https://digitallibrary.un.org/record/640039/files/E_ECE_324_Rev.1_Add.36_Rev.5_E_ECE_TRANS_505_Rev.1_Add.36_Rev.5-EN.pdf#page=26) and [R2](https://digitallibrary.un.org/record/640039/files/E_ECE_324_Rev.1_Add.36_Rev.5_E_ECE_TRANS_505_Rev.1_Add.36_Rev.5-EN.pdf#page=135) give the reference planes, axial limits and filament layout. Both passing filaments span 5.5 above shields with 15° edges.

[Geometry and gauge tests](road_lamps.py) probe the flange flats, keys, notches, terminal holes, glass walls, filament locations and shields as applicable, before export and on imported STEP. H1, H3 and H4 use maximum forward reaches of 44, 32 and 55. The 46 R2 reach, F2 solder height, forming details, blade dimensions and positions, supports, lead termination, glass thickness and black mask boundary are estimates. One continuous inspection solid per lamp with a sealed void. The geometry does not establish connector fit, optical performance or regulatory compliance.

### Signal and interior lamps

[Inspect the lamps](https://tk0130.github.io/Open-914/#petsignallamps) · [PET positions and downloads](index.md#signal-and-interior-lamps) · [Rear housing trial](lamp-check.json)

![Dual-contact and single-contact lamps and 6411 festoon](lamp-review.png)

![2721 wedge with folded leads and two sizes of bayonet lamp](small-lamp-review.png)

Each service lamp is one selectable, closed solid with an enclosed air space. The viewer separates the glass, contacts, cap and internal wires for shading. Lengths below are overall dimensions of replacement designs. Glass diameter excludes the cap and projecting pins. The nominal light center is measured from the reference plane on the glass side of the locating pin, not from the solder button.

| PET number | Cross-reference and engineering drawing | Glass Ø × overall | Interface | Light center |
| --- | --- | --- | --- | --- |
| 900 631 127 90 | [21 W cross-reference](https://www.europaparts.com/bulb-n0177322.html) · [OSRAM 7506](https://www.osram.com/ecat/Lamps%20with%20metal%20bases-Signal%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057060/ZMP_1285824/) · [CEC 7506](https://cecindustries.com/attachments/miniature/7506.pdf) | 26.5 × 52.5 | BA15s | 31.8 |
| 900 631 128 90 | [21/5 W cross-reference](https://www2.autohausaz.com/pn/7528) · [OSRAM 7528](https://www.osram.com/ecat/Lamps%20with%20metal%20bases-Signal%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057060/ZMP_1285850/) · [CEC 7528](https://cecindustries.com/attachments/miniature/7528.pdf) | 26.5 × 52.5 | BAY15d | 31.8 primary |
| 999 631 115 90 | [US 1157 cross-reference](https://www.finditparts.com/products/1607969/wagner-1157) · [CEC 32/3 CP](https://cecindustries.com/products/miniatures/mindetails.php?SentPartNum=1157) · [1157 drawing](https://cecindustries.com/attachments/miniature/1157.pdf) | 26.5 × 50.8 | BAY15d | 31.75 primary |
| 900 631 104 90 | [5 W cross-reference](https://www.autodoc.parts/car-parts/oem/90063110490) · [OSRAM 5007](https://www.osram.com/ecat/Lamps%20with%20metal%20bases-Signal%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057060/ZMP_1285783/) · [CEC 5007](https://cecindustries.com/attachments/miniature/5007.pdf) | 16 × 37.5 | BA15s | 19 |
| 900 631 103 90 | [4 W cross-reference](https://www.design911.co.uk/p/side-light-bulb-12v---4w-ba9s_2-2/) · [OSRAM 3893](https://www.osram.com/ecat/Lamps%20with%20metal%20bases-Signal%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057060/ZMP_1285781/) · [CEC 3893](https://cecindustries.com/attachments/miniature/3893.pdf) | 8.8 × 27.4 | BA9s | 15 |
| 900 631 106 90 | [10 W cross-reference](https://944shop.com/collections/all-944-base-parts/products/light-bulb-interior-luggage-compartment-light-6411-12v-10w-900-631-106-90) · [OSRAM 6411](https://www.osram.com/ecat/ORIGINAL%20-%20FESTOON-Signal%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057062/ZMP_60849/) · [CEC 6411](https://cecindustries.com/attachments/miniature/6411.pdf) | 11 × 41 | SV8.5-8 | axial |
| 900 631 129 90 | [Porsche wedge callout](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=416) · [CEC 2721](https://cecindustries.com/attachments/miniature/2721.pdf) | 5 × 19.1 | W2×4.6d | 10.2 from the 4.3 gauge station |

For the four European bayonet lamps the principal filament positions, bearing planes and cap types follow [UN R37 Rev 5, pages 115, 118–120, 138 and 144](https://digitallibrary.un.org/record/640039/files/E_ECE_324_Rev.1_Add.36_Rev.5_E_ECE_TRANS_505_Rev.1_Add.36_Rev.5-EN.pdf#page=115). [Tungsram pages 6, 7 and 9](https://www.lamptech.co.uk/Documents/Components/Tungsram%20-%20Lamp%20Components%20-%20Caps%20-%20199x%20HU.pdf#page=6) give the pin diameters, projection and shell lips. The 19 and 13.1 cap options, 7.5 and 5.9 contact-to-plane dimensions, 3.2 BAY15d stagger and 7 pitch between contacts are working selections from the cap series and [IEC 60061-1 sheets 7004-11A, 11B and 14](https://www.elec.ru/files/2019/06/14/gost_IEC_60061-1-2014.pdf#page=43). CEC shows 2.8 transverse and axial separation for the second 7528 filament. Coil outlines, support bends, stem, glass wall and transitions remain estimates. The solid is unsuitable for electrical, optical, mass or thermal analysis.

The 7506 and 7528 use the OSRAM 52.5 length. CEC shows a shorter 50.8 maximum. The glass diameter for 5007 is 16 on OSRAM and up to 19 in the CEC drawing. The wedge uses the more detailed CEC drawing with a 4.6 wide press and 0.30 folded leads, 2 across leads. [OSRAM 2721](https://www.osram.com/ecat/Lamps%20with%20glass%20wedge%20bases-Signal%20lamps-Car%20lighting-Automotive/gb/en/GPS01_1057061/ZMP_61004/) instead gives 20 overall. The 1157 uses the 15.24 shell limit, 4.75 contact diameter and 7.5 contact pitch on the US drawing. Its 32/3 candlepower rating is distinct from the 21/5 watt designation. The 18 W festoon, 2 CP marker and unnumbered 32 CP options stay open. Do not infer a North American substitution from a matching lamp cap.

![US 1157 replacement compared with P21/5W and P21W at separate magnifications](lamp-us-review.png)

**The modeled rear lights need a service-clearance check.** [FreeCAD](lamp_check.py) extracted four bore centers per side from the existing housings. The study assigns P21W at |Y| 461 and 771, T4W at 551 and either P21/5W or 1157 at 609. The shorter 1157 increases the trial axial clearance to the lens from 26.5 to 28.2. With each pin reference plane temporarily centered on the rear wall, the smallest case gap is 1.64 and smallest lens gap 26.5. These are trial stations. The actual sockets and installed depths have not been established.

Moving the widest glass section to the wall gives a different result. All six 26 apertures interfere with 26.5 glass by 0.25 radially. The 14 openings clear 8.8 glass by 2.6 radially. The T4W cap including pins spans 10.6. Verify the original glass, removable socket, openings and direction of service before resizing holes. The lamp envelopes are replacement references and the housing remains a placeholder. The check makes no claim about interference in a real car.

### Split cotter pins

[Inspect straight pins in 3D](https://tk0130.github.io/Open-914/#petcotters) · [Numbers and PET pages](index.md#split-cotter-pins)

![Half-round wire, loop and the two lengths of leg](cotter-review.png)

* Porsche shows [900 021 008 0A at 2 × 15 with a looped head](https://files.porsche.com/f/332100/f035e86f54/originale-02-porscheclassic-teilespezial-lowres-enus.pdf#page=15). The [pedal parts cross-reference](https://www.parts-wise.com/knowledge-base/workshop-guides/pedal-cluster-rebuild-porsche-911/) connects 900 021 008 00 with that replacement and lists 900 021 015 00 at 3 × 20. Page 282 supplies the size for the two earlier unsized 702-00 entries on page 281.
* See also [N 012 521 1 at 2 × 20](https://www.mavment.com/en/hardware-and-special-tools-spare-parts-porsche-356/5809-cotter-pin-2x20-n0125211.html), [900 021 013 00 at 2 × 25](https://www.aasesales.com/products/f7d-b52-i-s53-t-105692) and [N 012 515 1 at 2 × 15](https://www.design911.com/diagrams/d/49428/0/). For 900 021 002 02, [914 page 324](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=324) sets 1.5 × 10. Do not transfer dimensions from other applications in [the replacement family](https://www.boutiqueporschemarseille.fr/produit/90002100101-goupille-fendue-porsche/).
* [Viteria Emiliana page 121](https://www.viteriaemiliana.it/storage/downloads/file/60754a1dc017e.pdf#page=121) tabulates 1.5, 2 and 3 hole designations with shank ranges 1.30–1.40, 1.70–1.80 and 2.70–2.90. [Westfield](https://www.westfieldfasteners.co.uk/Standards/Pin-Cotter.html) calls the outer two series 1.6 and 3.2. These studies keep the Porsche labels. [Length runs from the underside of the eye to the short leg](https://www.normteile-leinigen.de/Blog/splint). Eye width, closed shank and extra leg length use range midpoints. The two tangent neck bends, square cuts and 0.02 separation of the flats are estimates.

Each pin is one continuous half-round sweep. The independent volume calculation includes the wire centroid offset around the eye. The straight legs clear a cylindrical hole of the PET size and the head obstructs further insertion in a rigid test block. No spread, bending load, retention performance or fit to a production ball joint, castle nut or pedal has been established.

### Radial retaining clips

[Compare seven numbers](https://tk0130.github.io/Open-914/#petretainers) · [Callouts and files](index.md#radial-retaining-clips) · [Groove tests](clip-check.json)

![Three retaining clips at independent magnifications](retainer-review.png)

The [heater control](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=166) position 12, [reverse switch](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=179) position 20, [shifter](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=273) position 5 and [headlamp](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=443) position 28 show radial retainers. Supporting listings include [900 116 003 02](https://944store.com/products/porsche-900-116-003-02-circlip-90011600302), [900 116 003 09](https://www.boutiqueporschepoitiers.fr/produit/90011600309/), [N 012 432 1](https://www.ecstuning.com/b-genuine-volkswagen-audi-parts/e-clip-priced-each/n0124321/), [N 012 435 1](https://914rubber.com/5mm-circlip-for-porsche), [900 116 007 01](https://www.boutiqueporschemarseille.fr/produit/90011600701/), [N 012 439 1](https://oemwolf.com/oem-parts/n0124391.html) and [N 012 439 2](https://www.oemvwshop.com/n-0124392-retaining-washer-p451925/).

**Interpretation under test.** The PET size is treated as a DIN 6799 groove diameter. [Böllhoff](https://eshop.boellhoff.de/out/media/pdf/DIN_6799_Stahl_Federstahl___de.pdf) and [Viteria Emiliana](https://www.viteriaemiliana.it/storage/prodotti/file/58c2b79814499.pdf) give the throat, maximum OD, thickness and shaft range. The 21° entry flare, internal radii, contact arcs and die relief are estimated. Relief radius was set to 86% of outer radius using the [Westfield reference masses](https://www.westfieldfasteners.co.uk/Standards/Clip-EClip.html) at an assumed 7.85 g/cm³. The resulting masses are within 2.4% by construction. The stamped edges and residual spring set need measurement.

[FreeCAD trials](clip_check.py) seat each part on both shaft limits at nominal groove diameter. All touch the groove without material overlap and engage the shoulder after the nominal clearance is consumed. The test uses rigid bodies. It does not measure installation force, load capacity or springback.

**Headlamp fit is unresolved.** The 8 groove calls for a 9–12 shaft, 1.05 groove width and 1.8 minimum end land. Both modeled carriers and both cranks in [lighting.FCStd](../lighting.FCStd) have straight 7.90 pins inside 8.00 sleeve bores. They extend only 1.50 and 1.00 beyond the sleeves, leaving deficits of 1.35 and 1.85 even before washer 914 750 191 10. Check an original pin, sleeve, washer and clip as a set before changing diameters or interpreting the PET 8 as a shaft size. No installed geometry changed.

### Toothed lock washers

[Inspect eight numbers](https://tk0130.github.io/Open-914/#pettoothedwashers) · [CAD and 17 PET positions](index.md#toothed-lock-washers) · [Front bumper results](bumper-washers.json)

![External, internal and countersunk tooth forms](tooth-review.png)

The [period VW standard parts list, N-4](https://www.thesamba.com/vw/archives/manuals/type3_parts_book/Type_3_Parts_Book_Group_N_Standard_Parts.pdf#page=5) assigns N 012 121 2 to DIN 6797. [Porsche Originale 02, page 32](https://files.porsche.com/f/332100/c67fd34016/originale-02-ww.pdf#page=32) shows the external form on 900 114 014 01. P282-28 supplies A4.3 for its unsized repeat on P442-09. P368-34 gives A4.3 for 900 114 006 01. The other selections follow the 914 PET with supporting references for [A6.4](https://www.rosepassion.com/de/n0421213-p891-zahnscheibe-a-6-4-mm-P891), [J6.4](https://www.rosepassion.com/en/shake-proof-washer-P890), [A8.4](https://www.porsche.at/media/Kwc_Basic_DownloadTag_Component/4740-45397-124808-downloadTag/default/6ecdd181/1748941295/kat092-d-911-77-katalog.pdf#page=195) and [V5.3](https://www.autoatlanta.com/pages/914-70-76-parts/804-00?pn=91453190311). Verify the original stamping and plating on each number.

Güde tables supply minimum ID, maximum OD, stock thickness and counts for [6797 A](https://www.guede.net/wp-content/uploads/2019/02/DIN6797A_en.pdf), [6797 internal](https://www.guede.net/wp-content/uploads/2019/02/DIN6797I_en.pdf) and [6798 V](https://www.guede.net/wp-content/uploads/2019/02/DIN6798V_en.pdf). Use eight teeth at twice stock height for A and J, following the [height reference](https://www.lindstromfasteners.com/wp-content/uploads/2016/09/lindstromManual2.pdf#page=52). V has 14 serrations on a 90° seat. The [ruled fingers](toothed.py) approximate cut depths, gaps and twist, with constant projected thickness through the twist. The trial V edge rise is 0.22. At 7.85 g/cm³ the A and J masses differ from the table by up to 12%. V gives 0.170 g between [Beneri](https://www.beneri.com/en/prodotto/din-6798-v) at 0.142 and Güde at 0.200. All 70 teeth are probed after STEP import.

The [bumper trial](bumper_washers.py) follows the bolt, J8.2 and wide washer order suggested by P305-20/22/24 and P306-09/11/13. The 24 OD washer clears in all three stacks. The 900 114 021 01 tips have just 0.10 radial clearance over the M8 shank. The modeled 0.40 fillet overlaps the teeth by 0.0058, 0.0136 and 0.1667 mm³ at free, half and zero rise. A rigid axial shift of 0.1354 would reach tangency. Check the actual bolt neck and washer edges before changing either part. The trials omit elastic deformation, embedding and preload.

### Curved and wave washers

[Inspect the seven numbers](https://tk0130.github.io/Open-914/#petformedwashers) · [FreeCAD, STEP and PET positions](index.md#curved-and-wave-washers) · [Steering wheel trial](column-washer.json)

![Free steering washer and two smaller spring forms](formed-review.png)

**The B18 washer does not fit the current upper shaft model.** The [P238 illustration and list](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=238) place N 012 239 1 next to the M18 × 1.5 nut. [Sierra Madre](https://sierramadrecollection.com/products/porsche-steering-wheel-nut-lock-washer-356-911-912-914-50-89-n-012-239-1) gives 19 × 33 for the 914 replacement. Use that diameter in preference to the generic 34. The 1.6 stock is a DIN assumption.

The [column check](column_washer.py) measures 2.00 between the current hub and nut faces. At a trial height of 2.00 the wave clears the two faces but overlaps the shaft by 8.71 mm³. Even a flat 1.60 washer pushed all the way up against the nut encounters a 19.56 shaft diameter at its bottom face. That leaves 0.28 radial interference and 4.30 mm³ of overlap. Check the original shoulder profile, wheel seat, nut height and washer before changing the [column model](../axle/column.py). The horn pad is clear in all four centered trials. No spring rate, preload or installed position is inferred.

* Type A uses the [Böllhoff 137 A dimensions](https://eshop.boellhoff.de/out/media/pdf/DIN_137_A_Edelstahl_A2___en.pdf#page=1). PET specifies A7 for 900 028 030 01 and A8 for 900 028 004 01 and [N 012 229 3](https://pecas.vw.com.br/produto/arruela-vw-n0122293/7760). See also [VW N-5](https://www.thesamba.com/vw/archives/manuals/type3_parts_book/Type_3_Parts_Book_Group_N_Standard_Parts.pdf#page=6) for earlier A8 and B18 numbers. The A7 and A8 models are bent about one axis with constant normal thickness and cylindrical projected edges.
* Type B uses the [WASI tables on pages 50–51](https://www.wasi.de/fileadmin/wasi/pdf/Kataloge/Kataloge/WASI_NORM-Katalog_2105_DE.pdf#page=51). [Porsche Originale 02](https://files.porsche.com/f/332100/c67fd34016/originale-02-ww.pdf#page=36) confirms 900 028 006 01 as B3. [The front axle diagram](https://d911api.datadial.net/diagrams/d/49426/0/) confirms B8 × 15 for N 012 241 8. [The earlier Porsche listing](https://www.restoration-design.com/pdf/PET%20catalogues/PORSCHE%20356B%20%20356C%201960-1965.pdf#page=188) corroborates B12 for 900 028 014 01. The three-wave profile follows the same assumption as the wave washer tray. The model uses the midpoint of each published height interval. Reimport tests sample both faces at 48 positions per washer.
* 900 028 003 01 is A6 on page 317 and B6 on page 369. N 012 028 1 has no size at P223-50 and conflicting [A10](https://www.porsche.at/media/Kwc_Basic_DownloadTag_Component/4740-45397-124824-downloadTag/default/8594ee1e/1778489647/kat014-d-944-91-katalog.pdf#page=198) and [B10](https://www.porsche.at/media/Kwc_Basic_DownloadTag_Component/4740-45397-124822-downloadTag/default/199e77cf/1777464496/kat005-d-944-85-katalog.pdf#page=131) references. Both remain open.

### Wide washers

[Inspect six numbers](https://tk0130.github.io/Open-914/#petwidewashers) · [PET rows and CAD](index.md#wide-washers) · [Eight centered trials](washer-check.json)

![Wide washer diameter and thickness references, each scaled separately](wide-review.png)

* [Porsche Dijon](https://www.boutiqueporschedijon.fr/pieces/944/944/1982/809-000/) gives 4.3 × 12 for both 900 151 028 02 and 028 01. [Porsche Poitiers](https://www.boutiqueporschepoitiers.fr/pieces/944/944-2/1986/812-005/) and [Sierra Madre](https://sierramadrecollection.com/products/porsche-washer-5-3mm-x-15mm-all-356s-911-50-77-900-151-027-03) support 5.3 × 15 for 900 151 027 02 and 027 03. The 1 and 1.2 thicknesses follow the [DIN 9021 table](https://kunden.stahlgruber.de/Kataloge/verbindungsteile/data/pdf/72424.pdf#page=1). [N 011 663 1](https://oemwolf.com/oem-parts/n0116631.html) lists all three dimensions at 3.7 × 11 × 0.8.
* For 900 151 008 02 the [1974 US bumper listing](https://www.stoddard.com/en/diagrams-porsche-914-1974-eu-914-4-2-0-manual-gearbox-5-speed/bodywork-271/front-and-rear-bumpers-bumper-rubber-element-3579/90015100802-90015100802-8mm-x-24mm-yellow-zinc-washer-2-required-1974-through-1976-for-united-states-of-america-only-90015100400-90015100402-90015100800-90015101502-90015103002-n0116703-n0116706-3072) gives 24 outside. Use the 914 PET bore of 8.4 and the table's 2 thickness. The [later 993 listing](https://www.rosepassion.com/en/diagrams-porsche-993-1998-eu-993-carrera-2-cabrio-manual-gearbox-6-speed/bodywork-271/trim-glove-box-cover-lock-3741/90015100802-p11874-washer-left-hand-drive-a-8-4-x-25-x-2-mm-for-united-states-of-america-only-90015100400-90015100402-90015100800-90015101502-90015103002-n0116703-n0116706-11874) gives 8.4 × 25 × 2 for the same number. The tray favors the 914 reference. Verify the outside diameter and the fit at the hinge separately. Letter prefixes differ across PET pages. Edge rolls, hardness and coatings remain unknown.

[The gauge script](washer_check.py) compares individual hardware solids from pages 261, 305, 356 and 383. All five centered tapping screw trials clear the modeled bores, with 0.040 or 0.085 radial margin. Deliberately exceeding each margin by 0.025 produces contact. In the three hex bolt trials, placing a square bore edge directly against the underhead fillet produces interference. The M5 trials clear after 0.0064 axial movement and M8 after 0.0536, bracketed to ±0.002. These are isolated two-part trials. P305 also lists a shake-proof washer at position 18. Actual stacking order, edge breaks and fillets must be established before drawing conclusions about installation.

### Metric machine screws

[Inspect the eighteen fasteners](https://tk0130.github.io/Open-914/#petmachinescrews) · [All 29 PET positions](index.md#metric-machine-screws) · [Paired thread gauges](machine-check.json)

![Cheese head, slotted pan and cross drive details](machine-review.png)

| Family | Evidence and decisions |
| --- | --- |
| N 010 6 and N 010 7 | [VW standard parts, N-2](https://www.thesamba.com/vw/archives/manuals/type3_parts_book/Type_3_Parts_Book_Group_N_Standard_Parts.pdf#page=3) identifies the slotted DIN 84 cheese heads. The [DIN 84 table, page 2](https://kishorindustries.in/img/pdf/din-84-slotted-cheese-head-screw.pdf#page=2) supplies head diameters, heights, minimum slot widths and depths and root fillets. For N 010 703 2 the 914 page 124 and VW agree on M4 × 8, resolving the abbreviated “AM 4,8” on page 396. |
| N 010 710 8 | [Paruzzi](https://www.paruzzi.com/en/cylinder-screw-with-flat-slotted-head-m6/4841) links the older N 010 710 1 and confirms 10 under the slotted head. [The service set with washer](https://sierramadrecollection.com/products/porsche-engine-shroud-screw-with-washer-6mm-x-10mm-55-77-n-010-710-8) does not establish a captive washer. Compare N 011 652 1 in the flat washer tray. |
| N 010 802 2 and N 010 811 1 | VW N-2 supplies the missing M3 × 6 and M5 × 8 sizes on PET page 428. [DIN 85 slot and head dimensions](https://www.fastenersfixingsandtools.co.uk/assets/file/pdf/DIN%2085%20PAN%20SLOT%20SCREW.pdf) distinguish these heads from the taller cheese series. |
| N 014 1 and 900 146 | [VW N-7](https://www.thesamba.com/vw/archives/manuals/type3_parts_book/Type_3_Parts_Book_Group_N_Standard_Parts.pdf#page=8) identifies N 014 127 4 and N 014 140 5 as DIN 7985. [N 014 145 3](https://tk-carparts.de/linsenschraube-6-x-30-n0141453) and [N 014 142 3](https://www.buslab.com/product-p/n0141423.htm) corroborate lengths of 30 and 20. [Porsche's 900 146 044 02](https://www.boutiqueporschepoitiers.fr/produit/90014604402-vis-tete-bombee-porsche/) also describes a domed head. The cross drive on the other numbers is inferred from the series. The [DIN 7985 H drawing and photos](https://tashev-galving.com/files/spec/012%20ITT%20217.pdf) give nominal height, maximum diameter, cross width and the penetration range. |

[The thread generator](machine.py) uses the [upper external major diameters](https://www.rcfastener.com/documents/RC_Specs/Metric_Socket_Threads_5G_6G_ISO965.pdf) with a [60° metric profile](https://www.muraki-ltd.co.jp/tool/products/cut/pdf/fmt_threading160506.pdf#page=32). Two rational arcs form each H/6 root. The 1/8 pitch crest fades at both ends. Thread lead, runout, head edge rounding, crown radius, aspect of the cross and end finish are estimates. The tables postdate the car and do not certify a tolerance class for a Porsche original.

At the DIN 84 reference density of 7.85 g/cm³ the seven screws with tabulated lengths are within 2% of the approximate masses on page 2. M6 × 10 gives 3.885 g against 3.92 g. M6 × 15 falls between table rows and is excluded from that comparison. This checks scale and displaced volume only.

The STEP check probes crest, flank and valley locations plus the drive on each screw. [Independent paired gauges](machine_check.py) use the actual FreeCAD solids at eight clockings and eight axial offsets per clocking. M4, M5 and M6 have modeled minimum radial differences of 0.011, 0.012 and 0.013 respectively on the sampled lines. Both surfaces bracket their targets within 0.003. Moving by half a pitch deliberately puts material from both members at all 24 control points. This checks thread geometry at the center of engagement, without simulating entry, coatings or load. The pairs are test fixtures and do not specify hardware combinations on the car.

### Raised countersunk tapping screws

[Inspect the screws](https://tk0130.github.io/Open-914/#pettrimscrews) · [Twelve numbers, dimensions and PDF positions](index.md#raised-countersunk-tapping-screws)

![Sill and trim screw details](trim-review.png)

The 914 parts book specifies **B** followed by thread size and length. Here the length runs from the tip to the head rim, **including the 80° seat and excluding the dome**. The upper thread diameters and pitches follow the [1970 DIN 7970 sheet](https://pichgostaran.com/wp-content/uploads/2024/04/DIN-7970.pdf#page=1). The [DIN 7983 H drawing](https://itgcontrol.com/pdfs/din7983_h.pdf) establishes the seat angle and length planes. The [Wegertseder table](https://www.wegertseder.com/Download/techdat/DIN-7983-Linsen-SENK-Blechschrauben-Phillips-Kreuzschlitz-H-C-mit-Spitze.pdf) supplies the head, rise and recess mouth. For 2.9 the latter gives 5.5 over the head where ITG gives 5.6. The tray uses 5.5. The [IPS comparison](https://www.ips-kts.com/imported-assets/PDF/1066262-datenblatt1.pdf) shows further differences from modern ISO parts.

* [P339 and P340](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=339) show a change at chassis 47329 18919. Keep [900 145 041 00](https://www.boutiqueporscheparis.fr/produit/90014504100/) separate from [900 145 104 01](https://www.boutiqueporschepoitiers.fr/produit/90014510401/) and N 014 087 5. Both later numbers list black. Their equal 3.5 × 16 envelope does not imply two sets of ten are required. [VW's period list, page N-7](https://www.thesamba.com/vw/archives/manuals/type3_parts_book/Type_3_Parts_Book_Group_N_Standard_Parts.pdf#page=8) identifies the chrome N 014 087 3 as DIN 7983. [Porsche's 924 catalog](https://www.924gt.com/docs/924petcatalogue.pdf#page=252) calls N 014 087 5 raised countersunk.
* [900 145 006 02](https://www.mavment.com/en/interior-spare-parts-porsche-356/3705-countersunk-head-screw-b35x19-90014500602.html) independently confirms the 3.5 × 19 countersunk version. [Another 900 145 screw](https://sierramadrecollection.com/products/porsche-screw-3-9-x-9-5-900-145-043-00) shows the oval Phillips form. The H drive is a family assumption. Verify original drive, color and head dimensions. The 4.8 × 22 with unspecified head, the 900 140 series and the inconsistent 900 143 description on P364 remain open.

The spherical cap is calculated through the rim and uncut crown. Penetration estimates use the same size pan screw gauges. The wing rake, corner relief, runout and tip flat remain estimates. Probes check both sides of the cone at three radii, the recess, crest, root and pitch before and after STEP. The twelve STEP screws passed 741 ridge and valley pairs. An 80° seat needs its matching countersink. No body hole size or installed fit is implied.

### Panel tapping screws

[Compare the 21 part numbers](https://tk0130.github.io/Open-914/#petpanelscrews) · [Callouts and downloads](index.md#panel-tapping-screws)

![Head, point and flat pilot on three 914 tapping screws](panel-review.png)

Use the underhead length on the linked 914 PET page for each number. For example, the [roof drawing](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=367) shows the trim attachments at positions 4, 17 and 19. These 31 occurrences resolve to 15 nominal shapes. Separate part numbers can have the same external dimensions. The year, finish, replacement history and tip still matter.

* The [July 1970 DIN 7970 drawing and table](https://pichgostaran.com/wp-content/uploads/2024/04/DIN-7970.pdf#page=1) specifies the thread and distinguishes the **B cone** from the **BZ flat pilot**. See also the [illustrated correspondence to C and F](https://media.boellhoff.com/files/pdf12/technik-rund-um-schrauben-de-8100311112.pdf#page=70). For example, 4.2 uses 1.41 pitch, 4.22 major and 3.10 root upper limits. The 2.90 pilot belongs only to BZ. The [modern ISO table](https://www.fasteners.eu/tech-info/ISO/1478/) rounds this pitch to 1.4.
* The [period VW standard parts list](https://www.thesamba.com/vw/archives/manuals/type3_parts_book/Type_3_Parts_Book_Group_N_Standard_Parts.pdf#page=7) identifies N 013 948 1 and N 013 968 1 as DIN 7981. [ECS](https://www.ecstuning.com/b-genuine-porsche-parts/philips-head-tapping-screw-priced-each/90014301601/) identifies the Phillips drive for 900 143 016 01. The rest of the tray uses this pan head and H recess as a hypothesis. The [DIN 7981 table](https://krepcom.ru/upload/iblock/956/DIN-7981_orig.pdf#page=2) is a later edition. Head diameter and uncut crown height use its upper dimensions. The roll into the crown, tapered wing sections and bottom of the recess are estimates. Gauge depth is a reference for the loft, not a measured socket depth.
* Additional size checks include [900 073 507 01](https://old.stoddard.com/90007350701.html), [900 143 016 01, 016 02 and N 013 959 3](https://www.rosepassion.com/en/90014301601-p145734-screw-b-3-5-x-16-mm-90014301602-n0139592-n0139593-n0139598-P145734), [900 143 046 01](https://www.fvd.net/en/shop/tapping-screw-set-b-4-8-x-16-contains-10-screws-90014304603set-90014304601~p314472), [900 143 051 01](https://www.boutiqueporschenantes.fr/produit/9001430510B/) and [N 013 975 4](https://www.autoatlanta.com/detail.php?partnumber=RN0139754). For N 013 956 7 the [914 page 383](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=383) specifies BZ. [Other applications](https://www.boutiqueporschetoulon.fr/pieces/959/959/1988/804-006/) include different tip descriptions. Keep the 6.5 length even though the later table gives no mass for this combination.
* **Open conflicts.** N 013 958 7 changes both thread and length on page 419. N 013 968 7 and 900 143 097 01 switch from BZ to B between pages 315 and 383. These three numbers remain open. Check an original before substituting a different end. A pointed screw can project into trim or wiring.

The helical flanks have a 60° included angle over the full thread. The conical core has a 45° included angle and a 0.05 tip flat. Runout length, pilot transition and crest fade are estimates. Native and STEP checks sample material on each ridge and air half a pitch away, probe the diameters in the full turns and check the point and recess. The reimport sampled 1,063 ridge and valley pairs. As a scale check at 7.85 g/cm³, the 4.2 × 13 B model gives 1.62 g against the later table's approximate 1.50 g. The 5.5 × 25 B gives 4.63 g against 4.76 g. The dimensions use upper limits and the driven recess is estimated. These checks do not establish pilot hole dimensions, holding torque or interchangeability.

### Crankshaft seals and flywheel shims

[Both seals](https://tk0130.github.io/Open-914/#petshaftseals) · [Shim comparison](https://tk0130.github.io/Open-914/#petendfloat) · [Trial against both crank models](shaft-check.json)

![Fan and flywheel crank seals and 0.30 mm shim](shaft-review.png)

The [Type 4 shim listing](https://shopping.flat4.co.jp/html/products/detail/11713) gives 75.4 OD and 58.6 ID. [GoWesty](https://gowesty.com/products/flywheel-shim-various-sizes) matches the six part numbers and thicknesses on [Porsche page 83](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=83). [VW Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_uk/part/021105281) lists a 76 mm envelope for the 0.30 ring. The working series uses the more specific replacement dimensions, with thicknesses 0.24, 0.30, 0.32, 0.34, 0.36 and 0.38. The other 0.24 entry 021 105 292 stays open pending independent section dimensions.

[The FreeCAD check](shaft_check.py) places each shim separately against the existing outboard thrust face at X 1691, with axis Y 0, Z 216. Both the GA20 and BankCore crankshafts have a 60 diameter at that plane. Each trial intersects the shaft by 0.70 radially, or 31.30–49.55 mm³ depending on thickness. The modeled flywheel starts at X 1721.1. Confirm the flywheel hub, shaft step, bearing flange and actual shim seat before adjusting any of them. This trial does not determine end play or which stack to use.

* 021 105 247 A follows [Elring 040.363](https://www.kmotorshop.com/en/article-detail/view/66265/shaft-seal-crankshaft-040-363-elring-021105247a-021-105-247-b-0326-22), 42 × 62 × 10 with dust lip. 029 105 245 B follows [the flywheel seal](https://www.fvd.net/en/shop/crankshaft-to-flywheel-seal-hi-75x95x10mm-029105245b~p297843) and [Elring 326.798](https://www.intercars24.ee/products/294609-shaft-seal-crankshaft-el326798), 75 × 95 × 10 without dust lip. The section uses [radial seal construction drawings](https://dichtomatik.fst.com/-/media/files/dichtomatik/solution-sheets/en/dichtomatik_radialshaftseals_brochure_en_2026.pdf#page=8) to distinguish the two profiles. Carrier thickness, flexible web, contact angles and spring pocket are estimates. The lips meet a nominal shaft without preload. Neither reinforcement nor spring is modeled separately.
* For 021 105 279, [Elring 762.270](https://www.kmotorshop.com/en/article-detail/view/85214/seal-ring-762-270-elring-021105279-021-105-279-40-76472-00) gives 58.6 ID, 64.6 OD and 3 section. The [914Rubber listing](https://914rubber.com/crankshaft-to-flywheel-o-ring) gives 50 × 1. Verify against an original groove. For 999 701 006 40, [Stoddard](https://old.stoddard.com/99970100640.html) gives 8 × 2. This case seal appears in the broad kit list and needs a vehicle applicability check.

### Pins and detent ball

[Inspect the eleven parts](https://tk0130.github.io/Open-914/#petpins)

![Cross section of the coiled pedal pin, slotted gearbox pin and recessed drive](pin-review.png)

**900 309 002 00 requires particular care.** The [914 clutch pedal discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/797603-possible-new-room-needed-shed-3.html) identifies a spiral construction and describes failures with split replacements. The [pedal diagram](https://www.design911.co.uk/diagrams/d/49445/90030900200) and Porsche page 282 identify the 6 × 28 application. Both supported occurrences have the same number on plate 702-00.

The model follows the [2¼-turn SPIROL section](https://www.spirol.com/product/roll-pins/). [SPIROL 47824](https://shop.spirol.com/item/coiled-spring-pins/heavy-duty-coiled-spring-pins-metric/47824) specifies a 6.18–6.40 free OD, 5.85 maximum entry diameter and 1.5 lead. The study uses the midpoint 6.29, a 0.62 strip and a 0.03 space between turns. The last two are estimates. Two smooth rising quadrants link concentric sections. The entry scales the section uniformly. Confirm the original strip gauge, end treatment, material, hardness and duty class. The comparison does not qualify a replacement pin for service.

For four gearbox roll pins and three tensioning sleeves the catalog gives nominal bore and length. The [seat bellcrank sleeve](https://914rubber.com/seat-bellcrank-tensioning-sleeve/) is listed at 3.5 × 24 and the [crankshaft sleeve](https://oemdiagrams.com/p/VW/N0133091) as a spring pin. Compare [the 5 × 24 shift rod pin](https://www.stoddard.com/en/parts-porsche-914-1971-eu-914-6-manual-gearbox-5-speed/clutch-gearbox-parts-115/gearbox-support-134/90030900300-90030900300-roll-pin-for-shift-rod-911-65-89-914-70-76-5-x-24-mm-135-3478-3171). The slotted form is provisional. The free OD midpoint, wall and entry length follow [DIN 1481](https://www.fasteners.eu/standards/DIN/1481/). A 30° taper and a slot allowing the nominal circumference change plus 8% of the hole diameter are modeled estimates. Verify slotted versus coiled construction on the originals. No press load or compressed geometry is implied.

The two dowels use PET dimensions, [DIN 7](https://www.fasteners.eu/standards/DIN/7/) end radii and chamfer lengths with an assumed 15° lead. Compare [the 8 × 25 crankcase pin](https://www.jbugs.com/product/113101111.html) and [the 9 mm detent ball](https://www.mavment.com/en/gearbox-small-appliances-spare-parts-porsche-356/6132-ball-9-mm-parking-lock-n0256672.html).

### Socket head screws

[Inspect twelve part numbers](https://tk0130.github.io/Open-914/#petsocketheads). The 900 067 series uses the hex socket pattern shown by the [M6 × 15 reference](https://www.aasesales.com/products/f7d-s53-3t-b52-i-110435), [M8 × 20 listing](https://www.sandelplan-356.com/Allen-screwt-M8x20-356B-T6-356C) and [900 067 102 02](https://wwspares.com/en/products/90006710202). The second source supplies the missing size on P238-30. Confirm the drive and any head variants on each original. The [DIN 912 / ISO 4762 table](https://www.fasteners.eu/standards/DIN/912/) sets maximum smooth head diameter and height, nominal key width, minimum socket depth, root radius and coarse pitch. The recess has a conical entry and blind drill point. Their angles, the rolled top edge and the thread lead are inferred. The model uses the major diameter without helical flanks.

### Spring washers

[Inspect the split rings](https://tk0130.github.io/Open-914/#petsplitrings) · [Wave washers](https://tk0130.github.io/Open-914/#petwaverings)

![Uncompressed M6 split lock washer, M8 wave washer and the seat adjuster roll pin](spring-review.png)

The [M6 split ring](https://www.heritagepartscentre.com/uk/n0120064-spring-washer-m6.html) and [M5 example](https://www.buslab.com/product-p/n0120053.htm) identify the open helical pattern. For eight B-series numbers the [DIN 127 B table](https://www.fasteners.eu/standards/DIN/127-B/) supplies minimum bore, nominal radial width, material thickness and the range of free heights. The models take the midpoint of the height range, square edges and a provisional 6° gap. Form A hardware and the blank P428-16 entry remain separate.

Ten other numbers use a closed wavy section. Compare the [B5 application](https://www.mavment.com/en/washers-spare-parts-porsche-356/5088-spring-washer-b5-n0122252.html) and [DIN 137 B](https://www.fasteners.eu/standards/DIN/137-B/). Three waves are an assumption from the [spring supplier diagrams](https://internationalsprings.ca/en/downloads/Wave-Washers-DIN-137B.pdf). The table gives the bore, thickness, free height range and default OD. Where printed, the PET OD controls. N 012 242 1 and N 012 242 3 use 18 instead of the generic 21. N 012 241 1 uses 15 per the Porsche table, although a [replacement listing](https://www.aasesales.com/products/da8d-b52-070i-117208) says 14. Confirm bore, diameter and wave count on an original.

The radial sections maintain constant axial thickness. Each model has 12 probes through the stock and 12 outside it. The volume check uses the annular sector area times the thickness. The geometry represents an unloaded part with no elastic deformation or locking performance prediction.

### Threaded nuts

[Inspect the nuts](https://tk0130.github.io/Open-914/#pethexnuts) · [Geometry and thread checks](HexNuts.json)

![M8 and M6 internal thread profiles and the 7 mm VW washer](thread-review.png)

The eight numbers use M4, M5, M6 and M8 basic right-hand threads. For 900 076 010 0B the [M6 listing](https://sierramadrecollection.com/products/porsche-hexagon-nut-m6-356-356a-914-924-928-944-911-959-50-98-900-076-010-0b) agrees with 26 entries. The M4 callout on P116-17 remains open. Compare [900 076 064 02](https://www.design911.co.uk/parts/90007606402/), [the M5 callout](https://www.boutiqueporscheparis.fr/pieces/911-classic/911/1971/107-025/) and [N 011 004 6](https://www.boutiqueporschemarseille.fr/produit/n0110046-n-0110046-ecrou-6-pans-porsche/). Blank sizes on P227-59 and P442-08 stay open.

The [DIN 934 table](https://andrewsfasteners.uk/standards/din-934-hexagon-nuts-basic-dimensions/) gives the wrench and height limits. The model uses upper limits and coarse pitch as a working assumption. The [basic thread dimensions](https://www.roymech.co.uk/Useful_Tables/Screws/iso-metric-thread-dimensions/) set the minor diameter. Each bore is cut with a helical tool with 60° flanks. End chamfers, the root flat and thread entry are model choices. There is no fit allowance, plating, wrench deformation or locking feature. Confirm the series and original thickness before using the section.

The builder probes alternating void and material at half-pitch offsets every eighth turn away from each entrance. The native construction and STEP readback passed 15–20 pairs per nut. The CAD kernel reports C0 continuity on some trimmed sweep faces or edges on M4, M6 and M8. The bodies pass solid validity and transfer checks. Inspect those transitions before reusing the B-reps for further booleans. The smooth bolt studies cannot be used for a thread engagement test.

### Hex bolts

Porsche supplies diameter and underhead length. The catalog also gives 1.5 pitch on two M12 parts and a 22 long thread on N 010 345 5. Other head heights, conventional coarse pitches, wrench sizes and underhead radii follow the historical [DIN 931 dimensional table](https://www.fasteners.eu/standards/DIN/931/). Compare [DIN 933](https://www.fasteners.eu/standards/DIN/933/) for the fully threaded pattern. M5 pitch is 0.8 per the 931 table. The model retains 17 and 19 flats for M10 and M12 pending checks on originals. The assumed 0.3 bearing pad, conical corner chamfer and tip lead are visible in [the generator](build.py).

The smooth major diameter is for envelope review. Only the explicitly specified thread length gets a face split. These solids omit helical flanks, stamps and coatings. Do not use the nominal shank to calculate mass, grip, torque or engagement. Confirm the head and shank on any safety-critical application. N 010 264 4 is modeled at M5 × 20 for three matching entries. [Page 304](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf#page=304) prints 22 instead. That occurrence remains open.

### Flat washers

[Paruzzi's N 011 652 1 reference](https://www.paruzzi.com/en/7-mm-washers-12-mm-wide/7272) specifies a 7 mm bore, 12 mm outside diameter and 1.2 mm height. These are used for the 13 occurrences of this exact number, including one with no printed size.

For the other washers, bores follow PET. Normal-series outer diameters and nominal thicknesses use [DIN 125 A](https://www.fasteners.eu/standards/din/125-A/), taking the midpoint of the thickness limits. The 8.4 × 20 × 2 part uses all three printed dimensions. The [900 025 007 03 listing](https://sierramadrecollection.com/products/porsche-flat-washer-8mm-x-16mm-900-025-007-03) supports a 16 outside diameter. [N 011 524 27](https://www.fvd.net/en-us/shop/washer-m6-4-n01152427~p250521) supports 6.4. The conflicting 5.3 entry and B form rows stay open. The 900 151 series requires the separate [wide washer review](#wide-washers) because an [additional Porsche listing](https://www.boutiqueporschepoitiers.fr/pieces/911-classic/993/1994/304-005/) gives a wider washer than a normal series assumption would predict.

### O-rings

The two dimensions denote free bore and round section, following [Trelleborg's metric sizing convention](https://www.trelleborg.com/seals/-/media/tss-media-repository/tss_website/pdf-and-other-literature/catalogs/o_ring_gb_en.pdf?rev=b94317a6373546488a1ce8275f394180#page=79). The three-value callout for 999 701 124 40 checks independently as 67.5 + 2 × 4 = 75.5. [The thermostat ring](https://www.aasesales.com/collections/porsche-914-engine-transmission/products/f7q-i61-1i-s54-174i-111446) confirms 39.2 × 3 and illustrates the six-cylinder kit issue. For 999 701 084 50, [the gearbox listing](https://www.mavment.com/en/gearbox-hardware-spare-parts-porsche-911-65-73/1776-o-ring-253-24-99970108450.html) agrees with PET pages 184 and 220 on 25.3 × 2.4. Page 221 prints 25.3 × 24.4. That occurrence and one without dimensions remain open. No squeeze or thermal expansion is simulated.

### Flat seals

* PET pages 89 and 172 supply three dimensions for the cylinder rings and thin 10 × 14 shims. For 021 101 343 G the 93 × 104 × 1.2 callout takes precedence over the rounded 105 × 105 × 1 envelope on [VW Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_uk/part/021101343G). Confirm the profile and compressed thickness. The annulus simplifies any original folds or laminations.
* The 12 × 15.5, 12 × 16, 14 × 20, 18 × 22 and 22 × 27 seals use PET nominal diameters with 1.5 thickness from the [KIPP K2078 Form A drawing and table](https://www.kipp.si/doc/si/en/did.282684/K2078_Datasheet_31087_Sealing_washers_DIN_7603_copper_or_aluminium--en.pdf). The table's manufacturing diameters differ slightly from the size designation. See also [900 123 005 00](https://www.rmeuropean.com/porsche-copper-washer-fischer-plath-90012300500).
* [900 123 066 30](https://www.pcarpartsguys.com/product/637501/aluminum-washer-timing-chain-guide-rail-bolt-10-x-16-x-1-mm-90012306630) gives 10 × 16 × 1. The [IMS catalog](https://exhibitorsearch.messefrankfurt.com/images/original/mics/10000007202401/0011027071/1662649855279_IMS_CamperKatalog_2022_EN_low.pdf#page=98) gives 16 × 22 × 1.5 for N 013 848 1. The 1 mm small-ring thickness follows the [8 × 12 substitute](https://www.ic24.uk/products/b087ea-seal-ring-el104000) and [6 × 10 listing](https://intercars.pl/produkty/b087e5-uszczelniacz-el101508). These are replacement references. Display colors distinguish the groups and do not specify material.

## Reproduction and review

Run [build.py](build.py), [axle_check.py](axle_check.py), [axle_section.py](axle_section.py), [cv_section.py](cv_section.py), [axle_fit.py](axle_fit.py), [bearing_section.py](bearing_section.py), [adjuster_check.py](adjuster_check.py), [adjuster_section.py](adjuster_section.py), [locating_check.py](locating_check.py), [plain_check.py](plain_check.py), [piston_check.py](piston_check.py), [fork_check.py](fork_check.py), [key_check.py](key_check.py), [hose_check.py](hose_check.py), [cylinder_check.py](cylinder_check.py), [cylinder_section.py](cylinder_section.py), [stud_ports.py](stud_ports.py), [stud_pairs.py](stud_pairs.py), [carrier_check.py](carrier_check.py), [bumper_washers.py](bumper_washers.py), [column_washer.py](column_washer.py), [washer_check.py](washer_check.py), [machine_check.py](machine_check.py), [lamp_check.py](lamp_check.py), [clip_check.py](clip_check.py) and [shaft_check.py](shaft_check.py) under FreeCAD Python from the checkout, then [publish.py](publish.py) under project Python with NumPy, followed by `python scripts/tracker.py` and `python scripts/verify.py`. The [number selection and dimensions](records.py) are editable. Rebuild a single tray by passing its filename stem to the builder. Publishing uses the mesh cache from all trays.

Each build checks closed meshes, reopens the native document and STEP, compares solid volume and centroid and checks tray spacing. [The offline audit](verify.py) compares the dimensions and analytic ring volumes to the saved reports, checks every PET mapping, and validates the browser payload. A small file transfer error says nothing about tolerances on the original part. Include measurements of the bore, outer diameter, section, wrench size or grip along with the part markings in a review.
