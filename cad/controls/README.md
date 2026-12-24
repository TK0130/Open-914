# Floor controls and door hardware | 1974 US 914-4

[Explore the installed assembly](https://tk0130.github.io/Open-914/#lower) · [FreeCAD](Controls.FCStd) · [STEP](Controls.step) · [74 occurrences](parts.json) · [Master](../master/)

**Image reference CAD.** The catalog identifies the parts and some hardware sizes. The photographs and existing model constrain the shapes and location. No factory dimensional drawing, verified scan registration or physical fit test establishes tolerances here. Keep original parts for measurements before making replacements.

![Pedal assembly, tilt frame, brake, side shift and tunnel](review.png)

## What the references establish

The [1974 interior photographs by Erik Olsen](https://eriksolsen.com/photography/shoots/2026/07/1974-creamsicle-porshce-914-can-am-le/) show one car. The numbered images below refer to that set. PET links open the USA catalog in this repository. The exploded views establish relationships and handedness. Section dimensions and clearances in the generators are reconstruction choices unless identified as catalog values.

| Inspect | Evidence | Reconstruction and open questions |
|---|---|---|
| [Pedals](https://tk0130.github.io/Open-914/#pedals) | [PET 702-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=280), photo 110 | Floor-hinged ribbed accelerator, hinged foot, link, formed cradle, bushes, cross shaft, brake sleeve, separate arms and chevron pads. Verify pivot height, pedal spacing, accelerator linkage and floor studs. The master cylinder, springs and full cable run are outside this study. |
| [Footboards](https://tk0130.github.io/Open-914/#boards) | [PET 807-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=336), items 16, 17 and 26, [replacement board](https://914rubber.com/pedal-floor-board) and photo 110 | Angled driver board, relieved slots, separate edge trim, countersunk holes and slotted clutch stop. The model assumes a 9 mm board. The passenger side uses the through-1974 insert 914 551 429 10. Its rear pockets, thickness and outer edges are provisional. The steel floor pans remain separate in the master. |
| [Shifter](https://tk0130.github.io/Open-914/#shifter) | [PET 701-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=273), photos 94 and 96 | The side-shift housing has a drawn hollow crown, collar, bushing, bent lever, boot, knob and lower clevis. Item 20 gives three M8 × 15 fasteners. Their triangular spacing, the lever rake, boot profile and location of the selector pivot are estimated. No gear selection or reverse lockout is simulated. |
| [Tunnel](https://tk0130.github.io/Open-914/#tunnel) | [PET 801-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=290), item 6, [clutch tube repair photos](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/105417-clutch-tube-broke-see-photo.html) and [accelerator cable discussion](https://forums.pelicanparts.com/porsche-914-914-6-technical-forum/583573-accelerator-cable-replacement-refurbish.html) | C03 replaces the earlier four pilots with the three-hole mount. Hide it to inspect the doubler, selector tube and two separate hollow conduits. Stays, weld locations and straight routing are inferred. Ends stop inside the tunnel. C11 and C12 remain separate in the master. |
| [Handbrake](https://tk0130.github.io/Open-914/#handbrake) | [PET 701-10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=276), late lever and pushrod 2/1 and 3/1, photos 73 and 89 | Non-folding lever beside the left seat, grip, release button, partial pushrod, sector, pin and two flanged bushes. Tooth pitch, sill attachment and rest angle require measurement. The pawl and rear cables are absent. |
| [Seat rails](https://tk0130.github.io/Open-914/#runners) | [PET 808-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=349), [supplied rail image](../../Stock%20parts/Mechanical/Interior/Seats/Driver%20Seat/Driver%20seat%20rails.png) and [original listing](../../Stock%20parts/Mechanical/Interior/Seats/Driver%20Seat/readme.md) | Nested returned channels, slotted upper shoes, transverse ties, lower mounting pads, height sectors and adjustment handles. Left and right rail numbers follow the side of each seat. Upper fasteners, slide travel, lock engagement and pitch require a physical seat and frame. |

## Interior handles

![Release, window crank and passenger armrest](handles.png)

[Release](https://tk0130.github.io/Open-914/#release) · [Window crank](https://tk0130.github.io/Open-914/#winder) · [Passenger pull](https://tk0130.github.io/Open-914/#grab) · [Door trim STEP](../cabin/Cabin.step)

[PET 804-00](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=323) lists releases 411 837 071 and 072. [Close-up photographs of the left release](https://carcustomonline.com/vw-bus-super-beetle-porsche-914-chrome-driver-side-inside-door-release-handle/) show a recessed black surround, a long upper paddle and a shorter lower tab with fluting and a common upright pivot. The right side follows the same construction. The [cabin model](../cabin/) contains the release parts and the passenger pull that rises from the padded armrest into the upper door mount. Photos 79 and 80 guide the door layouts.

The two crank assemblies in this folder replace G33 and G34 on each side and add separate spinners and recessed retaining screws. [PET 804-05](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=328) identifies the crank, M5 × 10 screw and rosette. The spindle locations are inherited. [The sweep check](../cabin/measure.py) encloses the entire arm, screw and spinner at all angles and finds 7.35 mm minimum to the door trim on both sides. It excludes the operator's hand, internal linkage and any flexible motion.

## Installed position and checks

X increases aft, Y points toward the passenger side and Z points up. Dimensions are in mm. The existing hinge pairs at absolute Y 220 and 455 set each seat center at ±337.5. Relative to the earlier assembly both [seat models](../fitments/) move 35 aft, 26.5 inward and 41 down. The runner slope of 0.067 follows the shell base. This is one estimated tilt and fore-aft setting. No physical seat mounting stack has been measured.

[Installed solid checks](interference.json) cover 440 bounding-box candidate pairs involving these 74 solids and the 22 repositioned seat solids in the active master. None exceeded 0.001 mm³ of common volume. [Mesh checks](checks.json) record solid volumes, faces, closure and relative area change. [Minimum surface distances](dimensions.json) describe this static model only. Small intentional gaps separate mating faces for inspection and do not specify manufacturing tolerances.

| Selected pair | CAD gap in mm |
|---|---:|
| Clutch or brake arm to driver board | 11.50 |
| Pedal shaft to brake sleeve | 0.15 |
| Shifter housing to tunnel | 0.10 |
| Lever to rubber boot | 0.049 |
| Left outer and right inner slider to respective seat shell | 1.64 |
| Parking brake lever to left seat shell | 9.92 |
| Parking brake lever to left longitudinal | 12.00 |

For a fit report, include the year, seat setting and a scale in the plane of the measured surface. Particularly useful measurements are a rail section with sheet gauge, the seat bolt pattern, pedal pivot height above the pan, the three shifter hole centers and the release pivot to paddle tip. [Report a measurement](https://github.com/TK0130/Open-914/issues/new).

## Rebuild

Follow the [master instructions](../master/README.md) from the repository root. Run `cad/cabin/assembly.py` and `cad/controls/assembly.py` with FreeCAD Python before building the master. The controls generator reads the previous tunnel from the center study. Run `cad/controls/check.py`, `cad/cabin/check.py` and `cad/cabin/measure.py` against the saved master. For the review sheets, run Blender 3.5 in background mode with `--python cad/cabin/studio.py -- Left Right Pedals PedalBack Tower Tracks Brake Tunnel Release Grab Winder`, then run `python cad/controls/board.py` with Pillow installed.
