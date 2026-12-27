# 914 service parts by number

[Review each number and its PET pages](index.md) · [Hex bolts](https://tk0130.github.io/Open-914/#pethexbolts) · [Washers](https://tk0130.github.io/Open-914/#petwashers) · [O-rings](https://tk0130.github.io/Open-914/#petorings) · [Flat seals](https://tk0130.github.io/Open-914/#petsealrings)

![Three review trays of hardware and seals](review.png)

**Image reference CAD.** These are individual nominal geometry studies. Each tray has one solid per distinct part number with its PET occurrences recorded in FreeCAD and searchable in the browser. Positions in the tray have no vehicle meaning. Some kit lists span several engines including the 914-6. A matching callout does not establish applicability, material, finish, tolerance, grade, supersession, vehicle quantity or interchangeability. The vehicle master does not include these trays.

## Evidence

On 27 December 2026 the [online Porsche US PET 570](https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf) matched the pinned 24 July 2017 edition by SHA-256. Re-extraction from the download reproduced all 6,707 records across ten groups after normalizing line endings. [Each occurrence](index.md) links to its own PDF page. The model inputs use the number and dimension callout together. Dimensions are in mm.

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

For the other washers, bores follow PET. Normal-series outer diameters and nominal thicknesses use [DIN 125 A](https://www.fasteners.eu/standards/din/125-A/), taking the midpoint of the thickness limits. The 8.4 × 20 × 2 part uses all three printed dimensions. The [900 025 007 03 listing](https://sierramadrecollection.com/products/porsche-flat-washer-8mm-x-16mm-900-025-007-03) supports a 16 outside diameter. [N 011 524 27](https://www.fvd.net/en-us/shop/washer-m6-4-n01152427~p250521) supports 6.4. The conflicting 5.3 entry and B form rows stay open. The 900 151 series also stays open because an [additional Porsche listing](https://www.boutiqueporschepoitiers.fr/pieces/911-classic/993/1994/304-005/) gives a wider washer than a normal series assumption would predict.

### O-rings

The two dimensions denote free bore and round section, following [Trelleborg's metric sizing convention](https://www.trelleborg.com/seals/-/media/tss-media-repository/tss_website/pdf-and-other-literature/catalogs/o_ring_gb_en.pdf?rev=b94317a6373546488a1ce8275f394180#page=79). The three-value callout for 999 701 124 40 checks independently as 67.5 + 2 × 4 = 75.5. [The thermostat ring](https://www.aasesales.com/collections/porsche-914-engine-transmission/products/f7q-i61-1i-s54-174i-111446) confirms 39.2 × 3 and illustrates the six-cylinder kit issue. For 999 701 084 50, [the gearbox listing](https://www.mavment.com/en/gearbox-hardware-spare-parts-porsche-911-65-73/1776-o-ring-253-24-99970108450.html) agrees with PET pages 184 and 220 on 25.3 × 2.4. Page 221 prints 25.3 × 24.4. That occurrence and one without dimensions remain open. No squeeze or thermal expansion is simulated.

### Flat seals

* PET pages 89 and 172 supply three dimensions for the cylinder rings and thin 10 × 14 shims. For 021 101 343 G the 93 × 104 × 1.2 callout takes precedence over the rounded 105 × 105 × 1 envelope on [VW Classic Parts](https://www.volkswagen-classic-parts.com/catalog/en_uk/part/021101343G). Confirm the profile and compressed thickness. The annulus simplifies any original folds or laminations.
* The 12 × 15.5, 12 × 16, 14 × 20, 18 × 22 and 22 × 27 seals use PET nominal diameters with 1.5 thickness from the [KIPP K2078 Form A drawing and table](https://www.kipp.si/doc/si/en/did.282684/K2078_Datasheet_31087_Sealing_washers_DIN_7603_copper_or_aluminium--en.pdf). The table's manufacturing diameters differ slightly from the size designation. See also [900 123 005 00](https://www.rmeuropean.com/porsche-copper-washer-fischer-plath-90012300500).
* [900 123 066 30](https://www.pcarpartsguys.com/product/637501/aluminum-washer-timing-chain-guide-rail-bolt-10-x-16-x-1-mm-90012306630) gives 10 × 16 × 1. The [IMS catalog](https://exhibitorsearch.messefrankfurt.com/images/original/mics/10000007202401/0011027071/1662649855279_IMS_CamperKatalog_2022_EN_low.pdf#page=98) gives 16 × 22 × 1.5 for N 013 848 1. The 1 mm small-ring thickness follows the [8 × 12 substitute](https://www.ic24.uk/products/b087ea-seal-ring-el104000) and [6 × 10 listing](https://intercars.pl/produkty/b087e5-uszczelniacz-el101508). These are replacement references. Display colors distinguish the groups and do not specify material.

## Reproduction and review

Run [build.py](build.py) and [shaft_check.py](shaft_check.py) under FreeCAD Python from the checkout, then [publish.py](publish.py) under project Python with NumPy, followed by `python scripts/tracker.py` and `python scripts/verify.py`. The [number selection and dimensions](records.py) are editable. Rebuild a single tray by passing its filename stem to the builder. Publishing uses the mesh cache from all trays.

Each build checks closed meshes, reopens the native document and STEP, compares solid volume and centroid and checks tray spacing. [The offline audit](verify.py) compares the dimensions and analytic ring volumes to the saved reports, checks every PET mapping, and validates the browser payload. A small file transfer error says nothing about tolerances on the original part. Include measurements of the bore, outer diameter, section, wrench size or grip along with the part markings in a review.
