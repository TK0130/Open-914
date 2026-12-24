# R05 · Upper body and rear wheelhouses

[Upper FreeCAD](upper.FCStd) · [Upper STEP](upper.step) · [Complete FreeCAD](chassis.FCStd) · [Complete STEP](chassis.step) · [Member map](upper-manifest.json)

![Upper module](../docs/upper.png)

The upper module adds 27 solids. In FreeCAD expand Scuttle, Targa or Wheelhouses, select a part, then press Space to hide it. The Checks group contains nine hidden inspection lines. Use the Data tab for the part ID and source. In the combined file all upper parts are in UpperModule. Dimensions are in mm in the [center tub frame](README.md).

**Use for identification and survey planning.** This is an unmeasured reconstruction. The roof gap, glass seats, pillars, wheel clearance, joints and material sections need physical verification. The bar has no assessed rollover strength. Do not use the geometry for structural repair, cutting glass, fitting a roof, selecting tires or locating hinges.

## Cowl and windshield

The [master windshield and cowl study](windshield/README.md) supersedes U01–U04 below. The old parts remain available for comparison.

![Windshield, cowl and lower posts](../docs/cowl.png)

| Members | Features and evidence |
|---|---|
| U01, U02 | The [Martin Mid Engine 1972 shell](https://www.martinmidengine.com/1972-porsche-914-17l) shows the central bank of long slots, a circular recess on either side and smaller outboard holes. The model uses 16 radiused slots, drawn wiper seats, a folded weatherstrip channel and a separate drained intake trough. The hole positions, count and internal duct profile need a 1974 check. |
| U03, U04 | [US PET 801-20](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=300), item 1 for 1972 on. A hollow inclined surround has tapered sides, circular corner transitions, a crowned header and a separate recessed glass ledge with clip holes. Both upper A-pillars belong to this continuous surround. The glass seat lies in one inclined plane. The actual glass curvature is unresolved. |
| U05, U06, U18 | [PET 801-15](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296), items 7 and 8, and 801-20 item 1. The lower posts include hinge and switch holes, recesses for the sill beads, side openings and separate angled corner ties. The transverse bulkhead has a tunnel relief, raised fields, service holes and an upper shelf. Check all penetrations, footwell boundaries and the steering interface. |

## Targa structure

![Targa assembly with jambs and rear window seat](../docs/targa.png)

| Members | Features and evidence |
|---|---|
| U07, U08 | The crowned skin and inner closing panel are separate, following PET 801-20 item 5 and 801-15 item 15. The pierced inner web has upturned walls under the crown. Measure the roof attachment and weatherstrip sections before modeling the latches. |
| U09, U10 | The upper rear wall continues R01 to a radiused window opening. The glass seat has a separate folded lip. Confirm how the inner panel is supplied before counting the parts against PET item 10. |
| U11–13, U17 | The bare-shell photos from [Martin Mid Engine](https://www.martinmidengine.com/rust-repair) and the [PET drawings](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296) inform the curved sail outline, inclined faces and diverging reinforcement beads. Separate lock-pillar, sail, inner reinforcement and upper tie studies represent regions of 801-20 item 4 and 801-15 items 14 and 16. See [R06 exterior panels](exterior.md) for the quarter skins, doors and removable roof. |

## Rear wheelhouses

![Rear arch section and inner cheeks](../docs/arches.png)

U14–16 extend the R13 and R14 inner panels. A revolved thin section forms the arch crown, two beads and the turned lip. The upright sheet has access ports, formed ribs and transverse returns toward the engine and trunk walls. A slotted channel closes the sail base. See [PET 801-15 item 13](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296), [PP331 lower repair section](https://www.restoration-design.com/store/product/PP331) and the [inner wheelhouse repair account](https://ollies914.blogspot.com/2013/06/porsche-914-inner-wheel-house-repair.html). The repair section establishes only part of the outline. The circular arch, ribs and lip holes are inferred. The wheel center, travel envelope and outer quarter seam are unverified.

The register retains the prior provisional US baffle-panel mapping to P297-60 and P298-08. Confirm the baffle detail and EC 1.8 applicability before choosing a service part. The cross-module links open the full assembly. A **Study** entry can represent only part of a catalog assembly.

## Workshop references and assumptions

The [workshop manual, group 8](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf), sheets 18.1-2/2 and 18.1-2/3, supplies the spans. Sections 20.1-6 and 20.1-7 describe the pillar and windshield-frame interfaces. See the [dimension inputs](upper-dimensions.json), [line endpoints](upper-checks.json) and [generator](upper.py).

| Body check | mm | Modeled interpretation |
|---|---:|---|
| f | 638 | Longitudinal projection from header back edge to forward cap plane. The cap and header elevations are estimated independently. |
| h, both sides | 1,039 | Distance from switch face to nominal lock-pillar face. Verify the actual bulge and depression. |
| i | 1,503 | Span between assumed lower outer hinge hole centers. |
| l | 689 | Measured along the inclined opening at the centerline. The 34° rake from horizontal is an estimate. |
| m | 1,171 | Upper opening span at the side tangencies used as roof-edge proxies. |
| o, both diagonals | 1,280 | Virtual corners of the rear glass seat before rounding. |
| p | 243 | Rear opening height at center. The assumed rectangular seat gives a width of √(1,280² − 243²) ≈ 1,256.7 mm. |

These are construction constraints. They do not independently validate the reconstructed shape. Dimensions g, k, n, w, x and y remain unassigned until the physical endpoints can be confirmed. Record measurements and independent diagonals in the [survey record](../docs/survey.md). No supplier photographs are redistributed.

## Rebuild

Follow the [eight-module build order](rear.md#build-order). With the lower native files already present, running `cad/upper.py` in FreeCAD Python updates this module. Run `cad/exterior.py`, `cad/trim.py`, `cad/glazing.py` and `cad/lighting.py` in order to regenerate the combined documents. The `--check` option tests candidate intersections without replacing the released CAD. The scripts check one solid per member, intersections above 0.01 mm³, STEP names, volumes and centroids, and native readback. They do not test seam continuity, seal compression, road loads or physical clearances.
