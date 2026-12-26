"""Local seam and lamp checks on the actual saved assembly, right hand."""
from tub_check import *

def audit():
    shell=zipfile.ZipFile(dest/'BodyFit.FCStd')
    @lru_cache(None)
    def get(k):return unpack(shell,k)
    @lru_cache(None)
    def ext(k):return get(k).optimalBoundingBox(False)
    result={}
    for k,near in [('FitU05R','E04R E03R U06R RubberFR'),
                   ('FitU14R','FitE02R FitR13R FitR14R'),
                   ('FitU15R','FitR06R FitR08R FitR12R FitR13R FitR14R FitE02R U16R B05 B06 B10'),
                   ('FitE05','U01 E07R L04R B02 BrowR'),
                   ('FitE08','B13 B16R L19R B06'),
                   ('FitE01R','E03R E07R BrowR L14R L15R L16R L17R B01 B02 B09 RubberFR'),
                   ('FitE02R','E03R L19R L21R B05 B06 B10 B16R U12R'),
                   ('RubberFR','L04R B01 B02 B09 E07R FitU05R'),
                   ('FitR06R','B05 B06 B10'),('FitR13R','B05 B06 B10 L19R FitE08')]:
        for j in near.split():
            if not ext(k).intersect(ext(j)):continue
            common=get(k).common(get(j))
            vol=sum(abs(q.Volume) for q in common.Solids)
            result[k+' '+j]=round(vol,5)
            print(k,j,vol,flush=True)
    (dest/'body-contacts.json').write_text(json.dumps(result,indent=2)+'\n')
    assert max(result.values())<.001
if __name__=='__main__':audit()
