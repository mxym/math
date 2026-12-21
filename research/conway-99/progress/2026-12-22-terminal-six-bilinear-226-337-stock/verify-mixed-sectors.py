"""Verifier: actual 337 sectors on the rank-38 terminal six-family face. Python standard library."""
from itertools import product, combinations_with_replacement
from collections import Counter
from fractions import Fraction

B = ((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
D = ((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2)) # 7 B^{-1}
shifts = (None,(-2,0,0,0),(-2,1,0,0),(-1,1,-1,1))
pairs = list(combinations_with_replacement(range(4),2))
zero = (0,0,(0,0))

def dot(x,y): return sum(u*v for u,v in zip(x,y))
def times(b,x): return tuple(dot(row,x) for row in b)
def anti(x): return min(tuple(x),tuple((-z)%7 for z in x))

def pts(sh):
    den = 1 if sh is None else 3
    if sh is None: cos = [((0,0,0,0),1)]
    else: cos = [(tuple(j*x%3 for x in times(B,sh)),3) for j in (-1,0,1)]
    for offs,step in cos:
        # conservative bounds from (h,e_i)^2 <= 4 B_ii
        m = 4*den
        for g in product(*[range(-m+(m+o)%step,m+1,step) for o in offs]):
            h = dot(g,times(D,g))
            q = 28*den**2-h
            if q < 0: continue
            for a in ((0,3) if sh is None else (((-dot(sh,g)+4)%9-4),)):
                if a < 0: continue
                n,r = divmod(9*q+11*a*a*den**2,9*den**2)
                if r or n<11*a or (n-11*a)%2 or (a==0 and 0<n<14) or (a==1 and n<=19) or (a,n)==(2,24): continue
                # Implied FULL shell vanishings, not a general unit/full identification.
                if (a,n) in ((0,20),(0,24),(0,26),(1,21),(2,26),(2,28),(2,30),(3,37)) and (a,n) not in keep: continue
                c=tuple((g[i]+5*g[i+1])*pow(den,-1,7)%7 for i in (0,2))
                yield a,n,g,c,(2 if a else 1)

def row(o,sh,ij,points):
    i,j=ij; res=Counter(); den=1 if sh is None else 3
    def harm(g):return 2*g[i]*g[j]-B[i][j]*g[0]**2
    for a,n,g,c,m in points:
        v=anti(tuple(dot(r,c)%7 for r in o))
        if (a,n)==(1,25):
            if (a,n) in keep:res[a,n,v]+=m*harm(g)
            a,n,m=0,16,8*m
        res[a,n,v]+=m*harm(g)
    for k in (0,2):
        if sh is None or dot(B[k],sh)%3==0:
            res[zero]+=2*48*harm([den*x for x in B[k]])
    return res



import sys,json,gzip,hashlib
from pathlib import Path
from math import prod
keep={(0,20),(1,25),(2,26),(3,37)}
pt={s:list(pts(s))for s in shifts};group=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in(-1,1)]
hs=[row(g,s,j,pt[s])for g in group for s in shifts for j in pairs];ks=sorted(set.union(*(set(z)for z in hs)));by={}
for k in ks:by.setdefault(k[:2],[]).append(k)
for g in by[1,27]:
 for rr in hs:rr[0,18,g[2]]+=9*rr[g]
ks16=by[0,16];a=ks16[0][2];b=next(k[2]for k in ks16 if sum(i*j for i,j in zip(a,k[2]))%7==0)
mode=sys.argv[2];assert mode in ('free','only')
qq=by[1,25];es={k[2] for k in qq} if mode=='free' else {a}
A=[k for k in ks if k!=zero and k[:2]!=(0,18) and (k[:2]!=(0,16)or k[2]in (a,b)) and (k[:2]!=(1,25)or k[2]in es)]
z=zero
def fold(row):
 return {k if k!=zero else 'const':v for k,v in row.items() if v and (k==zero or k in A)}
E=[fold(h)for h in hs];I=[fold({zero:4,(0,14,(0,0)):-1}),fold({(1,23,(0,0)):1,zero:-99})]
pack=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(pack).hexdigest()=='f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686';d=json.loads(gzip.decompress(pack)); nv=d['native'];n=len(d['basis']);ie=dict(d['ie'])
def cv(v):return {('st',j):Fraction(a)for j,a in enumerate(v)if Fraction(a)}
for v in ie.values():I.append(cv(v))
r=cv(nv['_o']);r['const']=-1;E.append(r)
for name in ['U018','U024','U026','U121','U228','U230']:E.append(cv(nv[name]))
for name in ['U016','U020','U125','U226','U337','W014','W123','W222','W339']:
 at=divmod(int(name[1:]),100);r=Counter(cv(nv[name]));av=by[at]
 for k in av:
  if k in A:r[k]-=Fraction(1,len(av))
 E.append(r)

# Both perpendicular pairs are equivalent. Genuine 125 is allowed in all four sectors.
def gp(g,w):return anti(tuple(dot(r,w)%7 for r in g))
assert {frozenset((gp(rot,a),gp(rot,b))) for rot in group}=={frozenset((x[2],y[2]))for x in by[0,16]for y in by[0,16]if dot(x[2],y[2])%7==0}
u=(0,2)
S337={t[2] for t in by[3,37]};assert {gp(g,u) for g in group if {gp(g,a),gp(g,b)}=={a,b}}==S337
assert {gp(g,u) for g in group if gp(g,a)==a and gp(g,b)==b}=={v for v in S337 if 3*dot(v,a)%7 in (3,4)}=={(0,2),(3,4)}
assert {(3*dot(v,a))%7 for v in S337} <= {1,3,4,6}
assert len(S337)==4 and [3*dot(v,v)%7 for v in (u,a)]==[5,2]
f=qq[1][2]
def bins(e,j):return frozenset(v for v in S337 if 3*dot(v,e)%7 in {j,7-j})
st=[g for g in group if gp(g,a)==a and gp(g,b)==b]
assert {frozenset(gp(g,v) for v in bins(f,1)) for g in st}=={bins(y,j) for y in {k[2] for k in qq}-{a,b} for j in (1,3)}
assert all({3*dot(v,u)%7 for v in (a,b)}<={3,4} for u in {k[2] for k in qq}-{a,b})
weights={"free":[["I",1,"28/27"],["E",6,"-2029/11088"],["E",7,"-2353/36960"],["E",351,"-121/13608"],["E",176,"33947/1496880"],["E",16,"221/9720"],["E",34,"-16969/1496880"],["E",391,"5/648"],["E",174,"-127/13608"],["E",14,"61/13608"],["E",73,"2663/1496880"],["E",256,"617/1496880"],["E",254,"37/13608"],["E",353,"12913/1496880"],["E",32,"163/17820"],["E",399,"3599/748440"],["E",294,"155/13608"],["E",72,"2111/187110"],["E",31,"-143/3402"],["E",39,"1/36"],["E",199,"16969/1496880"],["E",352,"3403/748440"],["E",314,"17191/748440"],["E",275,"-17/1260"],["E",272,"-4691/249480"],["E",69,"5/324"]],"only":[["I",1,"2546/1781"],["E",6,"-6064211/39182000"],["E",7,"-23280133/109709600"],["E",231,"-1610179/7480200"],["E",296,"3233/69048"],["E",256,"21813061/352638000"],["E",394,"-119605021/2468466000"],["E",31,"51017/897624"],["E",294,"-1301/1602900"],["E",254,"42977/1602900"],["E",273,"57553609/822822000"],["E",176,"30098071/822822000"],["E",54,"-287011/22440600"],["E",35,"-50031697/274274000"],["E",352,"-323384/11867625"],["E",39,"4298543/102852750"],["E",272,"2121151/34284250"],["E",319,"119605021/2468466000"],["E",174,"-6029/3205800"],["E",399,"1/36"],["E",391,"85651/1870050"],["E",112,"-1538491/68568500"],["E",194,"-8649133/617116500"],["E",75,"-7404457/112203000"],["E",189,"5431/149604"],["E",72,"-13141277/205705500"]]}[mode]
z=Counter()
for ty,n,f in weights:
 f=Fraction(f);assert ty in ('I','E') and (ty!='I' or f>0)
 rows=I if ty=='I' else E;assert 0<=n<len(rows)
 for k,v in rows[n].items():z[k]+=f*v
t=-z.pop('const');assert t=={'free':Fraction(826,3),'only':Fraction(972710,1781)}[mode]
for k in set(A)|set(z):
 rhs=int(k[:2]==(3,37) and k[2] in bins(qq[1][2],1));assert z[k]<=rhs and (k[0]!='st' or z[k]==rhs)
print('PASS',mode,len(weights),'nonzero weights; folded sector >=',t,'physical count >=',-((-2*t.numerator)//t.denominator))
