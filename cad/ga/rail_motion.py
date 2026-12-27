"""Run existing checks on the replacement B-reps without mixing the two studies."""
from rail_fit import stack
import link_check,link_sweep,link_service,sys

def trial():
    base,fresh=stack()
    for key,part in fresh.items():
        alias=key.replace('RailArm','LinkArm').replace('RailHead','SlopeHead').replace('Rail','Form')
        assert alias not in base
        base[alias]=part
    return base

if __name__=='__main__':
    base=trial()
    if 'sweep' in sys.argv:link_sweep.inspect(base,'rail-sweep.json')
    elif 'service' in sys.argv:link_service.examine(base,'rail-service.json')
    else:link_check.inspect(base,'rail-check.json')
