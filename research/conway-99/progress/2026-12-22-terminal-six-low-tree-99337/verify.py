#!/usr/bin/env python3
"""Independently replay Q1/T0 low-band integer interval trees.

Arguments: 3d9c83e verify.py, its six original public inputs, and one tree for each
of G=0 and G=1 (JSON gzip or base64-encoded JSON gzip).
This verifier assumes the already-certified lower bound B>=99321; to test B<=99336 it uses the
separate low-band shell certificate G014=0. It checks every remaining interval,
integer split and rational Farkas leaf. Flint is optional.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, os, hashlib, gzip, json, base64
if len(sys.argv)<10:raise SystemExit(__doc__)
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
def make_package(fix):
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
    iq['B.floor']=B-99321*O
    iq['B.ceil']=99336*O-B
    v=g['v'];lift=g['lift'];I=ex(g['I']);R=ex(g['R']);S=ex(g['Sg'])
    P,D,GG,X,Y,W,K=(ex(g[k])for k in ('P','D','G','X339','Y','W','K236'))
    eq['actual G014=0']=ex(lift(v['G014']))
    eq['actual G fixed']=GG-fix*O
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
    wf['C137mod6']=F(1,6)*(wf['G123']-3*O-3*wf['B']-2*wf['C137int'])
    wf['BparPhase']=F(1,2)*(wf['B']+wf['G123']-O)
    wf['Whalf']=F(1,2)*wf['W']
    shell0=g['get'](0,0,22)
    wf['G022half']=F(1,2)*ex(lift(sum((a*v[k]for a,k in zip(shell0,g['S']['basis'])),0*v['_o'])))
    wf.update({'m'+str(j):m for j,m in enumerate(ms)})
    return O,iq,wf,projections(eq,O)
seen=set()
for path in paths:
    b=Path(path).read_bytes()
    if path.endswith('.b64'):b=base64.b64decode(b)
    pkg=json.loads(gzip.decompress(b))
    assert (pkg['range'],pkg['q'])==([99321,99336],1)
    assert hashlib.sha256(b).hexdigest() in ('3dc40dff784a9035bc6926b95642b61043cd7e218552adf8634db1fdc9151745','62648717a692a5786f07d8e3d4b1157027f6741fab285a2dd80dd8b47f35f717')
    assert pkg['fix'] in [['G=0','G014=0'],['G=1','G014=0']]
    fix=int(pkg['fix'][0][-1]);assert fix not in seen;seen.add(fix)
    O,iq,wf,project=make_package(fix)
    one=project(O);zero=tuple(0*t for t in one)
    form={k:project(v)for k,v in wf.items()}
    names=pkg['keys'];assert len(set(names))==len(names)
    base={n:project(iq[n])for n in names if not n.startswith('@')}
    counts=[0,0,0];used_forms=set()
    def add(X,Y,c):
        w=type(X[0])(str(c))
        return tuple(x+w*y for x,y in zip(X,Y))
    def rawbranch(t):
        k,n,sg=t
        return tuple(sg*(x-n*y)for x,y in zip(form[k],one))
    def row_named(j,trail):
        assert 0<=j<len(names)
        k=names[j]
        if k.startswith('@'):
            idx=int(k[1:]);assert 0<=idx<len(trail)
            return rawbranch(trail[idx])
        return base[k]
    memo={}
    def cert(data,target,trail):
        if pkg.get("format")=="support-only":
            assert data==sorted(set(data))
            sl=[row_named(i,trail)for i in data]
            if not sl:
                assert not any(target)
                return
            if data and not any(names[i].startswith('@')for i in data):
                key=(tuple(data),tuple(map(str,target)))
                if key in memo:return
                if len(memo)<10000:memo[key]=True
            F0=len(target);n=len(sl)
            try:
                if os.environ.get('CONWAY_PURE_PYTHON')=='1':raise ImportError
                from flint import fmpq_mat
                M,rk=fmpq_mat([[str(t)for t in (*row,c)]for row,c in zip(zip(*sl),target)]).rref()
                assert rk==n and all(not M[i,n]for i in range(n,F0))
                w=[M[i,n]for i in range(n)]
            except ImportError:
                rr=[[rat(t)for t in (*row,c)]for row,c in zip(zip(*sl),target)]
                rk=0
                for j in range(n):
                    h=next((i for i in range(rk,F0)if rr[i][j]),None)
                    assert h is not None
                    rr[h],rr[rk]=rr[rk],rr[h]
                    a=rr[rk][j];rr[rk]=[x/a for x in rr[rk]]
                    for i in range(F0):
                        if i!=rk and rr[i][j]:
                            a=rr[i][j];rr[i]=[x-a*y for x,y in zip(rr[i],rr[rk])]
                    rk+=1
                assert all(not rr[i][n]for i in range(n,F0))
                w=[rr[i][n]for i in range(n)]
            assert all(u>0 for u in w)
            # Stability check: the exact unique solution really solves every original coefficient.
            assert all(sum(k*r[i]for k,r in zip(w,sl))==target[i]for i in range(F0))
            return
        den=int(data[0]);assert den>0
        x=zero;indices=set()
        for j,w in data[1]:
            assert 0<=j<len(names)and j not in indices
            indices.add(j);u=int(w);assert u>0
            k=names[j]
            if k.startswith('@'):
                idx=int(k[1:]);assert 0<=idx<len(trail)
                r=rawbranch(trail[idx])
            else:r=base[k]
            x=add(x,r,u)
        assert x==tuple(den*y for y in target)
    def walk(tree,trail=()):
        z=tree[0];assert z in (0,1,2);counts[z]+=1
        if z:used_forms.add(tree[1])
        if z==0:
            assert len(tree)==2;cert(tree[1],tuple(-x for x in one),trail)
        elif z==1:
            assert len(tree)==5
            _,k,n,l,r=tree
            assert type(n)is int and k in form
            walk(l,trail+((k,n,-1),));walk(r,trail+((k,n+1,1),))
        else:
            assert len(tree)==9
            _,k,a,b,ls,lc,us,uc,children=tree
            lo,hi=F(ls),-F(us)
            assert type(a)is int and type(b)is int and a==-((-lo.numerator)//lo.denominator) and b==hi.numerator//hi.denominator
            cert(lc,add(form[k],one,-lo),trail)
            cert(uc,add(tuple(-x for x in form[k]),one,hi),trail)
            assert len(children)==max(0,b-a+1)
            for n,child in zip(range(a,b+1),children):
                walk(child,trail+((k,n,-1),(k,n,1)))
    walk(pkg['tree'])
    print('used integer forms:',sorted(used_forms))
    print('G=',fix,'sha256',hashlib.sha256(b).hexdigest(),'Farkas, splits, intervals:',counts,'PASS')
assert seen=={0,1}
print('Q1/T=E=0: interval [99321, 99336] excluded, subject to the separate low-band G014=0 proof.')
