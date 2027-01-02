"""Integer refinement of the physical 678 ledger, coupled to the marked-grid theorem."""
from hashlib import sha256
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("assertions required")
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
src=(Path(sys.argv[2]) if len(sys.argv)>2 else root/'2027-01-02-ordinary-empty-height-678')/'verify.py'
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='fbabd8a4f60a1bbd13151c83f611689f3c51fe3946c4b7e724689cf0e5ac7e24'
sys.argv=[str(src),str(root)]
env={'__file__':str(src)}
stop='core();out=singlecases(cases)'
code=raw.decode()
assert code.count(stop)==1
exec(compile(code.split(stop)[0],str(src),'exec'),env)
cases=env['cases']; ar=env['ar']; up=env['cen']
den=env['den']; base=env['BASE']
assert den==40000000000 and base==2354099
env['core']()
target=1988780

# e=1,n=0.  The source rows and their minimum outgoing values are the old ones.
cf,dd,per,V,A=cases['e1-n0']
assert not dd and cf==576355739400000
cy,cb,cm,cI=-553234005824,-52570548759834,-1426951083704,301867224249
a=min(c-cy*y-cb*b-cm*m-cI*(8*b*m+4*b*(m+y)-44*(b-ex)-m)
      for (m,y,b,ex,w),c in V.items())
low=base+up(cf+98*a+14*cb+16*127*cm,den)
assert low>=target
z0=min(c for (m,y,b,ex,w),c in V.items() if not b)
z1=min(c for (m,y,b,ex,w),c in V.items() if b and not ex)
assert (z0,z1)==(-156457126485280,-156456008785660)
slope=500000000000
pad=min(c-z0-slope*(3*(22-m)+1-y) for (m,y,b,ex,w),c in V.items() if not b)
assert pad==810724620
budget=(target-base)*den-cf-84*z0-14*z1
assert budget==143667008362760
opts={}
for (m,z,l,r,ex),cost in A.items():
    if not ex:
        assert (m,z,l,r)==(22,0,11,11)
    elif cost-z1<budget:
        key=(m,z,l)
        opts[key]=min(opts.get(key,cost-z1),cost-z1)
choices=sorted((c,*k) for k,c in opts.items()
               if not any(k[:2]==j[:2] and j[2]<k[2] and d<=c for j,d in opts.items()))
smallest=choices[0][0]
assert len(choices)==65 and 7*smallest<budget<=8*smallest
hist=[0]*8; best=None
for j in range(1,8):
    rows=[x for x in choices if x[0]+(j-1)*smallest<budget]
    for v in combinations_with_replacement(rows,j):
        cost=sum(x[0] for x in v)
        if cost>=budget: continue
        S=22*(14-j)+sum(x[1] for x in v)
        if S%2: continue
        Z=sum(x[2] for x in v)
        for D in range(128,137):
            B=max(0,D-S//2+up(11*(14-j)+sum(x[3] for x in v),4))
            if sum(min(x[2],B) for x in v)<2*B: continue
            hist[j]+=1
            far=slope*(3*(84*22+S-16*D)+84-S+2*Z)+84*pad
            total=cost+max(far,0)
            assert total>=budget
            if best is None or total<best: best=total
assert hist==[0,0,1,2,0,0,13,6] and best==175015141540160
print('one empty, no singles:',low,hist,best,flush=True)

# e=1, n>=4, no ordinary line with eight singles.
cf,dd,per,V,A=cases['e1-n2']
c={m:v for (t,m),v in per.items() if t=='any'}
assert dd==0 and set(c)==set(range(1,23))
assert env['g']['rate']['e4'][2][6]==env['g']['rate']['d4'][2][6]==60191667
extra=60191667*env['DEN']
u=min(c.values())
bad=min(c[m] for m in range(2,22))-u
far=min(c[m] for m in range(2,21))-u
assert min(bad,far)>0
for n in range(4,8):
    gap=(22*98-21*n)%16
    assert gap not in (0,1)
single=base+up(cf+98*u+min(extra+min(2*bad,far),2*extra),den)
print('one empty, 4+ singles:',single,flush=True)
assert single>=target

# e=2, n>=1, no ordinary line with eight singles. Retain the previous
# price() function exactly and read all its minima at each n.
chunk=code[code.index('def multie('):code.index('def mdp(')]
assert chunk.count(' vals=[]')==1
src2=chunk.split(' vals=[]')[0]+' return price\n'
exec(src2,env)
price=env['multie'](2,ar[2])
assert env['boundary'](12)==8
small=min(price(n,env['boundary'](n)) for n in range(1,98) if n not in (12,13,14))
large=min(price(n,9) for n in (12,13,14))
q=min(c-8760000*(b==1) for m,y,b,c in ar[2])
t=min(c-8760000*(b==1) for m,y,b,c in ar[2] if 2<=m<=21)
assert (q,t)==(-156901200,-135763000)
assert 2*14+6*2<12*4
eight=base+up(94*q+3*t+24*8760000+8*44045200,40000)
print('two empties:',small,large,eight,flush=True)
assert min(small,large,eight)>=target

# Other cases use the existing, already stronger 678 bounds.
prior=(1992406,1991657,1989311,1994415,1992281,1990862,1999729,
       1995272,2000545,2012461,2032657,2066320,1989412,1998956,2033027)
assert min(prior)>target
# K is odd.  The residual grid row had coefficient 882 in the 55-term price.
def lower(f,g,h,n):
    return target+1+292*(comb(f,2)+3*f-h)-18600*f+964*n+882*(830-g)
def maxh(f): return 28 if f==25 else min(comb(f,2),3*f//2)
for g in (828,826):
    rhs=[lower(f,g,maxh(f),0) for f in range(26)]
    res=up(min(rhs),2399),up(min(rhs[:25]),2399)
    assert res==(679,682 if g==828 else 683)
    print('grid cap',g,'numerators',min(rhs),min(rhs[:25]),'bounds',res)
    feasible=[(h,n) for h in range(29) for n in range(53) if lower(25,g,h,n)<=679*2399]
    assert (min(h for h,n in feasible),max(n for h,n in feasible))==((21,2) if g==828 else (28,0))
assert lower(25,828,28,0)==1626869
print('PASS rank 38: K >= 1988781; T + 13 N >= 679 (>= 682 for F <= 24)')
