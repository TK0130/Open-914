"""Repeat all eight arcs with the 914 guide set and full tube passages."""
from box_fit import *
import box_sweep,box_witness

def original(key):
    return key.replace('PortHead','FormHead').replace('PortGuide','Guide')

def hardware():
    return read_set(dest/'PortHeads.FCStd')

def cycle_audit():
    ref=kit()
    model,items=inputs()
    for k,q in hardware().items():
        ref[original(k)]=q
    for k,q in ref.items():
        old=earlier(k)
        items[old]=q
        if old in model:model[old]=q
    validate(model,items,'port-check.json')
    box_sweep.audit(ref,'port')
    box_witness.inspect(ref,'port')

if __name__=='__main__':cycle_audit()
