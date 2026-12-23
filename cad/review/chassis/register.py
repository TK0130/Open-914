"""Build the offline index from CAD checks and the original per-occurrence manifests."""
from pathlib import Path
import base64, json, zlib
from array import array
import sys
here=Path(__file__).resolve().parent
root=here.parents[2]
build=root/'build'
entries=[
 ("Vehicle","1974 US · assembled body",[-1.1,-1.72,0.89],"All existing CAD keys, with the roof on and the headlights down. Use Explode or isolate a part. The complete car BOM also lists unmodeled components including the running gear."),
 ("Body","Body shell",[-0.87,-1.58,1.08],"Inspect the windshield bed, pillar feet and the rear arch ties in the installed view. Explode separates the upper and lower assemblies. Weld continuity and original body dimensions are unverified."),
 ("Upper","Upper structure",[0.7,-1.4,0.8],"The 27 upper members include the cowl, opening frames, posts, rear wheelhouses and sails. Verify roof slope and the corners of each aperture."),
 ("Cowl","Cowl and plenum",[-0.38,-0.44,1],"Check the sixteen turned slots and twin wiper recesses. Pitch, sump shape, outlet size and washer hole positions are estimates."),
 ("Screen","Windshield surround",[-0.85,-0.4,1],"Inspect the reveal piercings, lower access ports and upper fastening seats. The inclination is assumed."),
 ("Targa","Targa bar and rear frame",[0.76,-1.5,0.67],"Compare the transverse crown, inside rail, rear glass step and upper ends of the sails. The hidden ribs and their joints are inferred."),
 ("PostsR","Right door pillars",[0.86,1,0.32],"Inspect both hinge pads and the four-hole striker island. Verify the actual fixing pattern and reinforcements."),
 ("WheelhouseR","Right rear wheelhouse",[0.42,1,0.58],"The rolled outer return carries fourteen pilot holes. Verify hole locations, wheel clearance and both joining flanges."),
 ("FenderR","Right front fender",[-0.28,1,0.28],"Compare the flattened arch crown, four-hole marker layout and underturned lip to the stripped fender. The marker height remains provisional."),
 ("QuarterR","Right rear quarter",[0.38,1,0.34],"Inspect the three tangent radii and the folded lower lip. The side photograph guides the proportions only."),
 ("DoorR","Right door shell",[-0.46,-1,0.36],"Check the diagonal pressing, lock face, paddle pocket and bottom drains. No intrusion bar or regulator travel is implied."),
 ("CoverR","Right headlamp lid",[0.27,1,-0.9],"Inspect the relieved hinge edge and the two underside rail seats. Installed pose is closed. Check the lift path on the car."),
 ("PostsL","Left door pillars",[0.86,-1,0.32],"Inspect both hinge pads and the four-hole striker island. Verify the actual fixing pattern and reinforcements."),
 ("WheelhouseL","Left rear wheelhouse",[0.42,-1,0.58],"The rolled outer return carries fourteen pilot holes. Verify hole locations, wheel clearance and both joining flanges."),
 ("FenderL","Left front fender",[-0.28,-1,0.28],"Compare the flattened arch crown, four-hole marker layout and underturned lip to the stripped fender. The marker height remains provisional."),
 ("QuarterL","Left rear quarter",[0.38,-1,0.34],"Inspect the three tangent radii and the folded lower lip. The side photograph guides the proportions only."),
 ("DoorL","Left door shell",[-0.46,1,0.36],"Check the diagonal pressing, lock face, paddle pocket and bottom drains. No intrusion bar or regulator travel is implied."),
 ("CoverL","Left headlamp lid",[0.27,-1,-0.9],"Inspect the relieved hinge edge and the two underside rail seats. Installed pose is closed. Check the lift path on the car."),
 ("Hood","Front luggage lid",[-0.15,-0.45,-1],"Compare the eight apertures, raised latch land and open-backed braces with the underside photo. The folded seam is an approximation."),
 ("Deck","Rear luggage lid",[0.4,0.3,-1],"Inspect the diagonal webs around three openings, the hinge slots and center latch. Mounting holes are study positions."),
 ("Roof","Late removable top",[0.45,0.36,-1],"Inspect the two hollow cross rails, recessed liner corners and retainer channels. Seal compression and latch travel are unverified."),
 ("Bumper","Front bumper and apron",[-1,0.48,0.46],"Turn over to inspect the four attachment bridges, slotted grilles and the two plain shanks behind each guard. Verify their pitch and the vehicle options."),
 ("BackBumper","Rear bumper and apron",[1,-0.39,0.42],"Check the plug lip, plate recess, exhaust return, end slots and the two reverse brackets. The bumper face crown remains provisional."),
 ("Grille","Engine grille",[0.5,-0.26,1],"The sheet has 1,397 diamond cutouts. The flat strands approximate expanded metal. Check spacing, bend and letter fixings."),
 ("Rain","Rain tray",[-0.86,-0.46,-1.4],"Inspect the two long ribs, end dishes, corner outlets and the turned hose barbs. Confirm the installation heights and hose size."),
 ("Hatch","Engine lid and hinges",[0.74,-0.36,-1.27],"Compare the five windows, slotted reinforcement and hinge ears with the dismantled lid. The screen and tray are separate groups."),
 ("Windshield","Windshield and reveal",[-0.89,0.65,1.14],"Explode to inspect the recessed bond and three splice pieces. The stepped edge indicates the ply break. The glass is one solid."),
 ("RearGlass","Rear glass and bond",[1,0.4,0.53],"Inspect the rounded bead and slotted setting blocks. The opening follows the virtual diagonal. Glass thickness and edge finish need verification."),
 ("BarFinish","Targa finish and rear seal",[0.42,-0.21,0.79],"Inspect the hollow seal section and two turned edges of the bright strip. Grain and mounting clips are omitted."),
 ("Header","Windshield top seal",[-0.97,-0.33,1.3],"Check the hollow bulb and upper contact strip. Corner joints to the pillar runs are provisional."),
 ("SideMeshR","Right engine side grille",[0.48,1,1.2],"Inspect the staggered diamond layout and radiused outside corners. The fixed cover is separate."),
 ("SideMeshL","Left engine side grille",[0.48,-1,1.2],"Inspect the staggered diamond layout and radiused outside corners. The fixed cover is separate."),
 ("SideVentR","Right fixed cover",[0.4,1,1],"Check the returned vent opening, fixing seats and hollow piping. The grille is a separate part."),
 ("SideVentL","Left fixed cover",[0.4,-1,1],"Check the returned vent opening, fixing seats and hollow piping. The grille is a separate part."),
 ("RegulatorR","Right window regulator",[0.42,-1,0.38],"Study the large sector opening, wound spring, grooved rollers and splined spindle. The spring joins the hub for display. Static raised position only."),
 ("RegulatorL","Left window regulator",[0.42,1,0.38],"Study the large sector opening, wound spring, grooved rollers and splined spindle. The spring joins the hub for display. Static raised position only."),
 ("SideGlassR","Right door glass",[0.36,1,0.39],"Inspect the rounded glass edges and the two lips of the fixed vent seal. Guides and regulator are separate."),
 ("SideGlassL","Left door glass",[0.36,-1,0.39],"Inspect the rounded glass edges and the two lips of the fixed vent seal. Guides and regulator are separate."),
 ("GuidesR","Right glass guides",[0.34,1,0.42],"Zoom into the mouth of the liner. Verify the bend and adjuster foot at the bottom of each channel."),
 ("GuidesL","Left glass guides",[0.34,-1,0.42],"Zoom into the mouth of the liner. Verify the bend and adjuster foot at the bottom of each channel."),
 ("ScrapersR","Right belt seals and retainer",[0.48,1,0.54],"Inspect the hollow outer blade, inner wipe and countersunk retainer. No compression or flock thickness is established."),
 ("ScrapersL","Left belt seals and retainer",[0.48,-1,0.54],"Inspect the hollow outer blade, inner wipe and countersunk retainer. No compression or flock thickness is established."),
 ("SailR","Right sail facing and trim",[0.49,1,0.44],"Check the leading holes against the sail and inspect the five inferred base clip seats. Confirm the trim package on the car."),
 ("SailL","Left sail facing and trim",[0.49,-1,0.44],"Check the leading holes against the sail and inspect the five inferred base clip seats. Confirm the trim package on the car."),
 ("DoorSealR","Right door and pillar seals",[0.46,1,0.32],"Inspect the cut ends for the air chambers, fastening lips and angled wipes. No compressed fit is asserted."),
 ("DoorSealL","Left door and pillar seals",[0.46,-1,0.32],"Inspect the cut ends for the air chambers, fastening lips and angled wipes. No compressed fit is asserted."),
 ("PodR","Right deployed headlamp",[-1,-0.58,0.55],"Check the hollow reflector, three terminals, drilled ears, rolled lip and carrier. This group is deployed. The vehicle view rotates the pod down 60 degrees."),
 ("PodL","Left deployed headlamp",[-1,0.58,0.55],"Check the hollow reflector, three terminals, drilled ears, rolled lip and carrier. This group is deployed. The vehicle view rotates the pod down 60 degrees."),
 ("LiftR","Right headlamp drive",[-0.51,-1,0.38],"Check the ribbed case, crank, two sleeves and slotted hinge supports. The pose is closed. The revised details have only a static clearance check."),
 ("LiftL","Left headlamp drive",[-0.51,1,0.38],"Check the ribbed case, crank, two sleeves and slotted hinge supports. The pose is closed. The revised details have only a static clearance check."),
 ("IndicatorR","Right front turn signal",[-0.66,-1,1.2],"Inspect the recessed perimeter gasket, socket cutouts and fluted amber lens. Prism angles and optical performance are unverified."),
 ("IndicatorL","Left front turn signal",[-0.66,1,1.2],"Inspect the recessed perimeter gasket, socket cutouts and fluted amber lens. Prism angles and optical performance are unverified."),
 ("MarkerR","Right side marker",[0.5,1,0.52],"The locator below the two screws is inferred from the fourth hole on two bare fenders. Check the reverse face on an original US lamp."),
 ("MarkerL","Left side marker",[0.5,-1,0.52],"The locator below the two screws is inferred from the fourth hole on two bare fenders. Check the reverse face on an original US lamp."),
 ("TailLampR","Right rear lamp",[1,0.48,0.42],"Check the four socket backs and the transition into the side return. Clear and red zones belong to the same lens record."),
 ("TailLampL","Left rear lamp",[1,-0.48,0.42],"Check the four socket backs and the transition into the side return. Clear and red zones belong to the same lens record."),
 ("MirrorR","Right exterior mirror",[1,0.51,0.35],"Inspect the saddle relief, keyhole and center slot. Driver glass is flat. Passenger glass uses an unverified 2.3 mm crown and is optional."),
 ("MirrorL","Left exterior mirror",[1,-0.51,0.35],"Inspect the saddle relief, keyhole and center slot. Driver glass is flat. Passenger glass uses an unverified 2.3 mm crown and is optional."),
 ('Chassis','Chassis assembly',[-.86,-1.45,1.15],'All original center, front and rear keys plus the rocker covers, plugs and three hardware details. Inspect the two suspension regions and tray contact. Sheet joins, hinge placement and model-year differences still need measurement.'),
 ('Front','Front compartment',[-1.25,-.66,1.18],'Inspect the curved closing panel, two headlamp boxes and the floor well. The A-arm and cross-tube positions are for survey planning only.'),
 ('RearModule','Rear compartment',[1,-1.3,1.27],'Check the shelf and battery support, tower crowns, hinge cups and folded channels. The R15 foot has point contact with the right shelf. Full flange contact is unverified.'),
 ('Engine','Engine bay shelves and wall',[1,-.62,1.16],'Inspect the two different shelves, swept seal channels, upper wall and the four-cylinder mount seats. The shelf contour, seal section and attachment pattern require measurement.'),
 ('RearSides','Shock towers and side panels',[.82,-1,.69],'Isolate a shock crown or side panel to inspect the returns. The shield uses the catalog sketch and a provisional location. The left panels are handed copies.'),
 ('ArchR','Right front wheelhouse',[-.47,-1,.96],'Check the rolled wing ledge, oblong strut crown and headlamp harness openings. Seat rake and the positions of the three adjusters remain uncertain.'),
 ('ArchL','Left front wheelhouse',[-.53,1,.84],'Mirrored wheelhouse and pocket. Confirm the left-side piercings and strut slot directions on a body before adopting them.'),
 ('Closing','Front closing panel',[-1.4,.48,.45],'Compare the nine openings in the lower band and the punched latch seat to the early replacement panel. Confirm the bumper attachment reinforcement and exact end profile.'),
 ('Divider','Fuel tank bulkhead',[-1,.47,.47],'Review the upper fold, four pressed fields and cable piercings. The assumed rake is 12.55 degrees.'),
 ('TowMount','Towing lug and saddle',[-.58,-1,.32],'The inverted saddle is inferred from PET. The towing eye is scaled from a photograph. No load or weld information has been verified.'),
 ('Underbody','Underbody assembly',[-.83,-1.57,1.4],'Start at the center floor, then inspect the sill ends, rear rails and luggage floor. Explode separates the groups. The rear floor support stack and weld joints are unresolved.'),
 ('Structure','Front floor and center tub',[-.78,-1,1.28],'Check the front floor seam, the inboard sill faces and the firewall returns. Use Explode to separate the sills, jack assemblies and cabin fittings. The crossmember and seat positions are provisional.'),
 ('Tub','Cabin floor assembly',[.88,-1,1.4],'Check how the crossmember rises over the tunnel, then isolate a hinge or a pan. The four brace positions follow the earlier model. Brace quantity and seat spacing need checking.'),
 ('Nose','Front luggage floor',[-.64,-.65,1.3],'Inspect the spare-wheel well and the pressed fields around it. Turn the model over for the suspension reinforcements. Mount height and outer attachment spacing are provisional.'),
 ('RailR','Right rear longitudinal',[.45,-1,.53],'Inspect the inner web, lower collars and forward step. Separate the mounts to inspect the rail behind them. The transitions and weld flanges need measurement.'),
 ('RailL','Left rear longitudinal',[-.45,1,.53],'The left rail is a provisional hand of the right. Confirm the openings, inner layers and suspension datums on an unmodified car.'),
 ('ConsoleR','Right trailing-arm mounts',[-.49,-1,-.56],'Look underneath for the offset three-seat pattern. The pivot sleeve and gussets are on the opposite side of the rail. No removable carrier or adjustments are modeled.'),
 ('ConsoleL','Left trailing-arm mounts',[.49,1,-.56],'Review the three pilot holes and the turned sleeve on the inner cheek. The mirrored layout needs confirmation.'),
 ('Trunk','Rear luggage compartment',[1.06,-.59,1.37],'Inspect the continuous ribs around the forward bend and the asymmetric raised fields in the floor. Reverse the view for the swept lamp panel. Rear lamp stud centers are assumptions.'),
 ('Luggage','Rear floor and forward closure',[1,-.72,1.6],'Compare the high and low luggage levels with the 1974 photograph. The seam edges and plug details remain unmeasured.'),
 ('Battery','Battery tray and support',[-.84,-1,.75],'R16 sits above the original R15 candidate. The two faces touch at the modeled height. Check the inclination of the support flanges and the hole alignment before inferring a weld footprint.'),
 ('SillsR','Right sill and rocker',[.48,-1,.84],'Separate the rocker and threshold to inspect the recessed jack receiver and the right inner rail. The two sides have different access stations.'),
 ('SillsL','Left sill and rocker',[-.48,1,.84],'Inspect the oval openings on the inboard face. Verify handedness, end closures and clip positions on an original rail.'),
 ('Firewall','Lower firewall',[.26,-.46,1.3],'The engine-side view retains the asymmetric cluster of cable openings. Hole identity, edge returns and the tunnel transition need measurement.'),
 ('Seat','Seat hinge and floor brace',[-.45,-1,.8],'Isolate a leaf or the pin for a close view. The leaf cleared the fork, riser and pin at 21 sampled angles from 0° through 40°. Travel stops and fasteners are unverified.'),
 ('Jack','Jack receiver and cover',[.72,-.95,.77],'Inspect the inclined mouth, the opening in the pressing and the ribs inside the cap. The clearance test used a virtual 7/8 inch square bar. Never use this geometry to locate a lift point.'),
 ('Pivot','Rear trunk hinge pivot',[.3,-1,.65],'Inspect the cup and bolt runout. The shoulder is modeled at 12 mm and the thread at M8 × 1.25. The insert uses a plain clearance bore.'),
 ('Arm','Front A-arm reinforcement',[.2,-.73,1.05],'Check the bridge between the upper bosses, the center pressing and all three pilot entries. The 77 mm pitch comes from the earlier layout.'),
 ('Cross','Cross-tube mounting pad',[.36,-1,.95],'Inspect the open underside and stepped insert. The part split and right-side identity remain provisional.'),
 ('Spare','Spare-wheel hold-down',[.22,-1,.37],'The folded bridge and nut are separate. Check the underside and the nut seat against the early spare-wheel fastener.'),
 ('Tow','Front towing eye',[.25,-.42,1],'The two hole diameters and spacing follow the photograph in proportion. The saddle, weld and overall scale remain unresolved.'),
 ('Cabin','Tunnel and seat crossmember',[.58,-1,1.16],'Inspect the tunnel access covers and edge folds. The front cover is inferred from the catalog and has the weakest evidence here.'),
 ('Pans','Front and rear cabin pans',[1,-.68,1.52],'Inspect the stopped beads, ledges, pedal relief and four open drain rims. The pan split is a service boundary.'),
 ('Tray','Battery tray',[.6,-1,.94],'Check the retaining lip, the slots in the high flange and the transition into the recessed floor.'),
 ('Pivots','Rear pivot pair',[1,-.45,.62],'Both pivots use the same thread hand. Opening width supplies a provisional station for each cup.')]
