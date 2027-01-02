"""Root cut (1,27): exhaustive 8-point delta diagrams. Convention centre, two negative-shore, five positive-shore."""
from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import data
def ran():
 S,flags=data((1,27));K=27;L=1;H=(6237-18*K+L*L)*24-8064*17;J=11*K-L*L
 P=list(range(3,8));out=Counter();kept=[];doms={}
 for mc in (0,):
  pats=[(1,2),(1,3),(3,4)]if mc==0 else []
  for mark in pats:
   # source signs and (known) adjacency
   e=[1,-1,-1]+[1]*5
   m=[mc]+[(5 if i in mark else 4)if e[i]==-1 else(1 if i in mark else 2)for i in range(1,8)]
   ds=[m[i]+6-(-1 if i==0 else 1)*e[i] for i in range(8)]
   T=list(zip(m,ds,e))
   if any(x not in S for x in T):continue
   def edge(i,j):return int((min(i,j)==0 and (mc==0 or max(i,j)!=mark[0]))or(mc==0 and tuple(sorted((i,j)))==mark))
   for uv in(0,1):
    a=(1<<m[1])-1;b=((1<<(m[2]-uv))-1)<<m[1]|uv;U=(1<<(m[1]+m[2]-uv))-1
    for c in ([0]if not mc else[1<<i for i in range(U.bit_length()+1)]):
     grid=[c,a,b];deg=[(a>>i&1)+(b>>i&1)+(c>>i&1)for i in range((c|U).bit_length())]
     def compat(grid,k):
      for j in range(k):
       if (edge(k,j),(grid[j]&grid[k]).bit_count())not in flags(T[k],T[j]):return False
      return True
     if not all(compat(grid,k)for k in range(3)):continue
     def rr(i):
      if i==8:
       assert not any(deg);out['full']+=1;kept.append([mc,mark,grid[:]]);return
      for st in combinations([j for j,v in enumerate(deg)if v],m[i]):
       s=sum(1<<j for j in st)
       if i>3 and (i in mark)==(i-1 in mark)and s<grid[-1]:continue
       grid.append(s)
       if compat(grid,i):
        out['prefix%d'%i]+=1
        for t in st:deg[t]-=1
        rr(i+1)
        for t in st:deg[t]+=1
       grid.pop()
     rr(3)
 return out,kept

from itertools import permutations
from collections import Counter
import json
def canon(mc,mark,G):
 r=[]
 for a in permutations((1,2)):
  for b in permutations(range(3,8)):
   p=(0,)+a+b
   if set(p[j]for j in mark)!=set(mark):continue
   r.append(tuple(sorted(sum((G[t]>>q&1)<<i for i,t in enumerate(p))for q in range(17))))
 return min(r)

def desc(i,j,P):
 mc,a,gg=C[i];mc,b,hh=C[j];g=gg[1:];h=hh[1:];a=tuple(x-1 for x in a);b=tuple(x-1 for x in b)
 left=[x for x in range(7)if x not in a];right=[x for x in range(7)if x not in b];pairs=[a,(7+b[0],7+b[1])]+[(u,7+right[v]) for u,v in zip(left,P)]
 mt=[next(q if p==v else p for p,q in pairs if v in (p,q))for v in range(14)];e=[-1]*2+[1]*5+[1]*2+[-1]*5
 s=max(g).bit_length();t=max(h).bit_length()
 L=[tuple(k for k in range(7)if g[k]>>f&1)for f in range(s)];R=[tuple(7+k for k in range(7)if h[k]>>f&1)for f in range(t)]
 assert all(len(k)==2 for k in L+R)
 return g,h,e,s,t,L,R,mt
@lru_cache(None)
def aut(i):
 mc,a,G=C[i];Y=G[1:];a=set(x-1 for x in a);pi=[]
 for q in permutations(range(2)):
  for r in permutations(range(2,7)):
   p=q+r
   if {p[u]for u in a}!=a:continue
   V=lambda Z:sorted(sum((x>>v&1)<<j for j,x in enumerate(Z))for v in range(17))
   if V(Y)!=V([Y[j]for j in p]):continue
   l=[j for j in range(7)if j not in a];pi.append(tuple(l.index(p[j])for j in l))
 return sorted(set(pi))
def had(i,j):
 group=list(permutations(range(5)));return [p for p in group if p==min(tuple(v[p[u[k]]]for k in range(5))for u in aut(i)for v in aut(j))]

