from itertools import product,combinations
from math import comb
P=[0,1,2,3,4,5,6];Q=list(range(7,14))
e={(p,q)for p in P for q in Q if ((p+1)&(q-6)).bit_count()%2}
N=[{j for j in range(14)if (i,j)in e or (j,i)in e}for i in range(14)]
stats=set()
for p,q in e:
 x=sorted(N[p]-{q});y=[next(iter((N[i]&N[q])-{p}))for i in x]
 far=set(range(14))-{p,q,*x,*y}
 f=[1]*7+[-1]*7
 for raw in product((-1,1),repeat=3):
    for d in product((-2,0,2),repeat=6):
        z=dict(zip(x+y+[p,q]+sorted(far),[*raw,*[-i for i in raw],0,0,*d]))
        dark={v for v in far if z[v]}
        if any(sum(t in dark for t in N[i])>1 for i in x+y):continue
        if any(z[v]*z[i]>0 for v in dark for i in N[v] if i in x+y):continue
        j=sum(z[i]*f[i] for i in range(14))
        assert j and not j%2
        if j<0 or j>6:continue
        j//=2
        V=[f[i]-(3*(i==p)-3*(i==q)-(i in N[p])+(i in N[q])+z[i])//2 for i in range(14)]
        assert V[p]==-1 and V[q]==1 and max(map(abs,V))==1
        assert sum(a*b for a,b in zip(V,f))==7-j
        s=sum(V[i]*V[k]==-1 for i,k in e)
        b=sum(V[i]==V[k]==-1 for i,k in e)
        if j<=2: assert b>=1
        if j==3: assert b>=1 and s>=4 or s>=7
        stats.add((j,b,s))
print('local (angle,internal negative,cross)',sorted(stats))
assert 61*30223-(1976524+292*28-18600*8)==7703
for z,F,h in [(663,26,13),(665,25,28)]:
 lim=(2399*z-(1957891-18600*F+292*(comb(F,2)-h+3*F)))//292
 print('at',z,'free bound',lim,'force',-(-(28*F-6*lim)//4))
print('PASS all restricted signed patterns')