def pack(seq,kind):
    a=array(kind,(x for row in seq for x in row))
    if sys.byteorder!='little':a.byteswap()
    assert a.itemsize==4
    return a.tobytes()
groups={};lookup={};meshes={};buffers=[]
# These documents retain the same part coordinates. Reuse the assembled mesh for each occurrence.
shared={'Chassis','Upper','Screen','Cowl','Targa','PostsR','PostsL','WheelhouseL','WheelhouseR','Structure','Front','RearModule','Nose','Pans','Cabin','Underbody','Tub','Luggage','Trunk',
        'RailL','RailR','ConsoleR','ConsoleL','Engine','Pivots','RearSides','Closing','Divider','TowMount','ArchL','ArchR'}
shared.update(["Body","FenderR","QuarterR","DoorR","CoverR","FenderL","QuarterL","DoorL","CoverL","Hood","Deck","Roof","Bumper","BackBumper","Grille","Rain","Hatch","Windshield","RearGlass","BarFinish","Header","SideMeshR","SideMeshL","SideVentR","SideVentL","RegulatorR","RegulatorL","SideGlassR","SideGlassL","GuidesR","GuidesL","ScrapersR","ScrapersL","SailR","SailL","DoorSealR","DoorSealL","LiftR","LiftL","IndicatorR","IndicatorL","MarkerR","MarkerL","TailLampR","TailLampL","MirrorR","MirrorL"])
master={}
for group,title,view,note in entries:
    path=here/group
    rows=json.loads((path/'check.json').read_text())['parts']
    for ext in ['step','FCStd']:assert (path/(group+'.'+ext)).stat().st_size>1000
    mesh=json.loads((build/(group+'-review.json')).read_text())
    assert [r['key'] for r in rows]==[d[0] for d in mesh]
    members=[]
    for row,(key,name,color,pts,faces,offset) in zip(rows,mesh):
        if group in shared:
            original,volume=master[key]
            assert abs(volume-row['volume_mm3'])<.01 and original['size']==row['size_mm']
            members.append(dict(original,color=color,offset=offset))
            lookup.setdefault(key,[]).append(group)
            continue
        if group.startswith('Sills'):
            pts=[[x,-z,y] for x,y,z in pts];offset=[offset[0],-offset[2],offset[1]]
        assert max(max(f) for f in faces)<len(pts)
        blob=pack(pts,'f')+pack(faces,'I')
        if blob not in meshes:
            meshes[blob]=len(buffers)
            buffers.append(base64.b64encode(zlib.compress(blob,5)).decode())
        info=dict(key=key,name=name,row=row['row'],size=row['size_mm'],color=color,offset=offset,
                  count=len(pts),mesh=meshes[blob])
        if group=="Vehicle":master[key]=(info,row["volume_mm3"])
        members.append(info)
        lookup.setdefault(key,[]).append(group)
    groups[group]=dict(title=title,view=view,note=note,members=members)
