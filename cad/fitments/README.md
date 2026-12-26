# Wheels, seats and front indicators

[Complete car](https://tk0130.github.io/Open-914/#service) · [Wheel and hub](https://tk0130.github.io/Open-914/#wheel) · [Driver seat](https://tk0130.github.io/Open-914/#driver) · [Signal lens](https://tk0130.github.io/Open-914/#signal)

**Fit is unverified. The rear wheel assembly intersects existing chassis studies.** Use this revision to compare profiles and identify areas to measure. Do not infer roadworthiness, suspension geometry, wheel clearance or an upholstery cutting pattern from it.

![Original driver seat scan alongside the CAD, exploded upholstery, steel wheel and domed lens](review.png)

## Seat reconstruction

[Eleven solids in FreeCAD](Bucket.FCStd) · [STEP](Bucket.step) · [Full-seat scan](https://tk0130.github.io/Open-914/#seat) · [Loose foam scan](https://tk0130.github.io/Open-914/#foam) · [Cabin](https://tk0130.github.io/Open-914/#interior)

[Sample extraction](sample.py) reads both original STL archives from the [driver seat folder](../../Stock%20parts/Mechanical/Interior/Seats/Driver%20Seat/3Dscans). The reconstruction assumes millimeters and uses a 19° alignment estimated from the base angle and symmetry plane. The full scan includes torn or missing material. [Cross sections](scan.json) sample the base every 30 mm and the back every 35 mm. The foam scan supplies a robust width estimate from its principal axes. It was captured separately and has no common origin with the seat.

The [teardown guide](https://ninemotoring.com/2020/05/02/914-how-to-914-seat-recovery-part-1/) and [cushion rebuild](https://ninemotoring.com/2020/05/03/914-how-to-914-seat-recovery-part-2/), [exposed bolster and removable cushion](https://forums.pelicanparts.com/uploads26/IMG_43241761179721.jpg) and [bare pan and fastener holes](https://playgroundpar.com/cdn/shop/files/39885_01.jpg?v=1718246507) show the molded seat and how the covering comes off. The [one-piece fiberglass shell](https://tk0130.github.io/Open-914/#shell) runs from the cushion pan around the hips into raised flanks, a cupped back and headrest support. Four provisional bores pierce the base. The rear step, exposed edge, laminate thickness and holes need measurement on a bare seat.

[Five foam pieces](https://tk0130.github.io/Open-914/#padding) sit directly on the inner shell. Each has a separate [cover with turned edges](https://tk0130.github.io/Open-914/#trimseat). Use Explode in the [driver view](https://tk0130.github.io/Open-914/#driver) to lift the removable cushion, back insert, both bolsters and headrest. The cover and foam share trimmed surfaces. The nominal 1.35 mm separation of the cover control points is a modeling assumption. Vinyl versus leather, stitching, hidden wire, backing cloth, prongs, foam compression, underside trim and the warning switch remain unverified or omitted.

### Scan comparison

[Cross-section results](seat-sections.json) compare the finished center profile with the same worn driver scan used to shape it. Each row gives the station in mm, vertex count, median visible scan position, CAD position and signed CAD minus scan difference. The [sampling script](sections.py) takes a 50 mm wide strip, groups scan depths at gaps over 7 mm, drops clusters with fewer than ten points and selects the top of the cushion or the front of the backrest. This keeps separate surfaces on the rear of the seat out of the comparison.

| Surface | Stations | Median absolute difference | Maximum absolute difference |
|---|---:|---:|---:|
| Cushion height | 14 | 0.52 mm | 2.27 mm |
| Back and headrest depth | 19 | 0.79 mm | 3.93 mm |

These are residuals at the center of one scan used for fitting. They do not establish original dimensions, side profile accuracy or production tolerance. The [layer check](seat-layers.json) samples the direction of separation between the surfaces at three depths through each layer. Positive projections help detect folds. This test does not measure true wall thickness, edge wrapping or global self-intersection. [Cabin checks](seat-checks.json) report 42 candidate comparisons against the earlier body study.

The standalone study uses driver geometry centered at Y ±364 mm. The master now centers the same shells at Y ±337.5 mm over the [paired rails](../controls/), 35 mm farther aft and 41 mm lower. The passenger geometry is an assumption. P350-23 and P351-34 are the respective seat references, and P352-47 identifies the removable cushion. Foam and trim use their parent assembly numbers. The master includes the estimated slide and tilt hardware. Adjustment travel remains unverified.

## Wheels and brakes

**Updated clearance check.** The [rear axle study](../ga/README.md#rear-wheel-validation) checks both sides with the revised rail and a fixed wheel center. The tire intersects four retained panels upright and five at −30′ camber. [Inspect the interference](https://tk0130.github.io/Open-914/#wheelcheck).

[Wheel assembly in FreeCAD](Road.FCStd) · [STEP](Road.step) · [Four installed corners](https://tk0130.github.io/Open-914/#running) · [Rotors and bearings](https://tk0130.github.io/Open-914/#allbrakes)

The [1974 US brochure](https://xr793.com/wp-content/uploads/2020/07/1974-Porsche-914-V2.pdf#page=4) lists 5½J × 15 steel wheels and 165 R15 tires. The [factory technical table](https://www.thesamba.com/vw/archives/lit/1974_75_914_tech_german/1974_75%20914%20Technical%20German.pdf#page=3) gives 1,343 mm front and 1,383 mm rear track. [PET 601-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=251) specifies ET40 for 914 361 016 00. The [steel wheel face](https://forums.pelicanparts.com/uploads22/20131029_1241001383164904.jpg) and [oblique view](https://i.ebayimg.com/images/g/9z8AAOSwFHNlLdmc/s-l960.jpg) show the cross pressing and eight vent slots. The [165 SR15 Michelin XZX listing](https://www.longstonetyres.co.uk/classic-car-tyres/peugeot/403/165sr15-michelin-xzx.html) gives representative 646 mm diameter and 165 mm width. The PET tire row is a replacement reference. Tread, bead, cap, bolt seats and rim sections are estimates. The road assembly includes four wheels. The [separate front trunk study](../ga/README.md#front-tow-bracket-and-spare-wheel) uses a fifth steel wheel and tire.

The standalone wheel origin is the bead midpoint. Local +Z points outward. The mounting face sits 40 mm outboard. The [rotor study](../discs/README.md) uses the inboard friction face as its origin. On the front integral hub the mounting face is 74 mm from that origin, inside the 92.2 mm overall height. Both rear height variants preserve the same wheel face.

| Axle | Master X | Wheel center, absolute Y | Wheel face, absolute Y | Rotor origin, absolute Y |
| --- | ---: | ---: | ---: | ---: |
| Front | −510 | 671.5 | 711.5 | 637.5 |
| Rear | 1940 | 691.5 | 731.5 | 659.0 |

All dimensions are in mm. Z = 150 is a static display assumption chosen to clear the existing front wheelhouse. Wheelbase is 2,450 mm. Camber, steering, toe and tire deflection are zero. The wheel and rotor share a 4 × 130 mm bolt pattern. The front bearings, optional seals and rear screws follow their rotors. The [24 component checks](wheel-checks.json) include the wheel-to-rotor interfaces. The maximum calculated intersection is below 0.01 mm³.

The [initial right-side envelope check](installed-checks.json) uses the original rocker covers and a tire without shoulder notches. It found interference at the rear of the covers. A first correction trimmed the covers at X 1,572. The [revised removable covers](../rockers/README.md) now run from X −155 to 1,570 and include the lower mounting holes. The [second check](vehicle-checks.json) uses the final master solids around the rear wheel. Nonintersecting bounding boxes are skipped. The tire still intersects the rising longitudinal R06R, outer suspension pad R08R, shock tower R12R, luggage wall R13R and engine closing panel R14R. The rim also intersects R06R. Treat both sides as unresolved until those parts and the wheel positions are measured. Existing suspension points remain unchanged.

## Domed US indicator lenses

[FreeCAD pair](Signals.FCStd) · [STEP pair](Signals.step) · [Installed detail](https://tk0130.github.io/Open-914/#corner)

The [amber lens face](https://cfrouting.zoeysite.com/cdn-cgi/image/format%3Dauto%2Cquality%3D85%2Cfit%3Dscale-down/https%3A/s3.amazonaws.com/zcom-media/sites/a0iE000000GY4ZFIA1/media/catalog/product/o/e/oem91463193411_1_1_2.jpg) and [oblique reference](https://patrickmotorsports.com/cdn/shop/files/BOD-914-631-934-11-JUNE212024_800x.jpg?v=1718988643) show the oval flange, slightly bowed face and two recessed screws. A [side view of the split-color version](https://forums.pelicanparts.com/uploads26/SV1013151625231595.JPG) also shows the crown. Both master lenses use the all-amber US reference 914 631 934 11. The revised cap uses a quadratic surface with a nominal 7.8 mm fall toward the ellipse, an inner prism pattern and the earlier 162 mm fixing pitch. [Six interference checks](lights-checks.json) compare both lenses with the housings, gaskets and fenders. The older FrontSet retains its historical lens. Optical performance and sealing remain untested.

## Reproduction

Run from the repository root with the [master dependencies](../master/README.md#rebuild-and-check). The [interchange report](exchange.json) records adaptive volume and centroid comparisons for solids that exceeded default integration tolerances, along with edge sampling after STEP reimport. These numerical checks do not verify the physical parts.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
python cad/fitments/sample.py
& $fc cad/fitments/seats.py
& $fc cad/fitments/checkgrid.py
& $fc cad/fitments/sections.py
& $fc cad/fitments/road.py
& $fc cad/fitments/indicator.py
& $fc cad/fitments/save.py wheel
& $fc cad/fitments/save.py lamp
& $fc cad/fitments/audit.py wheel
& $fc cad/fitments/audit.py lights
& $fc cad/fitments/audit.py installed
& $fc cad/fitments/seatfit.py
& $fc cad/master/make_master.py step
& $fc cad/fitments/audit.py vehicle
python cad/fitments/exchange.py Road Bucket Signals Open914
& $fc cad/master/tessellate.py
blender --background --factory-startup --python-exit-code 1 --python cad/fitments/studio.py -- Seat Scan Loose Mould Padding Wheel Signal SignalFace
python cad/fitments/board.py
```

Finish the remaining master packing and verification steps. The comparison sheet uses Blender, Pillow and Windows Segoe UI and Consolas fonts.
