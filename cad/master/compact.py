"""Share identical direction and point definitions in the Open CASCADE STEP export.

Preserve the coordinates verbatim. Do not merge vertices, edges, surfaces,
product occurrences or placements. Keep quoted strings and comments intact.
"""
import re
from pathlib import Path
leaf=re.compile(rb"^#(\d+) = ((?:DIRECTION|CARTESIAN_POINT)\('',\([0-9+.,E\s-]+\)\);)\n",re.M)
token=re.compile(rb"'(?:''|[^'])*'|/\*.*?\*/|#(\d+)\b",re.S)
def compact(path):
    raw=path.read_bytes()
    known={};aliases={}
    def share(m):
        key=m[1];body=m[2]
        first=known.setdefault(body,key)
        if first==key:return m[0]
        aliases[key]=b'#'+first
        return b''
    slim=leaf.sub(share,raw)
    del known
    def lookup(m):
        return aliases.get(m[1],m[0])
    out=token.sub(lookup,slim)
    assert out.count(b" = PRODUCT(")==raw.count(b" = PRODUCT(")
    print('Shared',len(aliases),'identical STEP definitions.',len(raw),'to',len(out),'bytes',flush=True)
    path.write_bytes(out)
if __name__=='__main__':
    import gzip
    folder=Path(__file__).resolve().parent
    dest=folder.parents[1]/'build'/'compact-test.step'
    dest.write_bytes(gzip.decompress((folder/'Open914.step.gz').read_bytes()))
    compact(dest)