numbers={item['id']:item['number'] for f in (root/'bom').glob('*.jsonl') for item in map(json.loads,f.read_text(encoding='utf8').splitlines())}
numbers.update({row[0]:row[4] for row in json.loads((root/'bom/supplement.json').read_text(encoding='utf8'))})
inventory=[]
for module in ['center','front','rear','upper','exterior','trim','glazing','lighting']:
    manifest=root/'cad'/('manifest.json' if module=='center' else module+'-manifest.json')
    for orig in json.loads(manifest.read_text()):
        key=orig['key'];options=sorted(lookup.get(key,[]),key=lambda group:len(groups[group]['members']))
        if key=='R15':state='Prior review'
        elif not options:state='Queued'
        elif key in ['C11','F11','R05']:state='Catalog inference'
        elif key=='L26L':state='Interface study'
        elif (key[0] in 'UEBGL' and key.endswith('L')) or (key[:3] in ['C13','C14','C15','C16','C17'] and not key.endswith('LI')) or key in ['F05L','F06L','F07L','R09L','R11L','R12L','R13L','R14L','R06L','R07L','R08L','F08L','F09R','F10R','R17L','R18L','C07L','C08L','C09L','C10L','B11L','B12L']:state='Repeated or handed'
        elif key[:3] in ['G01','G02','G05','G06','G07','G08','G09','G10','G11','G13','G14','G16','G25','G27','G28','G29','G30','G31','G32','G33','G34','G35','G37','G38','G39','G45','U02','U13','U17','U18','E07','B08','B20','L06','L07','L08','L09','L10','L11','L13','L26']:state='Interface study'
        else:state='Photo study'
        inventory.append(dict(key=key,module=module,name=orig['name'],row=orig['row'],part_number=numbers[orig['row']],state=state,groups=options))
assert len(set(a['key'] for a in inventory))==len(inventory)==294
assert all(i['groups'] and 'Vehicle' in i['groups'] for i in inventory)
assert set(lookup)-set(a['key'] for a in inventory)=={'R17N','R17NR','R17NL','F02N'}
for state in sorted(set(i['state'] for i in inventory)):print(state,sum(i['state']==state for i in inventory))
(here/'coverage.json').write_text(json.dumps(inventory,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
html=(here/'viewer.html.in').read_text(encoding='utf-8-sig')
page=html.replace('@BUFFERS@',json.dumps(buffers)).replace('@DATA@',json.dumps(groups,separators=(',',':'))).replace('@ROWS@',json.dumps(inventory))
(here/'index.html').write_text(page,encoding='utf8')
print('Offline viewer bytes',len(page))

