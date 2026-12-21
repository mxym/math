"""Every maximal extension on the 016/020/125/127/226/337 face contains at least 208 true 125 sources.
Python 3.8+, standard library. No graph symmetry assumed.
"""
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
qq=by[1,25];es={k[2] for k in qq}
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
assert len(es)==4
weights=[["I",1,"24380801/7711172"],["I",2,"3469671/7711172"],["I",269,"1465101/275399"],["I",276,"190080/1927793"],["I",1084,"22827308594570580144/2920808266883022965"],["I",1196,"2853413574321322518/2920808266883022965"],["I",1270,"14230504329192799626/2920808266883022965"],["I",1271,"67272280792362956211/5841616533766045930"],["I",1272,"4901528143991386281/2336646613506418372"],["I",1546,"1887138/1927793"],["I",1547,"3050784/275399"],["I",1550,"35162424/1927793"],["I",1661,"105588279314010625176/2920808266883022965"],["I",1828,"1052556804/9638965"],["I",1829,"458820792/9638965"],["I",1964,"56471955416507753397/2920808266883022965"],["I",1972,"38230844752409428944/2920808266883022965"],["I",2139,"285120/1927793"],["I",2266,"35640/275399"],["I",2268,"106920/1927793"],["I",2410,"11423468801098119117/2920808266883022965"],["I",2440,"9044838/1927793"],["I",2460,"6522417/1927793"],["I",2461,"3905550/1927793"],["I",2572,"12823992764633790564/2920808266883022965"],["I",2579,"5256320870685199128/2920808266883022965"],["I",2890,"285120/1927793"],["I",3034,"118800/1927793"],["I",3152,"47520/1927793"],["I",3175,"78408/1927793"],["I",3407,"9108/1927793"],["I",3521,"249365744356797101/23366466135064183720"],["I",3577,"8019/1927793"],["E",6,"113507943/9500163904"],["E",7,"-20406143203/95001639040"],["E",351,"53185843/15545722752"],["E",176,"8810372731/855014751360"],["E",16,"-267498913/77728613760"],["E",34,"610809811/81429976320"],["E",391,"988274797/15545722752"],["E",652,"-59534747/7711172"],["E",174,"-48421661/2590953792"],["E",651,"2154629/7711172"],["E",649,"-5858991/3855586"],["E",648,"53410801/7711172"],["E",14,"13267715/1110408768"],["E",650,"11113086/1927793"],["E",640,"-2135194771/3855586"],["E",647,"85465281/3855586"],["E",73,"-3389163809/61072482240"],["E",641,"-14175059/1927793"],["E",642,"-9865801/3855586"],["E",643,"-2154629/7711172"],["E",644,"-21281335/7711172"],["E",645,"-47211869/7711172"],["E",646,"1549733/3855586"],["E",256,"-1999576891/213753687840"],["E",254,"13267715/1110408768"],["E",319,"2154629/1110408768"],["E",353,"-402904981/15268120560"],["E",32,"-44016704299/855014751360"],["E",399,"-427841291/855014751360"],["E",294,"13267715/1110408768"],["E",72,"-2817859703/122144964480"],["E",31,"-113512951/971607672"],["E",39,"2154629/1110408768"],["E",199,"-1358411053/244289928960"],["E",352,"4392086117/213753687840"],["E",314,"695635207/285004917120"],["E",275,"-4469865199/38864306880"],["E",272,"104781643/3817030140"],["E",69,"59534747/1943215344"]]
z=Counter()
for ty,n,f in weights:
 f=Fraction(f);assert ty in ('I','E') and (ty!='I' or f>0)
 rows=I if ty=='I' else E;assert 0<=n<len(rows)
 for k,v in rows[n].items():z[k]+=f*v
t=-z.pop('const');assert t==104
for k in set(A)|set(z):
 rhs=int(k[:2]==(1,25));assert z[k]<=rhs and (k[0]!='st' or z[k]==rhs)
print('PASS: all fixed-H, all four 125 sectors; 72-term bound sum X_125 >=104, actual 8 U125 >=208.')
