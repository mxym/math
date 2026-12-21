"""Exclusion of the 016,018,020,127,226,230 face at graph rank 40. Python 3.10+, standard library."""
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
                if (a,n) in ((0,24),(0,26),(1,21),(2,28),(3,37)): continue
                c=tuple((g[i]+5*g[i+1])*pow(den,-1,7)%7 for i in (0,2))
                yield a,n,g,c,(2 if a else 1)

def row(o,sh,ij,points):
    i,j=ij; res=Counter(); den=1 if sh is None else 3
    def harm(g):return 2*g[i]*g[j]-B[i][j]*g[0]**2
    for a,n,g,c,m in points:
        v=anti(tuple(dot(r,c)%7 for r in o))
        if (a,n)==(1,25): a,n,m=0,16,8*m
        res[a,n,v]+=m*harm(g)
    for k in (0,2):
        if sh is None or dot(B[k],sh)%3==0:
            res[zero]+=2*48*harm([den*x for x in B[k]])
    return res


# Use residual unknown for the positive-charge raw127 sector after subtracting
# its nine translates per neutral 018 vector. All variables are nonnegative.
def angular():
    group=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2)
            if (i*i+j*j)%7==1 for t in (-1,1)]
    assert len(set(group))==16
    pt={s:list(pts(s)) for s in shifts}
    rows=[];keys=set()
    for g in group:
        for sh in shifts:
            for ab in pairs:
                r=row(g,sh,ab,pt[sh])
                for (a,n,c),v in r.copy().items():
                    if (a,n)==(1,27): r[0,18,c]+=9*v
                keys.update(r); rows.append(r)
    sv=sorted(k for k in keys if k[:2]==(0,16))
    assert [z[2] for z in sv]==[(1,3),(1,4),(3,1),(3,6)]
    t=(0,16,(1,3)); partner=(0,16,(3,6))
    assert dot(t[2],partner[2])%7==0
    # After a change of coordinates under the dihedral group, the two
    # potentially used sectors are precisely {t, partner}; show both end bounds
    # cover every choice of a designated t and its perpendicular partner.
    assert {anti(tuple(x%7 for x in times(g,t[2]))) for g in group}=={z[2] for z in sv}
    for k in sv:
        if k not in (t,partner):rows.append({k:1})
    # Exact forward row echelon basis, independent of solver or preselection.
    B={}
    def red(r,add=False):
        r={k:Fraction(v) for k,v in r.items() if v}
        while r:
            p=min(r);u=r[p]
            if p not in B:
                if add:B[p]={k:w/u for k,w in r.items()}
                break
            for k,w in B[p].items():
                x=r.get(k,0)-u*w
                if x:r[k]=x
                else:r.pop(k,None)
        return r
    for r in rows:red(r,True)
    a=(0,14,(0,0));b=(1,23,(0,0))
    # each tuple is (coefficient, nonnegative variable or physical input).
    lo=[(w,k)for k,w in [((0, 14, (0, 0)), '378/4115'), ((0, 20, (1, 1)), '1993/28805'), ((0, 20, (1, 6)), '202/5761'), ((0, 20, (3, 0)), '48/4115'), ((0, 22, (1, 2)), '54/4115'), ((0, 22, (1, 5)), '54/4115'), ((2, 26, (2, 3)), '359/4115'), ((2, 26, (3, 2)), '608/4115'), ((2, 26, (3, 5)), '249/4115'), ((2, 32, (2, 5)), '11/4115'), ((3, 33, (2, 1)), '141/4115'), ((3, 33, (2, 6)), '141/4115'), ((3, 35, (1, 0)), '6/4115'), ((3, 35, (2, 2)), '503/5761'), ((3, 35, (2, 5)), '2147/28805'), ((4, 44, (3, 3)), '318/4115'), ((4, 44, (3, 4)), '47/823'), ('literal', '104/823')]]
    hi=[(w,k)for k,w in [((0, 20, (1, 6)), '759/1096'), ((1, 27, (2, 3)), '16653/586360'), ((1, 27, (3, 2)), '37/1096'), ((1, 27, (3, 5)), '1571/293180'), ((1, 29, (0, 3)), '457571/62447340'), ((1, 29, (1, 1)), '681979/62447340'), ((2, 22, (0, 0)), '245/274'), ((2, 26, (2, 4)), '67597747/124894680'), ((2, 26, (3, 2)), '9455461/15611835'), ((2, 26, (3, 5)), '1257/1096'), ((2, 32, (0, 1)), '1842989/15611835'), ((2, 32, (1, 0)), '29301/293180'), ((2, 32, (2, 2)), '4111487/124894680'), ((3, 35, (2, 2)), '19743/293180'), ((3, 35, (2, 5)), '218919/586360'), ((4, 44, (2, 0)), '3166763/20815780'), ((4, 44, (3, 4)), '3062777/20815780'), ('Fcap', '1029/548')]]
    joint=[(w,k)for k,w in [((0, 20, (1, 1)), '714079/9861509'), ((0, 20, (3, 0)), '1314486/9861509'), ((1, 27, (2, 4)), '4297/1408787'), ((1, 27, (3, 2)), '9/1408787'), ((1, 27, (3, 5)), '4306/1408787'), ((2, 26, (2, 3)), '1148/1408787'), ((2, 26, (3, 2)), '494618/1408787'), ((2, 26, (3, 5)), '493470/1408787'), ((2, 32, (2, 5)), '36027/1408787'), ((3, 33, (1, 5)), '86551/1408787'), ((3, 33, (2, 6)), '86551/1408787'), ((3, 35, (0, 1)), '164925/9861509'), ((3, 35, (2, 2)), '277758/1408787'), ((3, 35, (2, 5)), '284055/9861509'), ((4, 44, (2, 0)), '164475/1408787'), ((4, 44, (3, 4)), '141396/1408787'), ('Fcap', '60284/1408787'), ('literal', '202096/1408787')]]
    for sign,v,items in ((1,Fraction("68418/4115"),lo),(-1,Fraction("-115017/1096"),hi),(2,Fraction("15692026/1408787"),joint)):
        diff=Counter({t:sign,zero:-v})
        if sign==2:diff[partner]-=1
        for w,key in items:
            w=Fraction(w);assert w>0
            if key=='literal':diff[b]-=w; diff[zero]+=99*w
            elif key=='Fcap':diff[a]+=w; diff[zero]-=4*w
            else:assert key in keys;diff[key]-=w
        assert red(diff)=={}
    assert 16<Fraction(68418,4115)<17 and 104<Fraction(115017,1096)<105 and Fraction(15692026,1408787)>0
    print(len(rows)-2,'harmonic rows; checked 17 <= m1,m2 <= 104 and 2*m1>m2 in both orientations.')
