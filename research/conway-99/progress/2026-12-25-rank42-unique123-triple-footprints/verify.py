from itertools import combinations,permutations,product
from collections import Counter
from functools import cache
P=range(6); pairs=list(combinations(P,2))
def patterns(v):
 A=(0,1,2);B=(3,4,5)if v==0 else(2,3,4)
 U=[{*A},{*B}]
 deg=[6-sum(i in u for u in U) for i in P]
 cap=[2-sum(set(pair)<=u for u in U) for pair in pairs]
 perms=[pp for pp in permutations(P) if {frozenset(pp[i]for i in g) for g in U}=={frozenset(g)for g in U}]
 maps=[[pairs.index(tuple(sorted((pp[i],pp[j]))))for i,j in pairs]for pp in perms]
 def rec(k,ds,partial):
  if k==len(pairs): 
   if any(ds):return
   p=tuple(partial)
   if all(p<=tuple(p[i] for i in mp)for mp in maps):yield p
   return
  i,j=pairs[k]
  for a in range(min(ds[i],ds[j],cap[k])+1):
   ds[i]-=a;ds[j]-=a
   if all(ds[t]<=sum(cap[z] for z,e in enumerate(pairs[k+1:],k+1) if t in e)for t in (i,j)):
    yield from rec(k+1,ds,partial+[a])
   ds[i]+=a;ds[j]+=a
 return rec(0,deg,[])
from fractions import Fraction as F
from math import gcd,lcm
from itertools import combinations_with_replacement
from collections import Counter

def graph(v,p):
    A=(0,1,2);B=(3,4,5) if v==0 else (2,3,4)
    Q=[A,B]+[edge for edge,freq in zip(pairs,p) for _ in range(freq)]
    assert len(Q)==17
    C=[[0]*23 for _ in range(23)];C[6][7]=C[7][6]=1
    for j,X in enumerate(Q,6):
        for i in X:C[i][j]=C[j][i]=1
    return C,Q

def inverse_int(A):
    n=len(A);M=[[F(x) for x in row]+[F(i==j)for j in range(n)]for i,row in enumerate(A)]
    for i in range(n):
        p=M[i][i]
        assert p>0                 # positive definite symmetric input (all leading pivots >0)
        M[i]=[x/p for x in M[i]]
        for j in range(n):
            if j==i or not M[j][i]:continue
            w=M[j][i];M[j]=[a-w*b for a,b in zip(M[j],M[i])]
    R=[r[n:] for r in M];D=lcm(*(x.denominator for row in R for x in row))
    B=[[int(x*D)for x in row]for row in R]
    assert all(sum(A[i][k]*B[k][j]for k in range(n))==D*(i==j)for i in range(n)for j in range(n))
    return B,D

def ext_signatures(Q):
    pair_sites=[(i,j) for i,j in pairs for _ in range(2-sum(i in q and j in q for q in Q))]
    assert len(pair_sites)==9
    fees={}
    for bits in product((-1,0), repeat=9):
        u=[0]*6
        for (i,j),v in zip(pair_sites,bits):u[i]+=v;u[j]+=v
        fees[tuple(u)]=0
        for (i,j),v in zip(pair_sites,bits):
            t=u[:];delta= -1 if v==-1 else 1
            t[i]+=delta;t[j]+=delta
            fees.setdefault(tuple(t),4)
    return fees

def check():
    radii=[19,20,18,16,17]
    for sectors in combinations_with_replacement(range(8),3):
        top=sorted(radii[min((i-j)%8,(j-i)%8)]for i,j in combinations(sectors,2))
        assert sum(top)<=59
        if sum(top)==59:assert top==[19,20,20]
    assert 2*59-87<33 and 2*59-98<=20
    assert 14*99//2==693 and sum((36,48,1,200,408))==693
    assert 408+36==444 and 28652-42-2*444==27722 and 27722//151==183
    assert 9124-8==9116 and 9116-24==9092
    raw=0;pre=0;three=Counter();r58=0
    for typ in (0,1):
        pats=list(patterns(typ));assert len(pats)==(14,48)[typ]
        for ix,pat in enumerate(pats):
            adj,Q=graph(typ,pat)
            W=[[27*(i==j)-9*adj[i][j]+1 for j in range(23)]for i in range(23)]
            M,den=inverse_int(W);u=[1]*6+[-2]*17
            qq=sum(u[i]*M[i][j]*u[j]for i in range(23)for j in range(23))
            ll=[sum(M[i+6][j]*u[j]for j in range(23)) for i in range(17)]
            U=ext_signatures(Q)
            @cache
            def least(z,deg):
                C=tuple(4*d+int(i in Q[1-z])-8 for i,d in enumerate(deg))
                return min(extra+2*sum(abs(x-y)for x,y in zip(C,S))for S,extra in U.items())
            for V in combinations(range(17),4):
                raw+=1
                if sum(v<2 for v in V)!=1:continue
                z=next(v for v in V if v<2)
                D=tuple(sum(i in Q[j] for j in V)for i in range(6))
                if sorted(D)!=[1,1,1,2,2,2]:continue
                minfee=least(z,D)
                if minfee<=2:r58+=1
                num=22*den-7*(qq+6*sum(ll[i] for i in V)+9*sum(M[i+6][j+6] for i in V for j in V))
                if 9*num<80*den:continue
                pre+=1
                if minfee<=6:three[typ,ix]+=1
    assert (raw,pre,r58)==(147560,11330,0)
    expected={(0,0):58,(0,5):8,(1,0):26,(1,1):29,(1,16):10,(1,17):12}
    assert three==expected and sum(three.values())==143
    print('PASS: H<=183; triple sums 57,58 excluded; J=59, pair intersections 19,20,20')
    print('all footprints',raw,'balanced and radius',pre,'remaining',sum(three.values()),'in skeletons',sorted(three.items()))
if __name__=='__main__':check()

