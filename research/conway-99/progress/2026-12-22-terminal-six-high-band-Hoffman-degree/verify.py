#!/usr/bin/env python3
"""Replay two exact G022/G222 tradeoffs across the whole high Q=1,T=E=0 band.

Arguments: 3d9c83e verify.py, its six original public inputs, and tradeoffs.json.
The previous ceiling B<=100260 and high-band G014=0 are separate dependencies.
FLINT is optional; exact Fraction RREF is the fallback.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, os, hashlib, gzip, json, base64
if len(sys.argv)!=9:raise SystemExit(__doc__)
old=Path(sys.argv[1]);args=list(sys.argv[2:8]);paths=list(sys.argv[8:])
source=old.read_bytes()
assert hashlib.sha256(source).hexdigest()=='59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35'
sys.argv=[str(old),*args];g={"__file__":str(old)}
exec(compile(source.decode().split("\nhashes=")[0],str(old),'exec'),g)
V=g['Vec']
def rat(x):return F(str(x))
def projections(eq,O):
    try:
        if os.environ.get('CONWAY_PURE_PYTHON')=='1':raise ImportError
        from flint import fmpq_mat, fmpq
        E,rk=fmpq_mat([list(map(str,r))for r in eq.values()]).rref()
        rows=E.tolist();num=fmpq
    except ImportError:
        rows=[list(map(rat,r))for r in eq.values()];rk=0;num=rat
        for j in range(len(O)):
            b=next((i for i in range(rk,len(rows))if rows[i][j]),None)
            if b is None:continue
            rows[b],rows[rk]=rows[rk],rows[b]
            a=rows[rk][j];rows[rk]=[x/a for x in rows[rk]]
            for i in range(len(rows)):
                if i!=rk and rows[i][j]:
                    a=rows[i][j];rows[i]=[x-a*y for x,y in zip(rows[i],rows[rk])]
            rk+=1
    picks=[next(j for j,t in enumerate(rows[i])if t)for i in range(rk)]
    free=[j for j in range(len(O))if j not in picks]
    basis=[tuple(rows[i][j]for j in free)for i in range(rk)]
    def project(x):
        z=[num(str(x[j]))for j in free]
        for i,j in enumerate(picks):
            if x[j]:
                r=num(str(x[j]));z=[a-r*b for a,b in zip(z,basis[i])]
        return tuple(z)
    return project
profiles=((0,6,6),(1,4,2),(2,3,0),(2,2,2),(2,2,0),(3,3,0),(3,1,0),(4,1,0),(4,0,0),(5,0,0),(6,0,0))
def make_package():
    eq,iq,opt,O,ex=g['build_case'](0,0,1)
    ms=[V((F(0),)*143+tuple(F(i==j)for j in range(13)))for i in range(11)]
    deduct=ms[4]+2*ms[6]+sum(((max(0,6-2*b)-u)*m for (b,_,u),m in zip(profiles,ms)),0*O)
    iq['rho.double-full.iso']=iq['rho.with-m4.iso']-deduct
    iq['rho.double-full.good']=iq['rho.with-m4.good']-2*deduct
    for n,rs in g['sources'].items():
        for i,r in enumerate(rs):
            for ty,dst in [('i',iq),('e',eq)]:
                for j,(tag,row,w)in enumerate(r[ty]):
                    if row and tag[0] in ('cone','color') and ((ty=='i' and F(w)>0)or(ty=='e'and tag[0]=='color')):
                        dst[f'{n}:{i}:{ty}:{j}']=ex(g['sparse'](row))
    B=opt['minB']
    iq['B.floor']=B-100229*O
    iq['B.ceil']=100260*O-B
    v=g['v'];lift=g['lift'];I=ex(g['I']);R=ex(g['R']);S=ex(g['Sg'])
    P,D,GG,X,Y,W,K=(ex(g[k])for k in ('P','D','G','X339','Y','W','K236'))
    eq['actual G014=0']=ex(lift(v['G014']))
    eq.pop('_o',None)
    G022=ex(lift(g['addall']((a*v[k]for a,k in zip(g['get'](0,0,22),g['S']['basis'])),v['_o'])))
    G222=ex(lift(v['G222']))
    return O,iq,G022,G222,projections(eq,O)
proof=json.loads(Path(paths[0]).read_text())
O,iq,G022,G222,proj=make_package()
one=proj(O)
expected={
3:F('3881524415869211624679589/2294620325239573123491775'),
4:F('8638809432214669555426525/91784813009582924939671')}
seen=set()
for item in proof:
    k=item['k']
    rhs=F(item['rhs'])
    assert k in expected and k not in seen and rhs==expected[k] and rhs>0
    seen.add(k)
    target=proj(k*G222-G022-rhs*O)
    cols=[]
    w=[]
    names=set()
    for name,p in item['rows']:
        assert name not in names
        names.add(name)
        p=F(p)
        assert p>0
        cols.append(proj(iq[name]))
        w.append(p)
    assert len(cols)==49
    assert all(sum(a*F(str(x))for a,x in zip(w,col))==F(str(z))for col,z in zip(zip(*cols),target))
    print('G022 -',k,'G222 <=',-rhs,len(cols),'terms: PASS')
assert seen==set(expected)
print('At least one actual 22-coclique has at most two distance-eleven neighbors throughout the high band.')
