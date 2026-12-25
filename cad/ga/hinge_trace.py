"""Opposite-side estimates for the hinge throat. The images are oblique."""
from hood_detail import hinges, save_study, check_fit

# Slot centres, pivot and upper throat bottom in supplier photo pixels.
photos=[((363,132),(526,134),(155,167),(244,251)),
        ((106,144),(289,144),(477,170),(409,263))]
if __name__=='__main__':
    for a,b,p,t in photos:
        print('Projected depth below pivot (mm)',(t[1]-p[1])*83/(b[0]-a[0]),flush=True)
    hinges(retrace=True)
    save_study('HingeTrace',.04,check_fit)
