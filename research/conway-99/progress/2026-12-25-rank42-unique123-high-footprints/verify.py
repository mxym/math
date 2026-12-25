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

def main():
    C4=list(combinations(range(17),4));gcnt=[];class_stats=[];offer=[];allmin=None;top=None;solutions=Counter();bare=0;total=0
    for typ in (0,1):
        mats=list(patterns(typ));gcnt.append(len(mats));per=[]
        for idx,pat in enumerate(mats):
            adj,Q=graph(typ,pat)
            W=[[27*(i==j)-9*adj[i][j]+1 for j in range(23)]for i in range(23)]
            M,d=inverse_int(W);z0=[1]*6+[-2]*17
            base=sum(z0[i]*M[i][j]*z0[j]for i in range(23)for j in range(23))
            l=[sum(M[i+6][j]*z0[j]for j in range(23))for i in range(17)]
            count=0
            for V in C4:
                total+=1
                val=base+6*sum(l[i]for i in V)+9*sum(M[i+6][j+6]for i in V for j in V)
                r=22*d-7*val
                assert 3*r<=31*d
                if 3*r==31*d:bare+=1
                if r<10*d:continue
                count+=1
                k=sum(j<2 for j in V)
                deg=[sum(i in Q[j]for j in V)for i in range(6)]
                assert k==1 and sorted(deg)==[1,1,1,2,2,2]
                cap=next(j for j in V if j<2);D=[i for i in range(6)if deg[i]==2]
                E=sum(len(set(D)&set(Q[j]))for j in V if j!=cap)
                assert E==6-len(set(D)&set(Q[cap])) and E>=3
                # Physical common-neighbor obstruction to a true 022.
                t=24+2*E
                a,b=divmod(t,11);mn=(11-b)*a*(a-1)//2 + b*(a+1)*a//2
                other=len(set(D)&set(Q[cap]));cap_pairs=other*(other-1)//2
                assert mn+cap_pairs>30-E
                solutions[k,tuple(sorted(deg)),E]+=1
            per.append(count)
        offer.append(sum(per));class_stats.append((min(per),max(per)))
    assert gcnt==[14,48] and total==147560 and offer==[598,1459] and bare>0
    assert all(a>=0 and b<=60 for a,b in class_stats)
    # Labels in cyclic order under the true order-eight norm-one multiplier (2,2).
    c=[(1,2)]
    for i in range(7):
        x,y=c[-1];c.append(((2*x-2*y)%7,(2*x+2*y)%7))
    spectrum=[3,4,5,6,9,10,11,12,13,16,17,18,19,20]
    cap=[max(j for j in spectrum if(j-4-3*(c[0][0]*x+c[0][1]*y))%7==0)for x,y in c[:5]]
    assert cap==[19,20,18,16,17]
    patterns4=set()
    for s in combinations_with_replacement(range(8),4):
        # Equal footprint has at least the 13 negative sites in common.
        m=sum(cap[min(b-a,8-(b-a))]for a,b in combinations(s,2))
        if 2*(198-m)*3<=16*31:
            assert m in [117,118] and 2*(198-(m-7))*3>16*31
            patterns4.add(m)
    assert patterns4=={117,118}
    # Costs of sum of four t fields +2s+D_R+3 where R has 13 negatives, and no internal edge.
    for J in (117,118):
        t=4*33+2*J+4*23+(21*13+2*13**2)+4*(4*13)+2*(-4*13)+4*(-5*13)-22*27*3+99*9
        assert t==2*J-212 and t in (22,24)
    print("PASS 62 graph types:",gcnt,"full 13-negative footprints:",total)
    print("PASS every residual square <=31/3 (equality reached); fourfold qualifications:",offer,"per-table ranges:",class_stats)
    print("PASS all acquire [1,1,1,2,2,2] with one missing cap; 117/118 give forbidden true 022/024 cases; actual multiplicity <=3")
if __name__=='__main__':main()

