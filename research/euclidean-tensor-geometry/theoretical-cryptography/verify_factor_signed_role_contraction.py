# Use normal Python: assertions are part of this exact replay.
if not __debug__:
    raise RuntimeError("Run without -O")

from collections import Counter
from fractions import Fraction
import math
from random import Random

from verify_factor_regular_echo_stress import path_echo, exact_radical, indices
from verify_factor_asymmetric_regular_echo import OLD, NEW

def residual(n,M,source,t):
 U=[('H',i) for i in range(n)]+([('P',9)] if source else [])
 for j in range(6):
  U += [('T',*c) for c in M[j%3]]
  if j<5:U += [('H',i) for i in range(n)]
 U += [('H',t)]
 N,H,f=path_echo(n,U+[('P',t)]+list(reversed(U)))
 k,g,e,_=exact_radical(N,f)
 return k,g,e+N-H//2
Sfix={9:[4,6,8,9,11,14,21,22,24,28,29,32,39,41,43,45,47,48,54,57,59,60,65,67],
      12:[5,6,7,9,13,14,15,22,24,28,30,35,37,38,44,45,50,51,54,57,58,61,63,68,70,71,76,78,79,85]}
def make_system(k,g,S):
  remain=[i for i in range(k) if i not in S]
  M=sum(1<<i for i in S)
  pred=[set() for _ in S];R=[]
  ps={i:[] for i in S}
  for p in g:
    if p&M:
      t=p&M;assert t.bit_count()==1
      y=t.bit_length()-1
      ps[y].append(p^t)
    else:R.append(p)
  return remain,list(ps.values()),R
def minfill(R,pred,remain):
  G={i:set() for i in remain}
  for scopes in [set(indices(p)) for p in R]+[set(indices(sum(1<<i for i in set().union(*(set(indices(p)) for p in P))))) for P in pred]:
    for v in scopes:G[v]|=scopes-{v}
  out=[];width=0
  while G:
    def score(v):
      return (sum(u not in G[t] for i,u in enumerate(sorted(G[v])) for t in sorted(G[v])[i+1:]),len(G[v]),v)
    v=min(G,key=score);out.append(v);U=G.pop(v)
    width=max(width,len(U))
    for u in U:G[u]=(G[u]|U)-{u,v}
  return out,width
def indices_table(scope):
    arr=[0]
    for i in scope:arr += [x|1<<i for x in arr]
    return arr
def compact_int(scope,x):
    return sum((x>>i&1)<<j for j,i in enumerate(scope))
def valtab(R,P):
    sv=sorted(set().union(*(set(indices(p)) for p in P)))
    return (tuple(sv),[R(x) for x in indices_table(sv)])
def contract(R,pred,seq,phase):
    def pp(z,x):return sum((x&p)==p for p in z)&1
    fs=[valtab(lambda x:1-pp(P,x),P) for P in pred]
    if phase:
        fs += [valtab(lambda x:1-2*((x&p)==p),[p]) for p in R]
    m=0
    for v in seq:
        x0=[f for f in fs if v in f[0]];fs=[f for f in fs if v not in f[0]]
        U=tuple(sorted(set().union(*(set(S) for S,u in x0))-{v}))
        m=max(m,len(U))
        if m>19: raise ValueError(('width',m))
        F=[]
        for id0 in indices_table(U):
            s=0
            for x in (id0,id0|1<<v):
                p=1
                for Scope,T in x0:
                    p*=T[compact_int(Scope,x)]
                    if not p:break
                s+=p
            F.append(s)
        fs.append((U,F))
    assert all(not x for x,v in fs)
    return math.prod(v[0] for x,v in fs),m

# Each pair is (row index in the current list, variable), both zero-based.
# At each step identically zero rows are omitted before numbering.
PIVOTS={
 9:[(17,56),(15,53),(17,66),(7,31),(8,50),(11,37),(7,33),(0,13),
    (12,68),(7,46),(2,0),(8,55),(9,51),(5,38),(9,58),(1,17),(1,2),
    (2,30),(4,63),(3,49),(2,42),(1,23),(0,15)],
 12:[(8,36),(4,1),(20,75),(20,80),(4,2),(12,53),(10,49),(17,82),(0,17),
     (4,34),(16,64),(2,21),(12,69),(9,43),(5,47),(10,73),(0,18),
     (10,66),(4,60),(4,32),(5,62),(2,16),(3,41),(0,19),(2,67),(4,12),
     (2,83),(1,42),(0,27)]
}

def subst(poly,i,rhs):
    s=1<<i
    result={m for m in poly if not m&s}
    for m in poly:
        if m&s:
            for r in rhs:
                result.symmetric_difference_update({(m^s)|r})
    return result

def triangular(X, rows, phase, pivots):
    X=set(X)
    rows=[set(f) for f in rows]
    phase=set(phase)
    for j,i in pivots:
        rows=[f for f in rows if f]
        assert i in X and 0<=j<len(rows)
        r=rows.pop(j)
        m=1<<i
        assert m in r and all(not a&m for a in r-{m})
        rhs=r-{m}
        rows=[subst(p,i,rhs) for p in rows]
        phase=subst(phase,i,rhs)
        X.remove(i)
        assert all(not a&m for p in rows+[phase] for a in p)
    return sorted(X), [p for p in rows if p], phase

def parity(poly,x):
    return sum((x&m)==m for m in poly)&1

