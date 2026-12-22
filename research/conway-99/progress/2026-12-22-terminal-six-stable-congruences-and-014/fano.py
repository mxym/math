#!/usr/bin/env python3
"""Verify the positive-global-014 lower bound on terminal-six Q1/T0."""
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
    iq['FanoG2']=ex(g['lift'](g['v']['G014']))-2*O
    v=g['v'];lift=g['lift'];I=ex(g['I']);R=ex(g['R']);S=ex(g['Sg'])
    P,D,GG,X,Y,W,K=(ex(g[k])for k in ('P','D','G','X339','Y','W','K236'))
    eq.pop('_o',None)
    N=7*S-2*R+4*(P+GG)+2*X
    wf={'B':B,'i':F(1,2)*I,'r':F(1,2)*R,'Spar':F(1,2)*(S-O),'J0':ex(g['J0']),'P':P,'D':D,'G':GG,'X':X,'Y':Y,'W':W,'K':K,
       'NminS':F(1,2)*(N-S),'Delta125half':ex(lift(344*v['U125']))-F(1,2)*344*693*iq['atom772']}
    wf.update({k:ex(lift(v[k]))for k in ('G333','G335','G222','G123')})
    wf['Crel1']=wf['i']-wf['Spar']+wf['J0']
    wf['Crel2']=5*wf['i']-wf['Spar']-wf['J0']-wf['G222']
    wf['Crel3']=2*wf['Spar']+wf['P']-3*wf['D']+wf['X']-wf['NminS']
    wf['C137int']=ex(g['C137'])
    wf['C042half']=F(1,2)*ex(g['C42'])
    shell0=g['get'](0,0,22)
    wf['G022half']=F(1,2)*ex(lift(sum((a*v[k]for a,k in zip(shell0,g['S']['basis'])),0*v['_o'])))
    wf.update({'m'+str(j):m for j,m in enumerate(ms)})
    return O,iq,wf,projections(eq,O)

O,iq,wf,project=make_package()
doc=json.loads(Path(paths[0]).read_bytes())
assert (doc['q'],doc['T'],doc['H'],doc['E'],doc['floor'],doc['premise'])==(1,0,0,0,99337,'G014>=2')
rhs,entries=doc['support'];rhs=F(rhs)
assert rhs==F(122945402810632342059140558348,1237669465114699493207605)
assert 99336<rhs<=99337 and len(entries)==55
comb=0*O;seen=set()
for k,w in entries:
    w=F(w);assert w>0 and k not in seen
    seen.add(k);comb+=w*iq[k]
assert not any(project(wf['B']-rhs*O-comb))
print(f"Q1/T=E=H=0 with G014>=2: B>={rhs}, 55 positive terms, PASS")
