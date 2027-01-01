"""Exact finite checks. Zhang, Yongxian.  No third-party dependency."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random

def b(n,t):
    a,r=divmod(t,n)
    return (n-r)*comb(a,2)+r*comb(a+1,2)
slack=[306-e-90-b(18,2*e)-b(36,108-4*e)-b(39,108+2*e) for e in range(28)]
assert slack[14]==2 and max(slack[15:])<0
gaps=[]
for e in range(15):
    t=Q(16,7)
    m=54+4*e
    c=1-Q(m,126)
    assert 0<=c<=Q(4,7) and (t-c)/5 >= (8-t)/22
    w=306-e-90-b(18,2*e)-b(39,108+2*e)
    S=81*36-36*(108-4*e)+4*(108-4*e+2*w)
    upper=Q(938952+8262*m+243*S,63**3)
    lower=8+c**3+(t-c)**3/25+(8-t)**3/484
    gaps.append(lower-upper)
assert min(gaps)>0 and gaps.index(min(gaps))==14
# Literal traces on symmetric zero-diagonal graphs with variable triangle counts.
rng=Random(236)
for density in (0,1,2,4,6):
    n=36
    T=[[0]*n for _ in range(n)]
    for i,j in combinations(range(n),2):
        T[i][j]=T[j][i]=int(rng.randrange(6)<density)
    tr=lambda X:sum(X[i][j]*X[j][k]*X[k][i] for i in range(n) for j in range(n) for k in range(n))
    h=[[27*(i==j)-9*T[i][j]+1 for j in range(n)] for i in range(n)]
    m=sum(map(sum,T))//2
    assert tr(h)==938952+8262*m+243*sum(sum(row)**2 for row in T)-729*tr(T)
# Root to all other coordinates of a clean C6, with pair multiplicities
# recovered as A^2 codegree less the root-domain contribution.
K=range(6)
N=[{(i-1)%6,(i+1)%6} for i in K]
D=[{i,j} for i,j in combinations(K,2) for _ in range(2-int(i in N[j])-len(N[i]&N[j]))]
L=[{i} for i in K for _ in range(6)]
slots=N+D+L+[set() for _ in range(39)]
assert len(D)==18 and len(slots)==99 and all(sum(i in row for row in slots)==14 for i in K)
a=[(-1)**i for i in K]+[0]*93
g=[(a[next(iter(row))] if 24<=v<60 else 0) for v,row in enumerate(slots)]
twob=[g[v]-sum(a[j] for j in row) for v,row in enumerate(slots)]
assert sorted(twob)==[-2]*6+[0]*87+[2]*6
assert sum(x*x for x in twob)==4*12
print('PASS 28 edge budgets; 15 cubic gaps, minimum at e=14:',min(gaps))
print('PASS five entrywise cube traces; 99-site residual obstruction has norm 12')

