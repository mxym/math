import itertools,math,collections
from fractions import Fraction
from functools import lru_cache
p=0
red=lambda x:x%p if p else Fraction(x)
def addrow(B,d):
 d={i:red(v) for i,v in d.items() if red(v)}
 while d:
  i=min(d)
  if i not in B:
   v=pow(d[i],-1,p) if p else 1/d[i];B[i]={j:red(a*v) for j,a in d.items()};return
  x=d[i]
  for j,w in B[i].items():
   u=red(d.get(j,0)-x*w)
   if u:d[j]=u
   elif j in d:del d[j]
@lru_cache(None)
def poly(N,d):
 if d==0:return ((),)
 return tuple((a,)+b for a in range(N+1) for b in poly(N-a,d-1))
def calc(m,n,E,box=None):
 d=m-1; ds=[sum(v in e for e in E) for v in range(n)]
 extra=(0,)*n if box is None else box
 degrees=[a+b for a,b in zip(ds,extra)]
 O=(0,)*(d*n)
 def wt(A):return tuple(sum(A[j] for j in range(k,len(A),d)) for k in range(d))
 def ok(w):
  return (w==tuple(sorted(w,reverse=True))) 
 mons={}
 for aa in itertools.product(*(poly(v,d) for v in degrees)):
  A=sum(aa,()); ww=wt(A)
  w=(sum(degrees)-sum(ww),)+ww
  if ok(w):mons.setdefault(w,[]).append(A)
 bases={}
 for Esel in itertools.product(tuple(itertools.combinations(range(m),2)),repeat=len(E)):
  w=tuple(sum(i in S for S in Esel) for i in range(m))
  D={O:1}
  for (u,v),(i,j) in zip(E,Esel):
   N={}
   for A,coef in D.items():
    for s,h,l in ((1,i,j),(-1,j,i)):
     C=list(A)
     if h:C[d*u+h-1]+=1
     if l:C[d*v+l-1]+=1
     C=tuple(C);N[C]=N.get(C,0)+s*coef
   D={C:c for C,c in N.items() if c}
  for aa in itertools.product(*(poly(v,d) for v in extra)):
   A=sum(aa,()); ww=wt(A); W=(w[0]+sum(extra)-sum(ww),)+tuple(u+v for u,v in zip(w[1:],ww))
   if ok(W):addrow(bases.setdefault(W,{}),{tuple(a+b for a,b in zip(A,C)):c for C,c in D.items()})
 comparisons=0
 for w,V in mons.items():
  D=collections.defaultdict(dict)
  for mask in range(1,1<<n):
   S=[v for v in range(n) if mask>>v&1]
   if len(S)<2:continue
   h=sum(u in S and v in S for u,v in E)
   if not h:continue
   r=S[0]; C=[d*v+i for v in S[1:] for i in range(d)]
   for index,A in enumerate(V):
    B=list(A); a=B[d*r:d*r+d]
    for K in itertools.product(*(range(A[i]+1) for i in C)):
     if sum(K)>=h:continue
     coeff=math.prod(math.comb(A[i],ki) for i,ki in zip(C,K))
     B[d*r:d*r+d]=a
     for i,ki in zip(C,K):B[i]=ki;B[d*r+i%d]+=A[i]-ki
     D[(mask,tuple(B))][index]=coeff
  R={}
  for row in D.values():addrow(R,row)
  M=len(V)-len(R); P=len(bases.get(w,{}))
  assert M==P,(p,m,n,E,extra,w,len(V),M,P)
  comparisons+=1
 return comparisons

if __name__=="__main__":
    tested=0
    for p in (0,2,3,101):
        fixtures=[
            (3,2,[(0,1)]*3,(1,0)),
            (3,3,[(0,1)]*2+[(1,2)],(0,0,1)),
            (3,4,[(0,1),(0,2),(0,3)],(1,0,0,0)),
            (3,3,[(0,1),(0,2),(1,2)],None),
            (3,4,[(0,1),(1,2),(2,3),(0,3)],None),
            (3,4,[(0,1),(1,2),(2,3),(0,3),(0,2)],None),
            (4,3,[(0,1),(0,2),(1,2)],None), # nonsparse control at tested degrees only
            (4,4,[(0,1),(1,2),(2,3),(0,3)],None),
        ]
        counts=[calc(*f) for f in fixtures]
        assert len(set(counts))>1
        tested+=sum(counts)
        print("Q" if not p else f"F_{p}",str(len(counts))+" weighted graph/degree fixtures;",sum(counts),"weight-space ranks; nonsparse controls are not theorem assertions",flush=True)
    print(tested,"exact comparisons altogether")
