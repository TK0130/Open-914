# Windshield and surround trim

[Windshield and trim](https://tk0130.github.io/Open-914/#windshield) · [Installed view](https://tk0130.github.io/Open-914/#glassfit) · [FreeCAD](Windshield.FCStd) · [STEP](Windshield.step) · [BOM](../../bom/README.md)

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

## Installation remains unresolved

G03L and G03R follow the two pillar and header runs. G04 follows the lower edge. G05L, G05R and G06 bridge the three trim joints. G02 is a hollow envelope for the bond to the old U04 ledge. It represents only a portion of the sealing kit.

**The flat U04 ledge and the curved glass disagree.** The distance along the frame normal from U04 to the inner glass is 37.1 mm at the lower centre, 16.0 mm at the top centre and 7.1 mm at a pillar sample. Those are model gaps. The exaggerated G02 depth must not be used to size adhesive. This revision leaves the structural frame and roof datums intact until the channel and glass can be measured together.

The [solid checks](interference.json) cover 76 bounding-box candidates within the eight-piece set and against the active car. No positive overlap above 0.01 mm³ was found. That check cannot establish a correct gap. [STEP comparisons](exchange.json) cover both the standalone and master exports, with 13 samples per edge and adaptive checks of volume and centroid.

A useful survey would register the bare ledge, outer glass and lower corners in one coordinate system. Record the chord width and perpendicular sag at the three heights above, the centreline rake and the distance from glass to ledge on both sides. [Contribute measurements or a scan](../../CONTRIBUTING.md).

## Rebuild

From the repository root, use the [master build environment](../master/README.md) and OCP for the adaptive check. The comparison sheet also uses Blender 3.5, Pillow and Windows Segoe UI and Consolas fonts.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/windshield/shape914.py
& $fc cad/windshield/assembly.py
& $fc cad/windshield/profile.py
& $fc cad/master/make_master.py step
& $fc cad/windshield/audit.py
python cad/fitments/exchange.py Windshield Open914
& $fc cad/master/tessellate.py
blender --background --factory-startup --python-exit-code 1 --python cad/windshield/studio.py -- After Before Installed
python cad/windshield/board.py
```

Finish the master packing, BOM and browser checks before publishing.
