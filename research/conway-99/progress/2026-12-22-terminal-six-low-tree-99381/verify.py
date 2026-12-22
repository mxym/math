#!/usr/bin/env python3
"""Exact five-component certification of the low rank-38 terminal-six band.

Arguments: archived verify.py, its six publicly pinned inputs, then all five
compressed tree files in any order (gzip, or b64 with a .b64 suffix).
No signed physical guard, G014 absence, or extra fifth-edge price is used.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, os, hashlib, gzip, json, base64
if len(sys.argv)!=13:raise SystemExit(__doc__)
old=Path(sys.argv[1]);args=list(sys.argv[2:8]);paths=list(sys.argv[8:])
assert [hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in args]==["b2e4450fafadbd030fc5f12a4ad6581c8dce5477204debb9063411145fbe81fb","106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5","856da97080625450b5e42004aaa0274925650f7255bf6fa7ef4c3d4a7189cd56","8d80db8b0a54b52baff2af51336daddfa031c2bc245816ff9df95e622469124f","070570ebf90fe5f286314d7da379a1eaea9bb06a7f89f37474a85a165ce10965","b0db359e300497286c9702abb63552b0a916713ed4a754d4f0710a590e3d457a"]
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
def make_package(q,fix,low,high):
    eq,iq,opt,O,ex=g['build_case'](0,0,q)
    ms=[V((F(0),)*143+tuple(F(i==j)for j in range(13)))for i in range(11)]
    deduct=ms[4]+2*ms[6]+sum(((max(0,6-2*b)-u)*m for (b,_,u),m in zip(profiles,ms)),0*O)
    iq['rho.double-full.iso']=iq['rho.with-m4.iso']-deduct
    iq['rho.double-full.good']=iq['rho.with-m4.good']-2*deduct
    extra=ms[2]+3*ms[5]
    iq['rho.double-full-m5.iso']=iq['rho.double-full.iso']-2*ms[5]
    iq['rho.double-full-m5.good']=iq['rho.double-full.good']-4*ms[5]
    iq['rho.full-private-sharp.iso']=iq['rho.double-full.iso']-extra
    iq['rho.full-private-sharp.good']=iq['rho.double-full.good']-2*extra
    for n,rs in g['sources'].items():
        for i,r in enumerate(rs):
            for ty,dst in [('i',iq),('e',eq)]:
                for j,(tag,row,w)in enumerate(r[ty]):
                    if row and tag[0] in ('cone','color') and ((ty=='i' and F(w)>0)or(ty=='e'and tag[0]=='color')):
                        dst[f'{n}:{i}:{ty}:{j}']=ex(g['sparse'](row))
    B=opt['minB']
    iq['B.floor']=B-low*O
    iq['B.ceil']=high*O-B
    v=g['v'];lift=g['lift'];I=ex(g['I']);R=ex(g['R']);S=ex(g['Sg'])
    P,D,GG,X,Y,W,K=(ex(g[k])for k in ('P','D','G','X339','Y','W','K236'))
    eq['actual G fixed']=GG-fix*O
    eq.pop('_o',None)
    N=7*S-2*R+4*(P+GG)+2*X
    wf={'B':B,'i':F(1,2)*I,'r':F(1,2)*R,'Spar':F(1,2)*(S-(q%2)*O),'J0':ex(g['J0']),'P':P,'D':D,'G':GG,'X':X,'Y':Y,'W':W,'K':K,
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
    wf['C339']=ex(lift(v['C339']))
    wf['G014half']=F(1,2)*ex(lift(v['G014']))
    wf['G016half']=F(1,2)*ex(lift(v['G016']))
    wf['G020half']=F(1,2)*ex(lift(v['G020']))
    wf['G125raw']=ex(lift(v['G125']))
    wf['G127raw']=ex(lift(v['G127']))
    wf['G226raw']=ex(lift(v['G226']))
    wf['C137int']=ex(g['C137'])
    wf['C236raw']=ex(g['S0'])+693*O
    wf['parp']=F(1,2)*(wf['G123']-O-wf['B'])
    wf['modc']=F(1,3)*(wf['C137int']-2*O-2*wf['B']-wf['parp'])
    wf['modK']=F(1,4)*(wf['G222']-2*O-3*wf['parp']-wf['modc'])
    wf['modG333']=F(1,7)*(wf['G333']-6*wf['parp'])
    wf['modG335']=F(1,7)*(wf['G335']-5*wf['B'])
    wf['modS']=F(1,12)*(wf['C236raw']-7*wf['B']-7*wf['parp']-2*wf['modK']-5*wf['modG333']-5*wf['modG335'])
    wf['modJ']=F(1,1217940)*(wf['C339']-1023444*O-115683*wf['B']-356101*wf['parp']-486430*wf['modc']-283416*wf['modK']-740029*wf['modG333']-575223*wf['modG335']-215262*wf['i']-827490*wf['modS'])
    wf['short33']=wf['modG333']-O-wf['B']
    wf['L16']=F(1,49)*(wf['G016half']-48*O-16*wf['B']-8*wf['G123']-21*wf['G222']-5*wf['G335'])
    wf['L20']=F(1,49)*(wf['G020half']-28*O+12*wf['B']-21*wf['G123']-4*wf['G335'])
    wf['L125']=F(1,343)*(wf['G125raw']+361*O+296*wf['B']-102*wf['G123']-119*wf['G222']-17*wf['G333']-6*wf['G335']-6*wf['G016half']-wf['G020half'])
    wf['L127']=F(1,98)*(wf['G127raw']-49*O-17*wf['B']-7*wf['G123']-63*wf['G222']-42*wf['short33']-14*wf['modG335']-49*wf['L20']-49*wf['L125'])
    wf['L226']=F(1,22819104)*(wf['G226raw']-6442568*O-5637282*wf['B']-11330159*wf['G123']-18931885*wf['C137int']-6259638*wf['G222']-12604137*wf['short33']-18876648*wf['modG335']-20478864*wf['L16']-16542988*wf['L20']-9275896*wf['L125']-15167754*wf['L127'])
    shell0=g['get'](0,0,22)
    wf['G022half']=F(1,2)*ex(lift(sum((a*v[k]for a,k in zip(shell0,g['S']['basis'])),0*v['_o'])))
    wf['C14half']=wf['G014half']
    wf['PP']=F(1,28)*(wf['G222']-2*O-3*wf['parp']-21*wf['modc']-16*wf['C14half'])
    wf['PU']=F(1,49)*(wf['G333']-35*O-35*wf['B']-41*wf['parp']-35*wf['modc']-7*wf['PP'])
    wf['PV']=F(1,98)*(wf['G335']-84*O-82*wf['B']-28*wf['parp']-14*wf['modc']-35*wf['C14half']-21*wf['PP'])
    wf['PI']=F(1,31)*(wf['i']-19*O-25*wf['B']-14*wf['parp']-16*wf['modc']-17*wf['C14half']-9*wf['PP']-30*wf['PU']-30*wf['PV'])
    wf['PL']=F(1,49)*(wf['G016half']-28*O-42*wf['B']-23*wf['parp']-21*wf['modc']-21*wf['C14half']-7*wf['PP'])
    eq['native014.zero']=ex(lift(v['C014']))
    wf.update({'m'+str(j):m for j,m in enumerate(ms)})
    return O,iq,wf,projections(eq,O)
expected={
    (1,99361,99380,0):'cee1691766154ddb118425adefff1df59f0c177c141f050fd00f4bbd94f103a3',
    (1,99361,99380,1):'68cd9fdd1105c18744369be3ab9cfc95da5f7c278dece780e4e74216527ed3d5',
    (2,99361,99384,0):'35e2f82a8cee696c011b670f511524dadff0383e79a2289382546fb4a5039aea',
    (2,99361,99384,1):'2d6dcee584c086fea928f4e78f97b517224852d1ece07e3ac9c04181d7e7fe01',
    (2,99361,99384,2):'9b6806833d052135064db34079f4bae5912dae57d593aa1be3161222cfb20784',
}
seen=set()
for path in paths:
    b=Path(path).read_bytes()
    if path.endswith('.b64'):b=base64.b64decode(b)
    pkg=json.loads(gzip.decompress(b))
    q=pkg['q'];low,high=pkg['range']
    assert type(q) is int and q in (1,2)
    assert type(low) is int and type(high) is int and 99361<=low<=high<=100202
    assert pkg['fix'] in [['G='+str(j)]for j in range(q+1)]
    fix=int(pkg['fix'][0][-1]);key=(q,low,high,fix);assert key not in seen;seen.add(key)
    assert key in expected and hashlib.sha256(b).hexdigest()==expected[key]
    assert pkg.get('format')=='support-only'
    O,iq,wf,project=make_package(q,fix,low,high)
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
        z=tree[0];assert type(z)is int and z in (0,1,2);counts[z]+=1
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
    print('Q=',q,'G=',fix,'band=',[low,high],'sha256',hashlib.sha256(b).hexdigest(),'Farkas, splits, intervals:',counts,'PASS')
assert seen==set(expected)
print('All five declared T=E=0 components passed.')
