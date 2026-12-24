"""GA air cooling study. Keep out of the installed car pending registration."""
from assembly import check_fit
from fan import rotor
from shroud import housing
from regulator import controls
from tin import covers
from bench import save_study

if __name__=='__main__':
    rotor()
    housing()
    controls()
    covers()
    save_study('Cooling',.035,check_fit)
