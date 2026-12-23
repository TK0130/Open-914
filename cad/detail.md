# R04 · Formed panels and service hardware

[Combined FreeCAD document](chassis.FCStd) · [Named STEP assembly](chassis.step) · [Model register](../bom/README.md) · [Rebuild all modules](rear.md#build-order)

Open the native document and use **Fit all**. Expand the module or exterior group of interest. Select a part and press the space bar to hide it. The Data tab carries the catalog or supplement ID, source, revision and maturity. The four structural documents also include hidden inspection lines. The combined document is a self-contained snapshot of 294 solids including the [R05 upper body](upper.md), [R06 exterior panels](exterior.md), [R07 bumpers, lower panels and engine lid](trim.md), [R08 glazing and window lifts](glazing.md) and [R09 lighting and mirrors](lighting.md). Regenerate it after changing a module.

## Seat mounts

![Exploded view of the left inboard hinge](../docs/seat.png)

Four assemblies share one estimated section. LI, LO, RI and RO identify left inboard, left outboard, right inboard and right outboard. The offsets in the exploded illustration are for clarity. The CAD files retain installed coordinates.

| ID | Register | Construction and evidence |
|---|---|---|
| C13 | S05 | Four pressed floor strips with flanges and drain holes. [PP341](https://www.restoration-design.com/store/product/PP341) shows paired strips. Two pairs are assumed. Verify orientation, end shapes and count. |
| C14 | S03 | Pierced hat-section saddle. [PP313](https://www.restoration-design.com/store/product/PP313) informs the support form. Check its contact with the floor ribs. |
| C15–C17 | S04 | Fork, moving leaf and pin modeled separately. [PP347](https://www.restoration-design.com/store/product/PP347) shows the split knuckles and two mounting holes. Bore details, pin retention and screw seats are provisional. Threads are omitted. |

[interior.py](interior.py) samples each moving leaf against its fork, saddle and pin at 0°, 15° and 30° about the transverse pin axis. This checks three isolated positions. It does not establish continuous travel or clearance to a seat, slider or occupant. Record the axes on both seats before using them for packaging.

## Other refinements

| Module | Modeled change | Evidence and remaining checks |
|---|---|---|
| [Center](README.md) | C01–02 stepped drain lips, C03 and C11–12 matched cover holes, ribbed removable lids, C04 slots and seat holes, C07 pressed side fields and C10 folded sills | [PET 801-05](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=291) positions 17 and 18 and [801-15](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=298) position 19. Measure trim clips and both cover outlines. |
| [Front](front.md) | F05–07 sloping fender ledges, strut rims and headlamp returns with drainage. F11–12 separate underfloor saddle and pierced tow lug | [PET 801-05](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=291) positions 5 and 21, [PP337D](https://www.restoration-design.com/store/product/PP337D). The supplier photo informs the rounded end and two openings. Confirm orientation, section and attachment. Do not tow from this study. |
| [Rear](rear.md) | R04 lamp returns and lock surround, R07–08 relieved gussets and pivot collars, R12 stepped shock seats, R13–14 gutter holes and pressed side walls | The feature locations, diameters and section thicknesses are estimates. Survey the complete stack at each pivot and check lamp fit with seals installed. |
| Rear lid | R17–18 drawn hinge supports, shouldered bolts and hex heads | [PP312](https://www.restoration-design.com/store/product/PP312) informs the cup and hardware. [PET 801-15](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=298) position 17 is a tentative bracket match. See [803-10](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=320) position 3 for the fit bolt. Verify the captive insert, pivot span and lid motion. |

The supplier photos establish visible features only. Published check spans do not fix these local dimensions. The additional holes, folds, reinforcements and hardware are study geometry. No fastener specification, repair cut, load rating or suspension alignment follows from the models.

## Digital checks

Each module checks for positive-volume intersections greater than 0.01 mm³ within its own parts and against earlier modules. STEP comparisons check each solid to 0.1 mm³ in volume and 0.001 mm in centroid distance. The combined native file is reopened to check member identity, shape validity and volume. These are file consistency checks. Gaps and missing interfaces require separate inspection on a car.