angular()

# Full four-dimensional native enumeration. No graph or projective automorphisms are factored out.
from itertools import product,combinations
from functools import lru_cache
def dot(a,b):return sum(x*y*c for x,y,c in zip(a,b,(1,1,1,3)))%7
def scale(x,c):return tuple((a*c)%7 for a in x)
def plus(x,y,c):return tuple((a+c*b)%7 for a,b in zip(x,y))
def anti(x):return min(x,scale(x,6))
def project(x):return scale(x,pow(next(y for y in x if y),-1,7))
univ=list(product(range(7),repeat=4));P=sorted({anti(x)for x in univ if dot(x,x)==2});H=sorted({project(x)for x in univ[1:]if dot(x,x)==0});print('sites',len(P),len(H))
def bmask(ss):return sum(1<<i for i in ss)
ok=[bmask([j for j,y in enumerate(P)if dot(x,y) not in (3,4)])for x in P]
globalClauses=[];bundles=[]
for h in H:
 hits={}
 for i,x in enumerate(P):
  if dot(x,h)==0:
   g=min(anti(plus(x,h,c)) for c in range(7));hits.setdefault(g,[]).append(i)
 assert len(hits)==4 and all(len(z)==7 for z in hits.values())
 groups=list(hits);a=groups[0];b=next(z for z in groups if dot(a,z)==0)
 c,d=[z for z in groups if z not in (a,b)];assert dot(c,d)==0
 masks=[bmask(hits[z])for z in [a,b,c,d]]
 bundles.append(masks)
 # Need (A and B) or (C and D), 4 covering clauses
 globalClauses.extend([k|l for k in masks[:2]for l in masks[2:]])


N=len(P);nodes=0;hist={};solutions=set();AM=(1<<N)-1
def dfs(cand,S):
 global nodes
 nodes+=1
 best=None;w=100
 for clause in globalClauses:
  if clause&S:continue
  j=clause&cand;z=j.bit_count()
  if z<w:
   best=j;w=z
   if not z:break
 if best is None:
  al=AM;t=S
  while t:
   b=t&-t;t^=b;al&=ok[b.bit_length()-1]
  # External candidates not excluded by points in S: pairwise mutually compatible.
  assert all(not(al&~ok[i])for i in range(N)if al>>i&1)
  solutions.add(al);return
 while best:
  b=best&-best;best^=b;cand^=b;i=b.bit_length()-1;dfs(cand&ok[i],S|b)
dfs(AM,0)
from collections import Counter
print('FULL',nodes,len(solutions),Counter(x.bit_count()for x in solutions))
assert (len(P),len(H),len(globalClauses))==(175,50,200)
assert nodes==25737 and Counter(q.bit_count()for q in solutions)=={14:100,20:980}
for mask in solutions:
    cards=Counter();single=0
    for B in bundles:
        a,b,c,d=[mask&b for b in B]
        assert (bool(a) and bool(b) and not(c or d)) or (bool(c) and bool(d) and not(a or b))
        for v in (a,b,c,d):
            if v:cards[v.bit_count()]+=1
            if v.bit_count()==1:single|=v
    assert single==mask # Every point is forced, individually, with weight at least 19.
    assert cards==({1:98,7:2} if mask.bit_count()==14 else {1:70,3:30})
    if mask.bit_count()==14:
        assert 7*17>104
    else:
        # Label physical directions by their number of triple buckets.
        L={i:0 for i in range(N) if mask>>i&1}
        flags=[]
        for B in bundles:
            active=[q&mask for q in B if q&mask];flags.append(active)
            for q in active:
                if q.bit_count()==3:
                    for i in L:L[i]+=((q>>i)&1)
        assert Counter(L.values())=={3:10,6:10}
        pairs=Counter(); incidence={i:Counter() for i in L}
        for active in flags:
            grouped=[tuple(i for i in L if q>>i&1)for q in active]
            shape=tuple(sorted(tuple(sorted(L[i] for i in tt))for tt in grouped))
            pairs[shape]+=1
            for tt in grouped:
                for i in tt:incidence[i][tuple(sorted(map(len,grouped))),len(tt)]+=1
        assert pairs=={((3,),(6,)):20,((3,),(3,6,6)):30}
        for i,sig in incidence.items():
            assert sig==({((1,1),1):2,((1,3),1):3,((1,3),3):3}
                          if L[i]==3 else {((1,1),1):2,((1,3),3):6})
        # Summing 2 m_singleton > m_other over the 20 symmetric pairs gives
        # 2 y > x, and over the 30 triple/singletons gives 6 x > 3 x + 6 y.
        # They are incompatible for x=sum of type-3 masses,y=sum of type-6.

print('Each terminal fails. None survives (absolute or ratio obstruction).')
