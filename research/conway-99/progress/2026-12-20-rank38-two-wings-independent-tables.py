#!/usr/bin/env python3
from itertools import combinations,product,permutations,combinations_with_replacement as cwr
from collections import Counter,defaultdict
from fractions import Fraction
import json,math
def parts(n,m=1):
 if not n:yield ()
 for i in range(m,n+1):
  for v in parts(n-i,i):yield (i,)+v
def profile(P,color):
 return Counter(tuple(sorted((color[a],color[b]))) for a,b in combinations(range(12),2) if P[a]!=b)
def mbyte(c):return tuple(sorted((k,v) for k,v in c.items() if v))
def decomp(M,S):
 A=[];B=[];P=[];Q=[];o=0
 for m,(a,b) in zip(M,S):
  seq=[a,b]
  for i in range(2,4*m):seq.append((3*seq[-1]-seq[-2])%7)
  if m%2 and (a or b):raise AssertionError('cycle')
  assert (3*seq[-1]-seq[-2])%7==a and (3*a-seq[-1])%7==b
  A+=sum(([seq[4*i],seq[4*i+1]] for i in range(m)),[]);bb=[0]*(2*m);p=[0]*(2*m);q=p[:]
  for i in range(m):
   u=2*i+1;v=2*((i+1)%m);bb[u]=seq[4*i+2];bb[v]=seq[4*i+3];q[u]=o+v;q[v]=o+u;p[u]=o+2*i;p[2*i]=o+u
  B+=bb;P+=p;Q+=q;o+=2*m
 return A,B,P,Q
def prep(M,S):
 a,b,P,Q=decomp(M,S);aC=Counter(a);bC=Counter(b)
 if Counter((-x)%7 for x in a)!=bC:return None
 u=profile(P,a);v=profile(Q,b)
 if Counter({h:sum(t for (c,d),t in u.items() if (c+d)%7==h) for h in range(7)})!=Counter({h:sum(t for (c,d),t in v.items() if (-c-d)%7==h) for h in range(7)}):return None
 need=Counter({(x,y):2*m*n for x,m in aC.items() for y,n in bC.items()})
 for i in range(12):
  for j in (i,P[i],Q[i]):need[a[i],b[j]]-=1
  need[a[i],(-a[i])%7]-=1
 if min(need.values())<0:return None
 return a,b,P,Q,u,v,need
def canonical(M,S):
 return min(tuple(sorted((m,min((z*a%7,z*b%7),(z*b%7,z*a%7),(-z*a%7,-z*b%7),(-z*b%7,-z*a%7))) for m,(a,b) in zip(M,S))) for z in range(1,7))

def ixdesign(U):
 a,b,P,Q,u,v,c=U
 rs=[('p',p) for p in u]+[('q',q) for q in v]+[('b',i) for i in sorted(c)]
 ix={x:j for j,x in enumerate(rs)};Y=[({'p':u,'q':v,'b':c}[k])[h] for k,h in rs];cols=[]
 for p in u:
  for q in v:
   if (sum(p)+sum(q))%7:continue
   cols.append([ix['p',p],ix['q',q]]+[ix['b',(x,y)] for x in p for y in q])
 return cols,Y
def weight20_tables():
    """Recover all integer tables using exact row reduction and branch pruning."""
    U = prep((2,2,2), ((0,1),(1,3),(2,4)))
    cols, y = ixdesign(U)
    n = len(cols)
    A = [[c.count(i) for c in cols] + [y[i]] for i in range(len(y))]
    ub = [min(r[-1]//r[j] for r in A if r[j]) for j in range(n)]
    order = sorted(range(n), key=lambda j: (-ub[j],j))
    R = [[Fraction(row[j]) for j in order] + [Fraction(row[-1])] for row in A]
    piv = []
    for j in range(n):
        h = len(piv)
        k = next((i for i in range(h,len(y)) if R[i][j]), None)
        if k is None: continue
        R[k], R[h] = R[h], R[k]
        r = R[h][j]; R[h] = [x/r for x in R[h]]
        for k in range(len(y)):
            if k != h and R[k][j]:
                v=R[k][j]; R[k]=[x-v*z for x,z in zip(R[k],R[h])]
        piv.append(j)
    assert all(not any(r) for r in R[len(piv):])
    free = [j for j in range(n) if j not in piv]
    assert (len(y),n,len(piv),len(free))==(101,98,78,20)
    assert all(ub[order[j]]==1 for j in free)
    I=[]; D=[]; bounds=[]
    for i,j in enumerate(piv):
        l = [R[i][-1]] + [-R[i][k] for k in free]
        d = math.lcm(*(v.denominator for v in l))
        I.append([int(d*v) for v in l]);D.append(d);bounds.append(d*ub[order[j]])
    # Every omitted completion has residual outside its interval, or outside
    # the congruence implied by the yet-unassigned coefficients and D.
    K=len(free); m=len(piv)
    lo=[[sum(min(0,x) for x in r[1+p:]) for r in I] for p in range(K+1)]
    hi=[[sum(max(0,x) for x in r[1+p:]) for r in I] for p in range(K+1)]
    gcd=[[math.gcd(D[i],*(abs(x) for x in I[i][1+p:])) for i in range(m)] for p in range(K+1)]
    out=[]
    def rec(p,values,flag):
        for i in range(m):
            if values[i]+hi[p][i]<0 or values[i]+lo[p][i]>bounds[i] or values[i]%gcd[p][i]: return
        if p<K:
            rec(p+1,values,flag)
            rec(p+1,[v+r[p+1] for v,r in zip(values,I)],flag|(1<<p))
            return
        tab=[0]*n
        for k,j in enumerate(free):tab[order[j]]=flag>>k&1
        for i,j in enumerate(piv):tab[order[j]]=values[i]//D[i]
        assert all(0<=v<=b for v,b in zip(tab,ub))
        assert all(sum(x*y for x,y in zip(r[:-1],tab))==r[-1] for r in A)
        out.append((flag,tab))
    rec(0,[r[0] for r in I],0)
    out.sort()
    assert len(out)==9
    a,b,P,Q,u,v,c=U
    labels=[[p,q] for p in u for q in v if (sum(p)+sum(q))%7==0]
    return dict(flags=[f for f,_ in out],values=[v for _,v in out],labels=labels)
if __name__=='__main__': print(json.dumps(weight20_tables(),separators=(',',':')))
