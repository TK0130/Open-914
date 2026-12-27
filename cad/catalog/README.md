# 914 service parts by number

[Review each number and its PET pages](index.md) · [Hex bolts](https://tk0130.github.io/Open-914/#pethexbolts) · [Washers](https://tk0130.github.io/Open-914/#petwashers) · [O-rings](https://tk0130.github.io/Open-914/#petorings) · [Flat seals](https://tk0130.github.io/Open-914/#petsealrings)

![Three review trays of hardware and seals](review.png)

**Image reference CAD.** These are individual nominal geometry studies. Each tray has one solid per distinct part number with its PET occurrences recorded in FreeCAD and searchable in the browser. Positions in the tray have no vehicle meaning. Some kit lists span several engines including the 914-6. A matching callout does not establish applicability, material, finish, tolerance, grade, supersession, vehicle quantity or interchangeability. The vehicle master does not include these trays.

## Evidence

On 27 December 2026 the [online Porsche US PET 570](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf) matched the pinned 24 July 2017 edition by SHA-256. Re-extraction from the download reproduced all 6,707 records across ten groups after normalizing line endings. [Each occurrence](index.md) links to its own PDF page. The model inputs use the number and dimension callout together. Dimensions are in mm.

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

Run [build.py](build.py), [column_washer.py](column_washer.py), [washer_check.py](washer_check.py), [machine_check.py](machine_check.py), [lamp_check.py](lamp_check.py), [clip_check.py](clip_check.py) and [shaft_check.py](shaft_check.py) under FreeCAD Python from the checkout, then [publish.py](publish.py) under project Python with NumPy, followed by `python scripts/tracker.py` and `python scripts/verify.py`. The [number selection and dimensions](records.py) are editable. Rebuild a single tray by passing its filename stem to the builder. Publishing uses the mesh cache from all trays.

Each build checks closed meshes, reopens the native document and STEP, compares solid volume and centroid and checks tray spacing. [The offline audit](verify.py) compares the dimensions and analytic ring volumes to the saved reports, checks every PET mapping, and validates the browser payload. A small file transfer error says nothing about tolerances on the original part. Include measurements of the bore, outer diameter, section, wrench size or grip along with the part markings in a review.