def run(i,j,p):
 g,h,e,s,t,L,R,mat=desc(i,j,p)
 pairs=[(k,mat[k])for k in range(14)if mat[k]>k]
 pos=[[v for v in range(t)if any(mat[k]in L[u]+R[v] for k in L[u]+R[v]) and all(e[k]!=e[mat[k]] for k in L[u]+R[v] if mat[k] in L[u]+R[v])]for u in range(s)]
 klist=Counter();res={}
 for vv in combinations(range(14),7):
  y=set(vv);o=len(y &set(range(7)))
  if o not in(2,3,4,5)or sum(a in y and b in y for a,b in pairs)!=1:continue
  al=[sum(e[k]for k in a if k in y)for a in L];be=[sum(e[k]for k in a if k in y)for a in R]
  if sum(al)+sum(be) or sum(v>0 for v in al)!=sum(v<0 for v in be)or sum(v<0 for v in al)!=sum(v>0 for v in be):continue
  klist['balance']+=1
  P=[[v for v in ps if al[u]+be[v]==0]for u,ps in enumerate(pos)];sz=0
  M=[-1]*t
  def re(u,see):
   for v in P[u]:
    if v not in see:
     see.add(v)
     if M[v]<0 or re(M[v],see):M[v]=u;return 1
   return 0
  cov=set()
  for u in sorted(range(s),key=lambda a:(not al[a],len(P[a]))):sz+=re(u,set())
  if sz<s+t-17 or any(be[v] and M[v]<0 for v in range(t))or any(al[u] and u not in M for u in range(s)):continue
  # summing ranks: if every nonzero class has a perfect matching any maximum matching saturates that portion.
  klist['matching']+=1
  G=[];U=sorted(range(s),key=lambda u:(not al[u],len(P[u])))
  def valid(S):
   # no two labels may share more than one point of either coherent sign
   return all(sum(e[k]==side for k in S&other)<=1 for other in G for side in(-1,1))
  def go(a,used,n):
   if s-a+n<s+t-17:return False
   if a==s:return all(not be[v] for v in range(t)if not (used>>v&1))
   u=U[a]
   for v in P[u]:
    if used>>v&1:continue
    S=set(L[u]+R[v])
    if valid(S):
     G.append(S)
     if go(a+1,used|1<<v,n+1):return True
     G.pop()
   if not al[u]:
    G.append(set(L[u]));z=go(a+1,used,n);G.pop()
    if z:return True
   return False
  if go(0,0,0):
   klist['open']+=1
   res[o]=res.get(o,0)+1
 return klist,res

def main():
 global C
 marks,states=data((1,27))
 assert max(m for m,d,e in marks if e<0 and e*(m+6-d)==-1)<=2
 # Shore checks for four tips of one true ordinary (including external common neighbor).
 ordinary=[43,86,89,101,149,172,178,202];hist=Counter()
 for x,y in combinations(range(8),2):
  for v,w in combinations(range(8),2):
   if (ordinary[x]&ordinary[y]).bit_count()!=1 or sum((a>>v)&(a>>w)&1 for a in ordinary)!=1:continue
   loads=[sum(ordinary[a]>>b&1 for b in(v,w))for a in(x,y)]+[sum(ordinary[a]>>b&1 for a in(x,y))for b in(v,w)]
   if max(loads)<=1:hist[sum(loads)//2]+=1
 assert dict(hist)=={1:16,2:32}
 # The joint cut moments and the complement flip.
 flags={(j,w,r)for j in range(-99,100)if(j+101)%4==0 for w in range(-27,28,2)for r in range(8)
        if abs(11*w-1)<=296 and abs(63*j-18*w+1)<=40 and 2*(1+r)==18*j-5*w+1}
 allowed={r for j,w,r in flags if (2-j,4-w,7-r)in flags}
 assert allowed=={2,3,4,5}
 ct,G=ran();R0={}
 for mc,marks,g in G:R0[(mc,tuple(marks),canon(mc,marks,g))]=(mc,marks,g)
 C=[R0[k]for k in sorted(R0)]
 assert len(G)==336 and len(C)==3
 for mc,marks,g in C:
  assert all(sum(x>>k&1 for x in g)in (0,2) for k in range(17));print('panel',marks,g[1:])
 total=Counter();orbits=0
 for i in range(3):
  for j in range(i,3):
   for p in had(i,j):
    o,w=run(i,j,p);assert not w;total.update(o);orbits+=1
 assert orbits==10 and total==Counter(balance=218,matching=38)
 print('PASS heights',dict(hist),'single labeled',len(G),'panel templates',len(C),'double panel mate orbits',orbits,'balanced subset candidates',total['balance'],'matching survivors',total['matching'],'full lifts',total['open'])
if __name__=='__main__':main()
