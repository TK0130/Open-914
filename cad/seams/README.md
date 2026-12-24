# Floor edges, wheelhouses and door pillars

[Front trunk](https://tk0130.github.io/Open-914/#frontpan) · [Rear trunk](https://tk0130.github.io/Open-914/#rearpan) · [Footwell](https://tk0130.github.io/Open-914/#footwell) · [Door opening](https://tk0130.github.io/Open-914/#sillshell) · [FreeCAD](Seams.FCStd) · [STEP](Seams.step)

These 11 **image reference CAD** parts replace the same occurrences in the [master](../master/). The files here contain only those parts in car coordinates. The exterior skins are hidden in the comparisons. Teal and orange distinguish the panels under review. The original [body studies](../review/chassis/) remain available for comparison.

The drawings and photographs establish which panels meet and the general shape of each joint. The model uses the edges of the existing panels to estimate the missing material. The clearances, bend radii, flange widths and sheet thicknesses are provisional. No factory seam tolerance, body scan or measurement of an original joint was available for these changes. **Do not use these dimensions to cut a repair panel or set up a body jig.**

![The wheelhouse ledges reach the front pan and the rear pan follows the luggage side panels](review.png)

## What supports each change

The plate links open the US Porsche parts catalog. The repair links use the PDF page numbers of the workshop manual. A parts illustration identifies the stampings. The repair sequence and exposed metal show how they meet.

| Occurrences | Evidence and interpretation | How the model fits the adjacent panel |
|---|---|---|
| F04, fuel tank divider | [801-15, items 2 and 4](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296) and [exposed front trunk](https://images.squarespace-cdn.com/content/v1/61f95edf3a460c6aed398fb5/e3cb360a-a27d-445e-b3fb-5b4ea0de34c0/IMG_8580.jpeg) show a transverse wall terminating at the wheelhouses. The [1972 shell](https://www.martinmidengine.com/1972-porsche-914-17l) supports the layout only. | Extend both plain end lands and turn them along F05. Keep the pressed fields, upper fold and mounting holes. |
| F05 L/R, wheelhouses | [Front clip, 801-15](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296) and [wheelhousing replacement](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=158) connect the housing to the floor and the hinge pillar. | Form the lower ledge to follow the F01 trim curve, slope and raised shelf. Turn the aft apron onto U05 behind the arch. |
| F07 L/R, headlight pockets | [801-15, items 3 and 5](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296) and [front-end section repair](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=147) show the bucket side and its connection to the front cross panel. | Carry the outer cheek below the pivot bracket and turn the leading lip along the angled F03 face. Preserve the existing lamp and cable openings. |
| R02, rear luggage floor | [801-10, item 10](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=293), [rear crossmember repair](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=180) and [uncovered 1974 trunk](https://topclassiccarsforsale.com/uploads/photoalbum/1974-porsche-914-20-27797-miles-zambezi-green-ac-5-speed-center-console-ww-11.jpg) show an upper shelf, a sloping step and a lower tray running out to the sides. | Follow both R13 walls around their change of direction. Trim to the existing left and right floor profiles individually, keeping the beads, drains and shock pockets. |
| U18, lower front bulkhead | [801-20, item 1](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=300), [801-05, items 1 and 2](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=290) and [floor installation photos](https://restoration-design.com/blog/how-to-914-complete-floor-pan-installation/) show the floor perimeter turning into the front wheel recess. | Transition from the existing 193 mm C01 trim radius to the two walls above the curved corner. Follow the sloping F05 edge and turn the rear lip toward U05. The radius comes from C01. |
| U05 L/R and U11 L/R, hinge and latch pillars | [801-15, items 7, 13, 18 and 19](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=296), [801-20, item 4](../../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=300), [hinge pillar and rocker repair](https://documents.cdn.ifixit.com/aAOKKbQxSVbGeMVx.pdf#page=159) and [longitudinal repair photos](https://zyyz.com/motorsport/project_914_03_04.htm) locate the post feet on the stepped sill and show the jack reinforcement. | Continue the lower walls, folding separate inner and outer feet onto C06 and C07. Relieve the rear foot around the jack support. |

![Front footwell and hinge pillar compared at identical camera angles](posts.png)

## Measured gaps in the model

Each [station](stations.json) starts on an unchanged part of the mating surface. [The test](stations.py) intersects a short line with that surface, then measures the shortest 3D distance from that point to each version of the adjoining solid. Results include both sides. These point samples do not establish a continuous weld or a weatherproof shell.

| Joint | Points | Previous mm | Revised mm |
|---|---:|---:|---:|
| Tank divider to wheelhouses | 4 | 59.4 | 0.08 |
| Wheelhouses to front floor | 8 | 9.37–90.40 | 0.08 |
| Aprons to hinge pillars | 2 | 20.28 | 0.30 |
| Lamp pockets to front cross panel | 6 | 31.84–32.38 | 0.13 |
| Rear pan to luggage sides | 8 | 36.87–109.66 | 0.09–0.10 |
| Toe wall to wheelhouses | 2 | 20.40 | 0.10 |
| Toe wall to curved floor edge | 2 | 106.55 | 0.32 |
| Pillars to inner sills and hinge pillars to outer sills | 6 | 21.80–27.22 | 0.10–0.11 |

[Installed interference checks](interference.json) found zero common solid volume in 259 candidate pairs involving these revisions at the saved position. The test uses bounding boxes to discard distant pairs. It does not check suspension travel or unrelated pairs. [Exchange and mesh checks](checks.json) compare both STEP exports with the native shapes, including volume, centroid, face count and 13 samples per edge in both directions. Where a seam changes during export the test also checks distance to the trimmed surface. All 11 meshes are closed and within 0.2% of the native surface area.

**Still open for measurement.** The outboard corners around the rear shock pockets need sections through the wheelhouse and a tire travel check. The narrow gap at the front end of the sill needs a view behind the hinge pillar. The lower engine firewall around the heater passages remains unchanged. A square-on photo with a ruler across either side of one of these joints, or a scan including the neighboring panels, would help distinguish missing metal from necessary clearance. [Contribute measurements](../../CONTRIBUTING.md).

## Reproduce the checks

From the repository root, use the [master build environment](../master/README.md) and Pillow for the comparison plates. Start with the checked-in base studies. Rebuild the master and browser files whenever the solids change.

```powershell
$fc = 'C:/Program Files/FreeCAD 1.1/bin/python.exe'
& $fc cad/seams/returns.py
& $fc cad/seams/assembly.py
& $fc cad/master/make_master.py step
& $fc cad/seams/audit.py
& $fc cad/seams/stations.py
& $fc cad/master/tessellate.py
python cad/seams/collect.py
& $fc cad/seams/baseline.py
blender --background --factory-startup --python-exit-code 1 --python cad/seams/studio.py -- Front Rear Foot Post
python cad/seams/board.py
```

Continue with the packing and verification steps in the master guide.