def table_sum(X,rows,phase):
    """Independent exact ANF-to-truth transform; exponential only in |X|."""
    n=len(X)
    assert n>=3
    nbytes=1<<(n-3)
    def coefficients(p):
        arr=bytearray(nbytes)
        for m in p:
            a=compact_int(X,m)
            arr[a//8] ^= 1<<(a%8)
        return int.from_bytes(arr,'little')
    allowed=(1<<(1<<n))-1
    polynomials=[coefficients(p) for p in rows+[phase]]
    for i in range(n):
        step=1<<i
        if i<3:
            mask=int.from_bytes(bytes([0x55,0x33,0x0f][i:i+1])*nbytes,'little')
        else:
            block=step//8
            mask=int.from_bytes((b'\xff'*block+b'\0'*block)*(nbytes//(2*block)),'little')
        for j,t in enumerate(polynomials):
            polynomials[j]=t^((t&mask)<<step)
    for z in polynomials[:-1]:
        allowed &= ~z
    total=allowed.bit_count()
    return total-2*(allowed&polynomials[-1]).bit_count(), total

def brute(ne, X=None, rows=None, phase=None, raw=None):
    if raw is not None:
        return sum(1-2*parity(raw,b) for b in range(1<<ne))
    return sum(1-2*parity(phase,b) for b in indices_table(X)
               if not any(parity(row,b) for row in rows))

def small():
    rng=Random(573)
    for t in range(180):
        nx=3+t%5
        X=list(range(nx))
        ns=t%3
        M={i for i in range(nx,nx+ns)}
        n=nx+ns
        g={rng.randrange(1<<n) for _ in range(26)}
        g={p for p in g if sum(p>>i&1 for i in M)<=1}
        V,qs,R=make_system(n,g,sorted(M))
        assert V==X
        signed=brute(n,X,qs,R)
        assert brute(n,raw=g)==(1<<ns)*signed
        order,_=minfill(R,qs,V)
        assert contract(R,qs,order,True)[0]==signed
        assert table_sum(V,qs,R)[0]==signed
        if qs:
            pivots=[(j,i) for j,p in enumerate(q for q in qs if q) for i in X
                    if [m for m in p if m>>i&1]==[1<<i]]
            if pivots:
                V,qs,R=triangular(X,qs,R,pivots[:1])
                assert brute(n,V,qs,R)==signed

def coordinate_all_hit(k,g):
    G={j:set() for j in range(k)}
    for p in g:
        if p.bit_count()==2:
            u,v=indices(p)
            G[u].add(v)
            G[v].add(u)
    cs=[]; mark={}
    for u in G:
        if u in mark: continue
        cs.append([])
        stack=[u]
        mark[u]=0
        while stack:
            x=stack.pop()
            cs[-1].append(x)
            for y in G[x]:
                if y not in mark:
                    mark[y]=1-mark[x]
                    stack.append(y)
                else: assert mark[x]!=mark[y]
    good=0
    for orientation in range(1<<len(cs)):
        selected=sum(1<<i for j,c in enumerate(cs) for i in c
                     if (orientation>>j&1)^mark[i])
        good+=all((p&selected).bit_count()==1 for p in g if p)
    return len(cs),good

def main():
    small()
    print("PASS 180 exhaustive small systems")
    cases=(
       (9,OLD,0,6,(69,30,45,24,69,53,18,7,11,11,10,13236,2119602,22,7,463,497),
        Fraction(3309,8192)),
       (12,NEW,1,6,(86,37,56,30,87,73,23,10,14,15,14,137700,62844528,27,8,486,1776),
        Fraction(34425,131072)),
    )
    for n,M,s,t,expected,bias in cases:
        k,g,exp=residual(n,M,s,t)
        V,qs,R=make_system(k,g,Sfix[n])
        cols=set().union(*(set(row) for row in qs))-{0}
        assert all(p.bit_count()<=2 for p in R)
        assert max(Counter(i for p in cols for i in indices(p)).values())==3
        # Rank is checked with independent small XOR row elimination.
        J={a:b for b,a in enumerate(sorted(cols))}
        piv={}
        for row in qs:
            z=sum(1<<J[a] for a in row if a)
            while z and z.bit_length() in piv:
                z^=piv[z.bit_length()]
            if z: piv[z.bit_length()]=z
        assert len(piv)==len(qs)
        c,c_good=coordinate_all_hit(k,g)
        assert not c_good
        order,_=minfill(R,qs,V)
        full_w=minfill(g,[],range(k))[1]
        signed,w=contract(R,qs,order,True)
        unsigned,w0=contract(R,qs,order,False)
        X,C,S=triangular(V,qs,R,PIVOTS[n])
        assert len(C)==1
        e=exp-len(PIVOTS[n])
        assert (k,exp,len(V),len(qs),sum(map(len,qs)),len(cols),len(R),c,
                full_w,w,w0,signed,unsigned,len(X),e,len(S),len(C[0]))==expected
        ds,du=table_sum(X,C,S)
        assert (ds,du)==(signed,unsigned)
        assert Fraction(ds,1<<len(X))*(1<<e)==bias
        print(n, expected, "signed bias", bias, "unsigned",
              Fraction(du,1<<len(X))*(1<<e))
    print("PASS signed bucket and independently dense ANF-to-truth replay")

if __name__=='__main__':
    main()
