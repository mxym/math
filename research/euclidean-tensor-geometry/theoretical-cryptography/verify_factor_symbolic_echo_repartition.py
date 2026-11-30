"""Exact symbolic Gaussian/radical contraction and mixed terminal guards of the two real echoes."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random

from verify_factor_signed_shear_guards import (
    affine, affine_forms, analysis, apply, census, data_restrict,
    decompose, degree_two_generators, foldone, greed, ix, lin, mul, odd,
    refine, residuals, strata, subst, xorf, xorf_int,
)
from verify_factor_terminal_cubic_blocks import average

def coeffs(F,a,d):
 B,L,C=decompose(F,a,d)
 A=defaultdict(lambda:[0]*d)
 for i in range(d):
  for j in range(i):
   for t in B[i][j]:
    A[t][i]^=1<<j; A[t][j]^=1<<i
 return {t:tuple(M) for t,M in A.items()}

def chart():
 for w,f,a,d,g in residuals():
  v0=65536 if w==9 else 20
  for b in (0,1):
   f0,A,D,G=data_restrict(f,a,d,v0,b),a,d-1,g-1
   _,V,Sh,H,_,_,_,_=analysis(f0,A,D,1)
   if V:f0,A,D,G=foldone(f0,A,D,G,V[0],H[0])
   O=analysis(f0,A,D,1);N=analysis(f0,A,D,2)
   _,vec=degree_two_generators(O[4],N[4],A)
   qs=[N[-1](0,u) for u in vec];guards=greed(O[5])
   for x,T in strata(O[5],guards,A):
    Fs=affine_forms(x,T,0,A)
    for y,R in refine([subst(p,Fs) for p in qs],x,T,Counter()):
     n=len(R)
     f1=subst(f0,affine_forms(y,R,0,A)+[lin(1<<(n+j)) for j in range(D)])
     yield w,b,n,D,G-A+n,f1


def eliminate(F,p,d):
 mask=(1<<p)-1
 step=0
 while d>=2:
  B=coeffs(F,p,d);B0=B.get(0,[0]*d)
  bad=[0]*d
  for t,M in B.items():
   if t:bad=[x|y for x,y in zip(bad,M)]
  cand=[(i,j) for i in range(d) for j in ix(B0[i]&~bad[i]) if i<j]
  if not cand:break
  C=Counter()
  for t in F:
   for i in ix(t>>p):C[i]+=1
  i,j=min(cand,key=lambda ij:(C[ij[0]]*C[ij[1]],ij[0],ij[1]))
  a,b=1<<(p+i),1<<(p+j)
  assert {t&~(a|b) for t in F if t&(a|b)==a|b}=={0}
  L={t^a for t in F if t&a and not t&b}
  R={t^b for t in F if t&b and not t&a}
  q={t for t in F if not t&(a|b)}^mul(L,R)
  def delete(t):
   return (t&mask)|sum(1<<(p+k-(k>i)-(k>j)) for k in ix(t>>p))
  F={delete(t) for t in q};d-=2;step+=1
 return F,d,step

def find_guards(P,n,d):
 V=[q for q in P if q.bit_count()>2]
 def width(S):return sum(max(0,(q&~S).bit_count()-2) for q in V)
 def shrink(S):
  for i in tuple(ix(S)):
   u=S^(1<<i)
   if not width(u):S=u
  return S
 def ff():
  S=0;B=[t for t in V]
  while B:
   c=Counter(j for t in B for j in ix(t&~S))
   i=max(c,key=lambda j:(c[j],-j))
   S|=1<<i
   B=[t for t in B if (t&~S).bit_count()>2]
  return S
 S=min((shrink((1<<n)-1),shrink(ff())),key=int.bit_count)
 if n<2 or S.bit_count()<n:return S
 # Try to trade one data readout for two old public rows.
 best=S
 for i,j in combinations(ix(S),2):
  T=S^(1<<i)^(1<<j)
  bad=[t&~T for t in V if (t&~T).bit_count()>2]
  if any(t.bit_count()>3 for t in bad):continue
  if not bad:return T
  common=(1<<(n+d))-1
  for t in bad:common&=t
  if common:return shrink(T|(common&-common))
 return best



def radical_step(F,p,d):
 ms=(1<<p)-1
 B=coeffs(F,p,d)
 _,U=affine(tuple((r,0) for Q in B.values() for r in Q),d)
 if not U:return None
 vv=[set() for u in U]
 for m in F:
  a,b=m&ms,m>>p
  if b:
   for i,u in enumerate(U):
    if b&u==b:vv[i].symmetric_difference_update({a})
 eq=defaultdict(int)
 for i,V in enumerate(vv):
  for k in V:eq[k]^=1<<i
 T=affine(tuple((z,int(h==0)) for h,z in eq.items())+((eq[0],1),),len(U))
 if T is not None:return "zero"
 _,V=affine(tuple((z,0) for z in eq.values()),len(U))
 pivot=None
 if V:
  r=apply(U,V[0]);flag=None
 else:
  for i in range(p):
   flag=1<<i
   T=affine(tuple((z,int(h==flag)) for h,z in eq.items() if h&flag)+((eq[flag],1),),len(U))
   if T is not None:
    c=T[0];r=apply(U,c);pivot=xorf(vv[j] for j in ix(c))^{flag};break
  else:return None
 k=next(ix(r));D=d-1;pp=p-1 if pivot is not None else p
 gaxis=0 if pivot is None else flag
 forms=[]
 for i in range(p):
  def comp(t):return sum(1<<(j-int((1<<j)>gaxis)) for j in ix(t))
  forms.append({1<<i} if pivot is None else {comp(t) for t in pivot} if 1<<i==flag else {1<<(i-int((1<<i)>gaxis))})
 forms+=[set() if i==k else {1<<(pp+i-int(i>k))} for i in range(d)]
 return subst(F,forms),pp,D,int(pivot is not None)


def reduce_symbolic(P,n,d):
    cost=paid=rad=0
    while True:
        P,d,r=eliminate(P,n,d)
        cost+=r
        step=radical_step(P,n,d)
        if step=="zero":
            return None,cost,paid,rad
        if step is None:
            return (P,n,d),cost,paid,rad
        P,n,d,g=step
        cost+=g;paid+=g;rad+=1

def algebra_checks():
    rng=Random(404);hist=Counter()
    for j in range(84):
        n=1+j%3;d=2+j%4
        P=set()
        for x in range(1<<d):
            if x.bit_count()>2:continue
            for y in range(1<<n):
                if rng.randrange(5)==0:P.add(y|(x<<n))
        if j%3==0:
            a=3<<n
            P={q for q in P if q&a!=a}|{a}
        before=average(P,n+d)
        R,c,f,r=reduce_symbolic(P,n,d)
        if R is None:assert not before
        else:
            Q,N,D=R
            assert F(2)**(-c)*average(Q,N+D)==before
        hist[R is None]+=1
    # Paying the nonlinear condition y_0=y_1 y_2 exposes a further Gauss pair.
    P={8|1,8|6,48,48|1,48|6,16|1}
    R,c,f,r=reduce_symbolic(P,3,3)
    assert R is not None and (c,f)==(2,1) and average(P,6)==F(1,4)
    P={8|6,16|6,16}
    assert reduce_symbolic(P,3,2)[0] is None and average(P,5)==0
    return dict(hist)

EXPECTED={
    (9,0):(756,10016,2660,266,258,-3,8,F(2257,512),F(2733,16384),F(13913,16384)),
    (9,1):(1062,44224,10473,79,331,-3,9,F(5563,512),F(3885,16384),F(407,256)),
    (12,0):(4672,2042640,333842,292,1648,-2,8,F(892811,16384),F(10223,65536),F(703757,262144)),
    (12,1):(1248,414144,61215,40,214,-2,8,F(24335,1024),F(13979,131072),F(146405,131072)),
}

def replay(quick):
    stats=defaultdict(Counter)
    for w,b,n,d,g,P in chart():
        if quick and w==12:return freeze(stats)
        S=stats[w,b]
        S["cells"]+=1;S["old"]+=1<<n
        Z,paid,f,rad=reduce_symbolic(P,n,d)
        S["flag"]+=f;S["radical"]+=rad
        if Z is None:
            S["zero"]+=1
            continue
        P,n,d=Z
        G=find_guards(P,n,d)
        A=list(ix(G));k=len(A)
        rem=[i for i in range(n+d) if not G>>i&1]
        Fmap={i:j for j,i in enumerate(A+rem)}
        Q={sum(1<<Fmap[i] for i in ix(u)) for u in P}
        assert all((u>>k).bit_count()<=2 for u in Q)
        _,sig,ab=census(Q,k,len(rem),0)
        S["new"]+=1<<k
        S["max_effective"]=max(S.get("max_effective",-100),g-paid)
        S["degree"]=max(S["degree"],max((u.bit_count() for u in Q),default=0))
        W=F(2)**(g-paid)
        S["mass"]+=W;S["sig"]+=W*sig;S["abs"]+=W*ab
    return freeze(stats)

def freeze(stats):
    cols=("cells","old","new","zero","flag","max_effective","degree","mass","sig","abs")
    out={}
    for key,S in stats.items():
        out[key]=tuple(S[k] for k in cols)
        assert out[key]==EXPECTED[key],(key,out[key])
    return out

if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    print("independent exact Gaussian and nonlinear radical regressions:",algebra_checks(),flush=True)
    print("physical echo symbolic contraction:",replay("--quick" in sys.argv),flush=True)
    print("symbolic echo terminal repartition: exact PASS")
