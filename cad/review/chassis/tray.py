"""Battery tray, with independent interference test against the previous R15 candidate."""
from forms import *
def tray():
    # Constrain the straight clear span to about ten inches. Front edge has two oblique returns.
    deck=profile([V(x,y,-1.2) for x,y in [(-129,-82),(-51,-107),(51,-107),(129,-82),(129,93),(-129,93)]],
                 [2,21,21,2,2,2],1.2*Z)
    # Paired rectangular dies with rounded corners and radiused break lines.
    die=drawn(153,130,172,149,-10,-1.2,6.5)
    inside=drawn(152,129,171,148,-8.8,0,5.3)
    deck=deck.fuse(moved(die,6*Y)).cut(moved(inside,6*Y)).removeSplitter()
    for z,r in [(-10,4.5),(-8.8,3.3),(-1.2,3.3),(0,4.5)]:
        deck=edge_round(deck,r,lambda e:e.BoundBox.ZLength<.001 and abs(e.CenterOfMass.z-z)<.001 and
                       abs(e.CenterOfMass.x)<89 and abs(e.CenterOfMass.y)<82)
    deck=deck.cut(cyl(0,0,-12,5.25,18)).cut(cyl(0,-93,-4,5.4,9))
    # Rounded upper scallops and two pierced tabs on the tall end.
    end=strip([V(x,-81,z) for x,z in [(-125,-.6),(-129,-.6),(-129,43)]],173*Y,1.2,2.45)
    trim=[(-85,-2),(-85,5),(-71,31),(-48,31),(-41,24),(-27,24),(-15,29),(15,29),(21,25),
          (44,25),(52,36),(69,36),(82,18),(94,8),(94,-2)]
    end=end.common(profile([V(-134,y,z) for y,z in trim],[0,3,6,5,5,5,6,5,5,6,5,5,4,3,0],12*X))
    for y,z in [(-60,22),(61,27)]:
        end=end.cut(rounded(-134,y-2.9,z-4.1,11,5.8,8.2,2.8,X))
    for y in [-30,30]:
        # Shallow drawn beads on the tall flange.
        end=end.fuse(rounded(-132,y-4,4,2.8,8,18,3.8,X))
        end=end.cut(rounded(-130.8,y-2.8,5.2,5,5.6,15.6,2.7,X))
    # Outboard folded retention flange, segmented at the two shallow notches.
    back=strip([V(-125,y,z) for y,z in [(88,-.6),(93,-.6),(93,16),(82,16)]],251*X,1.2,2.2)
    back=back.common(profile([V(x,76,z) for x,z in [(-126,-3),(-126,4),(-101,19),(99,19),(127,5),(127,-3)]],
                              [0,2,3,3,2,0],22*Y))
    for x in [-48,49]:
        back=back.cut(cyl(x,80,18.4,5,20,Y))
    # Low rim on the other end, relieved at both corners.
    low=strip([V(x,-80,z) for x,z in [(124,-.6),(129,-.6),(129,10.5)]],170*Y,1.2,2.35)
    low=low.common(profile([V(120,y,z) for y,z in [(-82,-2),(-82,2),(-62,11),(75,11),(92,3),(92,-2)]],
                           [0,2,4,4,2,0],15*X))
    # Flat portions trimmed back to the actual bend tangencies.
    deck=deck.cut(box(-131,-81,-3,4.45,173,5)).cut(box(-125,90.8,-3,251,4,5)).cut(box(126.65,-80,-3,6,170,5))
    return deck.multiFuse([end,back,low]).removeSplitter()
if __name__=='__main__':
    panel=verify(tray(),'R16')
    stand=Part.read(str(here.parent/'R15/R15.step')).Solids[0]
    # The bore projection locks X and Y only. Report where the lower support first meets R16.
    stand=moved(stand,V(-85.12,-78.2393,-1.2-stand.optimalBoundingBox(False).ZMax))
    print('aligned volume',panel.common(stand).Volume,flush=True)
    gap=0
    while panel.common(stand).Volume>.001 and gap<16:
        stand.translate(-.25*Z);gap+=.25
    clear(panel,stand,'R15 / R16')
    export('Tray',[('R16',panel,62*Z,steel)],{'vertical_shift_for_clearance_mm':gap,'mounting_hole_xy':[0,-93],'bottom_depth_mm':10})

    export('Battery',[('R15',stand,-30*Z,dark),('R16',panel,58*Z,steel)],
           {'registration':'Approximate bore projection only','gap_mm':panel.distToShape(stand)[0],
            'R15_translation_mm':[-85.12,-78.2393,-1.2-gap-Part.read(str(here.parent/'R15/R15.step')).Solids[0].optimalBoundingBox(False).ZMax]})
