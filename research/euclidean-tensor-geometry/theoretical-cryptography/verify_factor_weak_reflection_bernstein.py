
from fractions import Fraction as F
from random import Random
import sys
from math import comb
import numpy as np
N=512;t=4;n=9
X=np.arange(N,dtype=np.int64)
signs=[(-1)**x.bit_count() for x in range(8)]
def aff():
    return [[tuple(3*x+y for x in range(3) for y in range(3)
                  if (a*x+b*y)%3==k) for k in range(3)]
            for a,b in ((1,0),(0,1),(1,1),(1,2))]
M=aff()
K={}
for G in M:
 for g in G:
  a=sum(1<<w for w in g)
  y=X[(X&a)==0]
  f=[sum(1<<w for i,w in enumerate(g) if s>>i&1) for s in range(8)]
  K[g]=[y|v for v in f]
def apply(G,T):
  I=K[G]
  a=sum(s*T[i] for s,i in zip(signs,I))
  V=T*4
  for s,i in zip(signs,I):V[i]-=s*a
  return V
def polynomial(seq):
 arr=[np.ones(N,dtype=np.int64)]
 for j,k in enumerate(seq):
  if not j%2:
   for g in M[k]:
    u=sum(1<<w for w in g);f=(X&u)==u
    for a in arr:a[f]*=-1
  else:
   for g in M[k]:
    if j+1==len(seq) and t not in g:continue
    arr=[4*a for a in arr]+[apply(g,a) for a in arr]
 r=(len(arr)-1).bit_length()
 event=(X&(1<<t))==0
 S=[0]*(r+1)
 for z,a in enumerate(arr):S[z.bit_count()]+=int(a[event]@a[event]-a[~event]@a[~event])
 assert r==len(arr).bit_length()-1
 term=tuple(F(int(a[event]@a[event]-a[~event]@a[~event]),N<<(4*r)) for a in arr)
 return r,tuple(F(s,comb(r,k)*(N<<(4*r))) for k,s in enumerate(S)),term

def toggle(s,x):
    if x in s:s.remove(x)
    else:s.add(x)


def gaussian(terms,n):
    """Exact sum of (-1)^q over all homogeneous and lower terms."""
    P=set(terms);pivots=0
    while True:
        q=next((w for w in P if w.bit_count()==2),None)
        if q is None:break
        u=q&-q;v=q^u
        A=[];B=[];C=set()
        for p in P:
            if p==q:continue
            if p&u:A.append(p^u)
            elif p&v:B.append(p^v)
            else:C.add(p)
        for i in A:
            for j in B:toggle(C,i|j)
        P=C;pivots+=1
    if any(a for a in P):return 0
    return (-1 if 0 in P else 1)*(1<<(n-pivots))


def one_kept(n,program,j,g,target):
    if target not in g:return F(0)
    assert j%2==1
    u,v=sorted(set(g)-{target})
    pref=[sum(1<<w for w in G) for k in range(0,j,2) for G in program[k]]
    sums=[]
    for flip in (1<<u,1<<v,(1<<u)|(1<<v)):
        Q={1<<target}
        for mask in pref:
            s=mask&flip;z=s
            while z:
                toggle(Q,mask^z)
                z=(z-1)&s
        sums.append(gaussian(Q,n))
    return F(sums[0]+sums[1]-sums[2],1<<(n+1))


def check_all_first(seq,R):
    gates=[]
    P=[M[j] for j in seq]
    for j in range(1,len(P),2):
        gates.extend((j,g) for g in P[j] if not (j+1==len(P) and t not in g))
    assert len(gates)==R
    return tuple(one_kept(9,P,j,g,t) for j,g in gates)


def upper_difference(A,B,p):
    # Restrict Bernstein parameter to p*x, applying binomial thinning once.
    return max(abs(sum(comb(k,j)*p**j*(1-p)**(k-j)*(A[j]-B[j]) for j in range(k+1)))
               for k in range(len(A)))


def independent_direct(seq):
    # Ordinary physical uniform computational history, retaining all gates.
    Y=np.ones(N,dtype=np.int64)
    for j,who in enumerate(seq):
        if j:
            for i in range(n):
                B=Y.reshape(-1,2,1<<i)
                a,b=B[:,0,:].copy(),B[:,1,:].copy()
                B[:,0,:]=a+b;B[:,1,:]=a-b
        for g in M[who]:
            z=sum(1<<w for w in g);Y[(X&z)==z]*=-1
    return F(sum(int(a)*int(b) for a,b in zip(Y,Y[X^(1<<t)])),N**len(seq))


def main():
    A=(0,2,3,1,0,1);B=(0,3,2,3,0,1)
    for S in (A,B):
        for j,k in zip(S,S[1:]):
            assert all(len(set(g)&set(h))<=1 for g in M[j] for h in M[k])
    r,c,u=polynomial(A);s,d,v=polynomial(B)
    assert r==s==7 and u[0]==v[0]==0
    assert tuple(u[1<<j] for j in range(r))==check_all_first(A,r)==(F(0),)*r
    assert tuple(v[1<<j] for j in range(r))==check_all_first(B,r)==(F(0),)*r
    assert c[-1]==independent_direct(A)==F(-4049,32768)
    assert d[-1]==independent_direct(B)==F(83,512)
    e=upper_difference(c,d,F(1,4))
    assert e==F(5696761,536870912)<F(12,1000)
    print('Physically attained Bernstein coefficients:',list(map(str,c)),list(map(str,d)),flush=True)
    print('All single-gate values and empty value exactly equal;',r,'marked gates.')
    print('Weak interval uniform difference <=',float(e),'exact',e,'physical endpoint gap',d[-1]-c[-1])
    rng=Random(65225);ct=0
    for m in range(3,10):
        for _ in range(8):
            q={v for v in range(1<<m) if v.bit_count()<=2 and rng.randrange(2)}
            brute=sum((-1)**sum(a&x==a for a in q) for x in range(1<<m))
            assert gaussian(q,m)==brute
            ct+=1
    for _ in range(16):
        S=[rng.randrange(4)]
        for i in range(5):S.append(rng.choice([j for j in range(4) if j!=S[-1]]))
        rr,b0,sub=polynomial(S)
        assert check_all_first(S,rr)==tuple(sub[1<<j] for j in range(rr))
    print('Independent quadratic and whole-channel first-coordinate controls:',ct,16)


if __name__=='__main__':
    if not __debug__ or sys.argv[1:]:raise RuntimeError('No flags.')
    main()
