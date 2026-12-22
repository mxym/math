#!/usr/bin/env python3
"""Replay the Q=1,T=E=0 B>=100229 shell bounds; Python standard library.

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
eq,iq,opt,O,ex=g['build_case'](0,0,1)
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
B=opt['minB']
iq['B.floor']=B-100229*O
shell={k:ex(g['lift'](g['v'][k]))for k in ('G014','G123','G222')}
goals={'G014hi':-shell['G014'],'G123hi':-shell['G123'],'G222':shell['G222'],'G222hi':-shell['G222']}
expected={
'G014hi':'-8743640325135076535376497541/4371927353275952743873174925',
'G123hi':'-70575184321466408198725685766/624561050467993249124739275',
'G222':'201596936153211554682270542/2294620325239573123491775',
'G222hi':'-394950754223378344840388524/3534803015847043516957541',
}
for name in records:
    x=Path(name).read_bytes()
    if name.endswith('.b64'):x=base64.b64decode(x)
    r=json.loads(gzip.decompress(x))
    assert (r['q'],r['t'],r['e'],r['Bfloor'])==(1,0,0,100229)
    k=r['name'];assert r['v']==expected[k]
    assert len({(t,a)for t,a,_ in r['mult']})==len(r['mult'])
    s=0*O;scalar=None
    for t,a,w in r['mult']:
        w=F(w)
        if t=='i':assert w>0;s+=w*iq[a]
        else:
            assert t=='e'
            if a=='_o':scalar=w;s+=w*O
            else:s+=w*eq[a]
    assert scalar==F(expected[k])and s==goals[k]
    print(k,len(r['mult']),scalar,'PASS')
assert -F(expected['G014hi'])<2
assert -F(expected['G123hi'])<113 and F(expected['G222'])>87 and -F(expected['G222hi'])<112
