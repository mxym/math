#!/usr/bin/env python3
"""Replay the unconditional T=E=0 upper endpoints for Q in {0,2,3,4}; Python standard library.

Arguments: 3d9c83e verify.py, its six original files, then one or more .json.gz or .json.gz.b64 records.
"""
import sys, json, gzip, hashlib, base64
from pathlib import Path
from fractions import Fraction as F
if len(sys.argv)<9:
    raise SystemExit(__doc__)
old=Path(sys.argv[1])
raw=old.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35'
files=sys.argv[2:8]; records=sys.argv[8:]
sys.argv=[str(old),*files]
g={'__file__':str(old)}
exec(compile(raw.decode().split("\nhashes=")[0],str(old),'exec'),g)
def chart(q):
    eq,iq,opt,O,ex=g['build_case'](0,0,q)
    Vec=g['Vec']
    ms=[Vec((F(0),)*143+tuple(F(i==j)for j in range(13)))for i in range(11)]
    p=((0,6,6),(1,4,2),(2,3,0),(2,2,2),(2,2,0),(3,3,0),(3,1,0),(4,1,0),(4,0,0),(5,0,0),(6,0,0))
    add=ms[4]+2*ms[6]+sum(((max(0,6-2*b)-u)*m for (b,_,u),m in zip(p,ms)),0*O)
    iq['rho.double-full.iso']=iq['rho.with-m4.iso']-add
    iq['rho.double-full.good']=iq['rho.with-m4.good']-2*add
    for n,rs in g['sources'].items():
        for i,data in enumerate(rs):
            for tp,dst in (('i',iq),('e',eq)):
                for j,(tag,row,w)in enumerate(data[tp]):
                    if row and tag[0] in ('cone','color') and ((tp=='i' and F(w)>0)or(tp=='e'and tag[0]=='color')):
                        dst[f'{n}:{i}:{tp}:{j}']=ex(g['sparse'](row))
    return eq,iq,opt,O
caps={0:100073,2:100154,3:100025,4:99896}
seen=set()
for name in records:
    x=Path(name).read_bytes()
    if name.endswith('.b64'):x=base64.b64decode(x)
    r=json.loads(gzip.decompress(x))
    q=r['q']
    assert q in caps and q not in seen and (r['var'],r['sense'],r['floor'],r['ceil'],r['mods'])==('B',-1,0,0,[])
    seen.add(q)
    eq,iq,opt,O=chart(q)
    assert len({(t,a)for t,a,_ in r['mult']})==len(r['mult'])
    s=0*O;scalar=None
    for t,a,w in r['mult']:
        w=F(w)
        if t=='i':assert w>0;s+=w*iq[a]
        else:
            assert t=='e'
            if a=='_o':scalar=w;s+=w*O
            else:s+=w*eq[a]
    assert scalar==F(r['rhs']) and s==-opt['minB'] and -scalar<caps[q]+1
    print(q,len(r['mult']),-scalar,'=>',caps[q],'PASS')
assert seen==set(caps)
