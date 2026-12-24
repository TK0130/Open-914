# Windshield and cowl

[Windshield and trim](https://tk0130.github.io/Open-914/#windshield) · [Installed view](https://tk0130.github.io/Open-914/#glassfit) · [FreeCAD](Windshield.FCStd) · [STEP](Windshield.step) · [BOM](../../bom/README.md)

## Windshield surround

[Isolate the frame and glass](https://tk0130.github.io/Open-914/#surround) · [Inspect the left corner under the roof](https://tk0130.github.io/Open-914/#post) · [Open the CAD section](surround.png)

![Previous and revised corner from the same camera, assembled frame and a section through the right A-post](surround.png)

**This is image reference CAD.** The [workshop drawing](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=130) and [body dimension table](https://www.auer-automobile.de/914-service-und-information/karosseriema%C3%9Fe/) constrain the opening. They do not define the pressed cross sections, rubber extrusion or forming radii.

| Drawing reference | Published value | Use in this model |
| --- | ---: | --- |
| l, opening at centre | 689 ± 1 mm | The glass ledge uses inclined stations 41 and 730 mm. |
| m, upper width | 1,171 mm | Upper side tangencies at Y = ±585.5 mm approximate the inner roof edges. |
| k, diagonal | 1,373 mm | Pending identification of both measuring points on the shell. |
| g, frame to inner longitudinal | 788 ± 1 mm | Needs the lower body datum. The frame rake is still an estimated 34°. |

The drawing tolerances apply to their respective body checks. They do not establish a tolerance for our surface. The [1974 installed corner](https://www.europeancollectibles.com/vehicles/1249/1974-porsche-914-2-0) shows the painted band widening at the bend, with metal trim on the glass side and black rubber against the roof. The [repair stamping](https://b3cf687fb16d8807c019-0ed8db0a46e14049c19fe7e32639e097.ssl.cf2.rackcdn.com/B914503057L.jpg) shows the rollover at the foot of the post.

* **U03 and U04** use body red in the browser. The [hollow perimeter](surround.py) sweeps crowned sections along separate inner and outer guides, with a return under the ledge, a rail seat, access openings and screw holes. It represents a welded assembly in one solid. The [firewall number](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=300) belongs to the parent. The 1.05 mm offset of the control points is a modeling assumption. Individual pressings, spot welds, latch mounts and hole locations still need measurements.
* **G38 and G45L/R** divide one main seal, 914 563 039 10, into three CAD regions with matching ends. The [parts drawing](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=367) shows item 9 and its section inset. The [seal model](header.py) carries the hollow bulb and retaining foot up the post, turns the section through the top corner and follows the header crown. These are free shapes without a compression simulation.
* **PostRailL and PostRailR** follow item 27 for model year 1974 onward. The left strip is 914 531 823 11 and the right is 914 531 824 11. The folded lips capture the foot of the seal. Channel length, 18.4 mm outside width, 11 mm mouth and four countersunk seats per side are estimates. The rails are separate from the bright outer reveal G03–G06. The joint sleeves now share the reveal finish.
* **Finishes** come from [frame.json](frame.json). The browser and comparison images use these values for the surround. Glass has an opaque inspection finish in the images. The headless CAD exports store display colours as FreeCAD properties. Use [ApplyFinishes.FCMacro](ApplyFinishes.FCMacro) with the native windshield or master document active to apply the surround colours in FreeCAD. STEP readers may show a uniform material.

### What the fit checks establish

[Five sections of the saved solids](frame-check.json) show why the earlier side rubber appeared detached. At inclined stations 210, 260, 390, 520 and 590 mm, the previous frame-to-rubber distances ranged from 7.04 to 24.55 mm. With the rail installed the nearest distances in each cut are 0.08 mm from frame to rail and 0.22 mm from rail to rubber. The ledge return sits about 0.065 mm from the frame. These small separations keep the solids distinct. The sampled projections between the two spline walls stay positive before cutting holes. They check wall orientation. Actual sheet gauge remains unverified.

The [stationary roof check](../targa/clearances.json) still shows **1.67 mm of air between E10 and G38**. The corner dressing, the trim clips, and the contact between door glass, rubber and latched roof need a measured car. A useful survey would include a bare-post section at mid-height, an end view of the retaining rail with a scale, and the installed and uncompressed seal heights at the centre and both bends. [Contribute a comparison](../../CONTRIBUTING.md).

![Same-angle renders, lower edge comparison and installed view](review.png)

**G01 is a photo-based study of the clear windshield, Porsche 914 541 101 10.** Its three-dimensional curvature, thickness and mounting depth remain unverified. Keep the original glass for comparison. Do not use this model as a cutting pattern, a bending mould or an installation specification.

## What changed

The [earlier pane](../review/chassis/Windshield/Windshield.FCStd) used one cylindrical radius from bottom to top. The [new surface](shape914.py) uses a symmetric fourth-degree B-spline surface in the inclined frame. It wraps more strongly near the cowl, flattens toward the header and bows along its length. Curved perimeter segments replace the straight chords at the corners. The outer pane, inner pane and recessed interlayer edge share that surface. A 6 mm separation along the frame normal and a 0.76 mm exposed ply break are study values. The local thickness perpendicular to the glass varies slightly.

[Sections taken from both FreeCAD files](profile.json) give the following model dimensions. The inclined coordinate u runs up the glass from the base of the frame. Transverse crown here measures the height above a chord between Y = ±575 mm in that plane.

| Measurement | Earlier CAD | Revised CAD |
| --- | ---: | ---: |
| Lower edge sweep back at Y = ±600 mm in vehicle plan | 39.1 mm | 61.4 mm |
| Transverse crown at u = 135 mm | 8.6 mm | 20.7 mm |
| Transverse crown at u = 360 mm | 8.6 mm | 20.7 mm |
| Transverse crown at u = 640 mm | 8.6 mm | 13.4 mm |
| Centre bow above the chord from u = 40 to 730 mm | 0.0 mm | 7.1 mm |

## Evidence and uncertainty

* The [workshop dimensions](../upper.md#workshop-references-and-assumptions) govern the existing opening. Its 689 mm centre span and 1,171 mm upper reference constrain the surround. The installed angle of 34° above horizontal remains an estimate.
* A [1974 car from above](https://www.ambassadorautomobileco.com/imagetag/307/17/l/Used-1974-Porsche-914-18L.jpg), a [second overhead view](https://www.heritagepartscentre.com/media/amasty/blog/uploads/2022/November/Eva_Resto_Visit/EVA_Resto_914_orange_aerial_view.jpg) and a [front photograph](https://topclassiccarsforsale.com/uploads/photoalbum/1976-porsche-914-convertible-yellow-rwd-manual-targa-3.jpg) show the lower corners sweeping rearward around the scuttle, with less wrap at the top.
* The [loose replacement windshield](https://sierramadrecollection.com/cdn/shop/products/Porsche-Windshield-Glass-Clear-Glass-914-1970-1976.jpg?v=1747856774) provided a check on the lower silhouette. [profile.py](profile.py) uses the average of left and right edge heights at 17 offsets from the centre, spaced 15 pixels apart. It scales the inclined-plane outline to the photograph's 498 pixel width and 242 pixel centre height. The mean absolute difference fell from 1.38 to 1.08 pixels. This is a small improvement on the reference used for shaping. Perspective and uncertain camera angle limit the comparison. It cannot validate the surface depth or establish millimetre accuracy.

## How the cowl meets the glass

[Inspect the cowl and air intake](https://tk0130.github.io/Open-914/#cowl) · [See the hood-to-glass transition](https://tk0130.github.io/Open-914/#cowlfit)

![Cowl, intake detail and steel-to-glass distance in the previous and revised CAD sections](cowl.png)

The 17-solid export includes the eight glazing and trim components, cowl, air trough, formed ledge, hollow frame, three seal regions and two rails. The G01 glass surface and roof datums are unchanged.

* **U01, cowl 914 503 057 10.** The [corner repair stamping](https://b3cf687fb16d8807c019-0ed8db0a46e14049c19fe7e32639e097.ssl.cf2.rackcdn.com/B914503057L.jpg) shows the return around the pillar foot, the raised seam on the fender side and the hood gutter. The [open luggage compartment](https://images.squarespace-cdn.com/content/v1/61f95edf3a460c6aed398fb5/e3cb360a-a27d-445e-b3fb-5b4ea0de34c0/IMG_8580.jpeg) and [side view](https://images.squarespace-cdn.com/content/v1/61f95edf3a460c6aed398fb5/1722194593579-1QIUE2IBMZRFYNRYB6YN/IMG_1228.jpg) show the grille land and the ends of the scuttle. The [new skin](scuttle914.py) uses lofted wings with a rolled shoulder, a swept rear cut, a folded connection to U03 and a gutter along the front edge. It retains 16 pressed grille openings, the two wiper dishes and washer apertures. At X = −131 mm and Y = 0 the top surface moved from Z = 610.8 to 643.5 mm to follow the current hood.
* **U02, air trough.** The four upper walls continue to the underside of the grille. The twin drains and duct opening retain their previous positions. The wall heights and the folded connection are inferred. The model does not establish water tightness, air flow or spot weld locations.
* **U04, windshield seat.** The [new 1.2 mm sheet](ledge.py) follows the glass with an inner return and a deeper web against the existing frame. The 22 provisional clip holes move outboard of the seal path. U02 and U04 share the firewall tracking row P301-05 with U03 and U18. Their individual Porsche numbers remain unconfirmed.
* **G02, seal.** [914Rubber lists 8 mm butyl cord for 477 898 011 A](https://914rubber.com/window-butyl). An 8 mm round section has an area of 50.3 mm². The model uses an approximately rectangular 8.2 × 6.2 mm section, trimmed in the corners to stay under the glass. The 6.2 mm installed depth is a design assumption. The nominal cross-sectional area is only a guide. The shape does not simulate compression, setting blocks, primer or the complete kit.
* **G03 through G06, trim.** Two upper and pillar runs meet the lower moulding through three joint sleeves. The cowl shoulders clear the lower moulding in this pose. Retention hardware still needs a survey.

### Section and fit checks

| Steel to inner glass along the inclined frame normal | Previous assembly | Revised assembly |
| --- | ---: | ---: |
| Lower centre | 37.1 mm | 6.2 mm |
| Header centre | 16.0 mm | 6.2 mm |
| Right pillar sample | 7.1 mm | 6.2 mm |

The [profile report](profile.json) records 56 probes along the bond path. Each line intersects the seat, seal and inner glass with less than 0.001 mm separation at both modeled contact faces. The centre cuts compare the same glass on the previous and current frames. The old bonding envelope is omitted to make the original gap visible. The cut passes through the centre rib of the grille.

The [solid checks](interference.json) cover 207 bounding-box candidates within the set and against the active car. No positive overlap above 0.01 mm³ was found. [STEP comparisons](exchange.json) cover both the standalone and master exports, with 13 samples per edge and adaptive checks of volume and centroid. These checks test the digital assembly. Actual fit, weld lands, panel gaps and adhesive compression require measurements from a car.

A useful survey would register the bare ledge, outer glass and lower corners in one coordinate system. Record the chord width and perpendicular sag at the three heights above, the centreline rake and the distance from glass to ledge on both sides. [Contribute measurements or a scan](../../CONTRIBUTING.md).

## Rebuild

From the repository root, use the [master build environment](../master/README.md) and OCP for the adaptive check. The comparison sheet also uses Blender 3.5, Pillow and Windows Segoe UI and Consolas fonts.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/windshield/shape914.py
& $fc cad/windshield/ledge.py
& $fc cad/windshield/scuttle914.py
& $fc cad/windshield/surround.py
& $fc cad/windshield/header.py
& $fc cad/windshield/assembly.py
& $fc cad/windshield/framecheck.py
& $fc cad/windshield/profile.py
& $fc cad/master/make_master.py step
& $fc cad/windshield/audit.py
python cad/fitments/exchange.py Windshield Open914
& $fc cad/master/tessellate.py
blender --background --factory-startup --python-exit-code 1 --python cad/windshield/studio.py -- After Before Installed Cowl Intake Surround PostOld PostNew Rail
python cad/windshield/frameboard.py
python cad/windshield/board.py
python cad/windshield/sections.py
```

Finish the master packing, BOM and browser checks before publishing.
