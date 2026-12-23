"""Side-view picks in image pixels, before CAD interpolation."""
import numpy as np
# Manual trace in a 1450 px copy of a 2560 px photo. Crop starts 505 px down the original.
# Hub axes, top contours and arch break points are stored independently of CAD topology.
FRONT=np.array([(1284,324),(1283,296),(1277,270),(1264,247),(1246,231),(1224,222),
                 (1197,217),(1167,215.5),(1134,216.8),(1109,221.6),(1088,232),
                 (1072,248),(1060,267),(1048,298),(1038,329)],float)
REAR=np.array([(420,327),(415,305),(407,281),(396,262),(380,248),(358,238),(332,233),
               (298,230),(266,229.5),(237,231),(212,235),(192,244),(178,259),(169,277),(164,299),(163,318)],float)
def rectify(uv):
    x=1165.-uv[:,0]
    return np.c_[x*(2450./876)-510,160+(329.-x*4/876-uv[:,1])*(2450./876)]

# Independent photo, 1000 x 667, in the opposite direction. Tilt estimated at the hubs.
OTHER_FRONT=np.array([(108,417),(110,396),(114,382),(120,371),(130,360),(142,353),(155,350),(170,348),
                     (188,347),(204,347),(220,349),(230,352),(240,358),(250,367),(258,379),(265,395),(273,419)],float)
OTHER_REAR=np.array([(686,409),(688,394),(692,381),(698,368),(709,356),(722,349),(736,346),(752,344),
                     (770,343),(790,343),(808,344),(822,347),(835,353),(846,363),(854,379),(859,399)],float)
def other(uv):
    t=(uv[:,0]-190)/584
    return np.c_[-510+2450*t,160+(412-6*t-uv[:,1])*(2450./584)]

