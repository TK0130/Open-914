# 914 center structure · measurement record

Copy this form for each reference car. Keep unredacted identifying photographs and complete serials private. Use mm. Blank cells mean unobserved. Do not populate measured columns with CAD estimates.

| Record | Observation |
|---|---|
| Anonymous car ID, production month, market | |
| Engine and gearbox codes, emissions package, options | |
| Operator, independent reviewer and dates | |
| Support condition, shell loading, doors and roof installed | |
| Corrosion and prior repairs by zone | |
| Instrument, calibration, uncertainty and temperature | |
| Origin, plane fit, axis transform and residuals | |

## Establish reference points

Locate endpoints from workshop group 8, sheets 18.1-2/3 and 18.1-3/1. Record each point in the same measured coordinate frame. Independently check the diagonals. Never force an asymmetric or repaired car to match the model. Record the height of each recess and indicate whether the datum is a center, tangent, edge or surface.

| Point | X | Y | Z | Repeat spread | Photograph or scan reference |
|---|---:|---:|---:|---:|---|
| Front left recess | | | | | |
| Front right recess | | | | | |
| Rear left recess | | | | | |
| Rear right recess | | | | | |
| Inner sill left, front / middle / rear | | | | | |
| Inner sill right, front / middle / rear | | | | | |

| Independent span | Manual nominal | First | Repeat | Deviation | Disposition |
|---|---:|---:|---:|---:|---|
| e · front pair | 1184 | | | | |
| f · rear pair | 1272 | | | | |
| d · front left to rear right | 1760 | | | | |
| d · front right to rear left, symmetry check | 1760 | | | | |
| u · inner walls, front / middle / rear | 1228 | | | | |

## Component observations

Photograph each side with a scale in the same plane. Record at least two perpendicular views. Keep a third measurement independent of the dimensions used to fit a photo. Record the source and uncertainty for each feature. Never infer material grade, sheet gauge, bend radius or a hidden flange from the silhouette alone.

| Member | Required observations | Values and source | Reviewer |
|---|---|---|---|
| C01, C02 | Gauge away from seams, trim edges, overlap, drain centers, emboss heights, pedal pad | | |
| C03 | Base and crown at three stations, access cutouts, cable tubes and tabs | | |
| C04 | End stations, bridge rise, flange width, seat pivots and bracket pattern | | |
| C05 | Firewall rake, tunnel opening, outlet centers, upper and lower seams | | |
| C06, C07 | Box sections every 150 mm and at transitions, closing panels, heater openings | | |
| C08, C09 | Handed offsets, tube section, engagement depth, doubler thickness and tie-in | | |
| Front structure | Underbody a, b, g and h per the specified workshop procedure, tower and mount XYZ | | |
| Rear structure | Underbody c per workshop setup, pivot axes, tower centers, mounts and console backing | | |
| U01–06, U18 | Hood channel, intake bank, wiper holes, A-pillar profiles, windshield rake, bond ledge depths, h and i endpoints | | |
| U07–13, U17 | Cap crown, bar and header gap f, roof diagonals x, rear glass o and p, latch axes, untrimmed sail profiles | | |
| U14–16 | Arch centers relative to pivots, full bump and droop, inner section at five angles, lip and baffle profile by VIN | | |
| E01–02 | US marker hole patterns, transverse shoulder and arch sections, lower trim holes, sail and tail closures, VIN and original part stamps | | |
| E03–04 | Gap at six stations per door, hem stack, bare apertures, intrusion reinforcement, lock axis, seal seat and glass clearance | | |
| E05–09 | Lid centerlines, transverse crowns, headlamp arc, inner frame depth, latch stack and hinge sweep at both sides | | |
| E10–13 | Header and targa bar contact, corner heights with latches set, liner and side channel part numbers, seal compression and trunk stowage | | |
| B01–10 | Bumper bends and crowns, cap profiles, guard and bracket holes, rear recess, tow socket, grille type and exhaust position | | |
| B11–12 | End fits, sill rivets, lower slots, receiver center, plug retention and actual wall gauges | | |
| B13–21 | Hinges and swing, aperture dimensions, fixed side covers, mesh pitch and open area, drain paths, spring and latch travel | | |
| G01–09 | Glass markings, crown at five stations, laminate thickness, backlight corner templates, bond depth and trim clip pitch | | |
| G10–20, G32 | Triangle template, sash alignment, guide bend, waist slot, glass contour and thickness at three heights | | |
| G21–31, G33–34 | Crank axis, arm centers, sector pitch, spring wind, roller diameters, adjustment and full sweep | | |
| G35–45 | Uncompressed and fitted seal profiles, corner joints, sail trim sections, coverings and fastener locations | | |
| L01–05, E07 | Sealed-beam markings, actual flange and pad depths, ring clocking, carrier webs, lid edge sections and shroud fixings | | |
| L06–13, F07 | Motor register, three slot axes, crank throw, rod centers, shaft stops, bearing heights and lid sweep on both sides | | |
| L14–18, E01 | Oval aperture template, gasket crown, screw centers, round marker bore and lens diameter | | |
| L19–21, E02, R04 | Rear lens height and four bay widths, wrap radius at three heights, gasket seat, stud pattern and side relief | | |
| L22–26, E03 | Door insert pitch and angle, shoulder section, housing depth, pivot travel and convex glass radius | | |

For each accepted change, record the BOM ID, CAD revision, evidence file, signed deviation, fit result and unresolved discrepancies. Review structural work with a qualified body specialist before any repair.

## Rear mount survey

Use the [factory check and trial diagram](../cad/ga/README.md#rear-mount-study). Record left and right independently. Include the actual support and fixture setup, calibration and uncertainty. Preserve raw scan coordinates and the transform to the project frame (X aft, Y right, Z up). Do not use the trial mounts to register the scan.

| Feature in mm | Left | Right |
|---|---|---|
| Front and rear floor recess centers, XYZ | | |
| Form-bead center and gauge bolt head center, XYZ | | |
| Rear outer seat center, XYZ and bore direction, confirm hole against factory figure | | |
| Other two seat centers, XYZ, in order A then B on the sketch | | |
| Pivot bore centers on both faces, bore diameter, flange and web thickness | | |
| Stud projection, full threads, chamfers, washer location and locknut height, both ends | | |
| Shim count and thickness, outer bracket thickness and hole spacings | | |
| Rail sections normal to X at 1490, 1540, 1610, 1675, 1720, 1800 and 1900, inner and outer skin contours | | |

For a numerical comparison run `python cad/ga/mount_survey.py observations.json` with a copy of this template. Replace observed nulls with XYZ arrays in mm. Use the arm-side center for pivot_face. Verify the seat identity on the car before comparing it with C.

```json
{
  "L": {"front_recess": null, "rear_recess": null, "bead": null, "seat": null, "head": null, "pivot_face": null, "other_pilot_1": null, "other_pilot_2": null},
  "R": {"front_recess": null, "rear_recess": null, "bead": null, "seat": null, "head": null, "pivot_face": null, "other_pilot_1": null, "other_pilot_2": null}
}
```

Distances report observed minus manual nominal. Check the 182 mm projection and the recess spacings and diagonals before interpreting measured_c. Trial_c uses the measured bead and the provisional CAD head. Coordinate deltas are measured minus trial. Null results indicate missing inputs. No tolerances or corrections are applied automatically.
