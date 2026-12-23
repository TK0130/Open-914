# R06 · Exterior panels and removable roof

[Exterior FreeCAD](exterior.FCStd) · [Exterior STEP](exterior.step) · [Roof STEP](roof.step) · [Full FreeCAD](chassis.FCStd) · [Full STEP](chassis.step) · [BOM mappings](exterior-manifest.json)

![Exterior skins and roof](../docs/exterior.png)

Open the combined FreeCAD file and use **Fit all**. Select **RemovableRoofModule** and press Space to hide the roof, lining, both side channels and both seals together. The fixed targa bar stays in UpperModule. The DoorsModule, WingsModule and LidsModule groups isolate the other panels. In the exterior-only document the groups are named RemovableRoof, Doors, Wings and Lids. The roof STEP preserves the installed coordinates.

The 20 new solids represent static assemblies. A catalog item can span several solids. For example, the rear side sections include the earlier lock pillars and sails plus the new quarters. Filter the [BOM](../BOM.html) for Study or search for a CAD key. Open the supplement for S25 and S26. The complete register is also [readable on GitHub](../bom/README.md).

## Fenders and rear quarters

| Members | Geometry and reference |
|---|---|
| E01L/R | Narrow front wings with rising shoulders, turned wheel lips, a signal aperture, side-marker bore and fixing holes. [Yellow 1974 car](https://www.classic.com/veh/1974-porsche-914-20-4742918518-WqaV6jW) and [orange 1974 car](https://smclassiccars.com/fiat/14131-1974-porsche-914-20-liter-black-targa-top-interior-tangerine-no-reserve.html) show the profile and lighting layout. |
| E02L/R | Outer quarters, wheel returns, lamp reliefs and folded rear tabs. The [rear view of a parts car](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/786086-parting-out-1973-porsche-914-a.html) and the [bare-shell gallery](https://www.martinmidengine.com/rust-repair) guide the sail and trunk transitions. The spoiler in the parts-car photo is excluded. See [PET 801-20](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=300) position 4. |

The US parts book lists 914 503 061 11 and 914 503 062 11 with lateral light bores, but the model column on [page 301](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=301) reads 914-6/4/1,7. P301-33 and P301-41 retain their original scope. S25 and S26 track the required 1974 US studies without asserting those service numbers or counting GT flares.

## Bare doors

![Exploded left door](../docs/door.png)

E03 and E04 share the bare-shell position on [PET 804-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=323). The [untrimmed door photograph](https://forums.pelicanparts.com/porsche-914-used-parts-sale-wanted/1179080-mostly-complete-porsche-914-door.html) shows three upper and two lower apertures, the diagonal web and several fastener rows. The model includes stepped reveals, drain slots, end returns, a glass slot, hinge piercings and a recessed handle and lock region. R08 adds the drawn winder boss, fixing hole and waist-rail adjustment slots. Left and right stampings are mirrored. Verify handed differences, intrusion reinforcement, handle position, mirror mounts and the glass sweep on a late US door.

The [workshop manual](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf), section 20.1-6/4, gives a 4 mm door gap. This study applies it longitudinally at the hinge and lock faces. That construction does not establish the seal compression or gap around the whole perimeter. The exploded preview moves only the outer skin for clarity.

## Front and rear luggage lids

![Lid undersides moved together for comparison](../docs/lids.png)

E05–07 use [PET 803-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=313) and 801-20 position 9. The front skin follows the fender sweep and a second transverse arc. A separate perimeter section steps around the two pop-up lamp recesses. The curved lamp covers are shown closed. Confirm the headlamp sweep, brow clearances and hinge slots.

E08–09 use [PET 803-10](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=319) and this [1974 rear trunk photograph](https://topclassiccarsforsale.com/porsche/698201-1974-porsche-914-20-27797-miles-zambezi-green-ac-5-speed-center-console-ww.html). The transverse crown sits over a recessed frame with a central opening and provisional hinge, latch and access holes. The rear lid follows the R03 seal stations. The [engine-bay cover and grilles](trim.md) are a separate assembly on 803-05.

## Removable top

![Exploded underside of removable roof](../docs/roof.png)

[PET 811-00](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=367) distinguishes early and late roofs. E10 uses the late 914 563 901 11 position. E11–13 represent the liner, two lateral retaining channels and hollow side seals. Confirm the liner specification for a GA car. The [1974 US example](https://bringatrailer.com/listing/1974-porsche-914-120/) and rear parts-car view show the roof profile and side edge.

A 6 mm upward adjustment from the first 1,066 mm trial edge height removes a modeled header overlap. The resulting 1,072 mm Z coordinate is an estimate in this project's datum frame. Latches, front and rear seals, locating wedges and liner hardware remain unmodeled. The preview separates the parts. The CAD is in closed position with no motion constraints.

## Reproduction and limits

Use [the full build sequence](rear.md#build-order). [exterior.py](exterior.py) reads [the R06 inputs](exterior-dimensions.json) and the earlier module data. The E04 winder pressing also uses [glazing inputs](glazing-dimensions.json). [R09](lighting.md) updates the mirror and lamp apertures and adds a folded edge to E07. The [lighting generator](lighting.py) runs last, regroups the existing native features and checks each imported STEP solid against its original. The four structural documents remain independently usable. Run the generator with `--check` for an interference test without replacing CAD outputs.

All dimensions except the stated door gap and referenced earlier constraints are working estimates. The basic sections use circular sweeps and nominal wall offsets. Small curved trim boundaries use short straight chords, including the rear lid piercings. The model omits local compound surfacing, production hem stacks, spot welds, most hardware and wiring. See [R07](trim.md) for the bumper assemblies and [R08](glazing.md) for glass, seals and manual regulators. Published photos informed shape and placement and are linked only.

Use the [survey sheet](../docs/survey.md) to record independent measurements. Positive-volume overlap checks cannot verify panel contact, moving clearances or fit. Do not fabricate, drill, order parts or select repair cuts from these studies.
