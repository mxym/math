"""Rank-38 terminal six, unaveraged signed harmonic 125/333/335 to 337 identity. Standard library."""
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
        v=tuple(dot(r,c)%7 for r in o)
        if (a,n)==(1,25):
            if (a,n) in keep:res[a,n,v]+=m*harm(g)
            a,n,m=0,16,8*m
        res[a,n,v]+=m*harm(g)
    for k in (0,2):
        if sh is None or dot(B[k],sh)%3==0:
            res[zero]+=2*48*harm([den*x for x in B[k]])
    return res



keep={(0,20),(1,25),(2,26),(3,37)}
pt={s:list(pts(s))for s in shifts};group=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in(-1,1)]
hs=[row(g,s,j,pt[s])for g in group for s in shifts for j in pairs];ks=sorted(set.union(*(set(z)for z in hs)));by={}
for k in ks:by.setdefault(k[:2],[]).append(k)
for g in by[1,27]:
 for rr in hs:rr[0,18,g[2]]+=9*rr[g]


# The skew variable here is the true number at +v minus the true number at -v, for positive charge.
# Neutral numbers do not contribute. The factor two on positive charge in row() is common to the differences.
free=[(1,25),(3,33),(3,35)]
odd=sorted({(a,t,anti(v))for a,t,v in ks if a and v!=(0,0)})
cols=[k for k in odd if k[:2]not in free]+[k for k in odd if k[:2]in free]
pst=[j for j,k in enumerate(cols) if k[:2]in free];assert pst==list(range(24,36))
def entry(rr,k):
 a,t,v=k
 return rr[k]-rr[(a,t,tuple(-x%7 for x in v))]
def echelon(rows):
 bas={}
 for row in rows:
  x=list(map(Fraction,row))
  for i in sorted(bas):
   c=x[i]
   if c:x=[a-c*b for a,b in zip(x,bas[i])]
  i=next((j for j,v in enumerate(x)if v),None)
  if i is not None:
   c=x[i];bas[i]=[a/c for a in x]
 for i in sorted(bas,reverse=True):
  for j in sorted(bas):
   if j>=i:break
   c=bas[j][i]
   if c:bas[j]=[a-c*b for a,b in zip(bas[j],bas[i])]
 return bas
bas=echelon([entry(rr,k)for k in cols]for rr in hs)
assert set(bas)==set(range(24))
# Row blocks in canonical sector order shown by the normalized projective representative.
rows=[]
for i,k in enumerate(cols):
 if k[:2]==(3,37):
  co=[-7*bas[i][j]for j in pst];assert all(x.denominator==1 for x in co);rows.append(tuple(map(int,co)))
expect=[(9,-9,-6,6,25,-25,-1,1,-4,0,-13,13),(-6,-6,9,9,-1,-1,25,25,0,-4,-13,-13),(6,-9,6,9,-1,25,-1,-25,13,13,4,0),(-9,6,9,6,25,-1,-25,-1,-13,13,0,4)]
assert rows==expect
cs=list(zip(*rows));assert [sum(map(abs,c))for c in cs]==[30]*4+[52]*4+[30]*4
assert all(any(v%7 for v in col)for col in cs[4:])
print('PASS: 640 native signed harmonic equations, skew rank 24 on 36 projective coordinates; all four exact 337 equations.')
print('Ordered coefficient blocks 125,333,335:',[k for k in cols if k[:2]in free])
for k,v in zip((k for k in cols if k[:2]==(3,37)),rows):print(k[2],v)

# Integral obstruction to an isolated rare signed residual.  Each residue vector has a
# representative in [-3,3]^4 minimizing its l1 norm; only the mod-7 equations are used.
delta=[]
for j in range(4,12):
 ds=[]
 for n in (1,2):
  admissible=(h for h in product(range(-3,4),repeat=4) if all((sum(x*z for x,z in zip(rr[:4],h))+n*rr[j])%7==0 for rr in rows))
  ds.append(min(sum(map(abs,h))for h in admissible))
 delta.append(ds)
assert delta==[[2,1]]*4+[[2,3]]*4
print('PASS private rare debit: |k|=1 costs at least 2 signed 125s, |k|=2 costs at least 1 (333) or 3 (335).')
