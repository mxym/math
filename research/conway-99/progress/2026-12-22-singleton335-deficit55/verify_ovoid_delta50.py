#!/usr/bin/env python3
"""Independent exhaustive ovoid-neighborhood check for the 50+1 signed chamber."""
from itertools import combinations_with_replacement,product,permutations
from collections import Counter
P=((9,-9,-6,6),(-6,-6,9,9),(6,-9,6,9),(-9,6,9,6))
J=((-4,0,-13,13),(0,-4,-13,-13),(13,13,4,0),(-13,13,0,4))
def marked(M,R):
    return [(tuple(s*a%7 for a in z),tuple(s*a%7 for a in w))
            for z,w in zip(R,zip(*M)) for s in (-1,1)]
U=marked(P,((1,3),(1,4),(3,1),(3,6)))
V=marked(J,((0,1),(1,0),(2,2),(2,5)))
for r,R in V:
    sol=[(x,y) for (x,X),(y,Y) in combinations_with_replacement(U,2)
         if all((a+b+c)%7==0 for a,b,c in zip(R,X,Y))]
    assert len(sol)==1
    a,b=sol[0]
    for z in (a,b):
        assert sum(x*y for x,y in zip(r,z))%7==3
    assert all((x+y-6*k)%7==0 for x,y,k in zip(a,b,r))
# Normalize the chosen unpaired x to (1,0) in Q(t,A)=t²+det A.
F=range(7); P1=[(1,i) for i in F]+[(0,1)]
def proj(x,y):return y*pow(x,-1,7)%7 if x else 7
def permM(a,b,c,d):
    return tuple(proj((a*x+b*y)%7,(c*x+d*y)%7) for x,y in P1)
gens=[permM(1,1,0,1),permM(1,0,1,1)]
seen=set();reps=[]
for p in permutations(range(8)):
    if p in seen:continue
    reps.append(p);seen.add(p);todo=[p]
    while todo:
        a=todo.pop()
        for g in gens:
            for h in (tuple(g[k] for k in a),tuple(a[k] for k in g)):
                if h not in seen:seen.add(h);todo.append(h)
assert len(seen)==40320 and len(reps)==14
def dotS(u,v):return 4*(u[0]*v[3]+u[3]*v[0]-u[1]*v[2]-u[2]*v[1])%7
sphere=[(t,(a,b,c,d)) for t,a,b,c,d in product(F,repeat=5) if (t*t+a*d-b*c)%7==1]
assert len(sphere)==2450
D={2,4,5,6}
# No further -1 neighbor of x after the eight y_i have used all sixteen planes.
Z=[(t,z)for t,z in sphere if t in D-{6}]
table={}
def mask(s,k):
    key=(s,k)
    if key not in table:
        table[key]=sum(1<<j for j,(t,z)in enumerate(Z) if (-t+k*dotS(s,z))%7 in D)
    return table[key]
hist=Counter(); ov=Counter()
for ind,pi in enumerate(reps):
    S=[(a*c%7,a*d%7,b*c%7,b*d%7) for (a,b),(c,d) in zip(P1,(P1[j] for j in pi))]
    R=[[dotS(s,t)for t in S]for s in S]
    def rec(aa,remaining):
        i=len(aa)
        if i==8:
            hist[remaining.bit_count()]+=1;ov[ind]+=1;return
        for k in range(1,7):
            if all((1+k*l*R[i][j])%7 in D for j,l in enumerate(aa)):
                rec(aa+[k],remaining&mask(S[i],k))
    rec([],(1<<len(Z))-1)
assert sum(hist.values())==1332 and max(hist)==39 and hist[39]==4
print('PASS: 8 signed singleton-335 quotient pairs; 14 double orbits cover all 40320 permutations.')
print('PASS: 1332 permissible oriented ovoid neighborhoods; maximum remaining',max(hist),'(needed 41).')
print('Orbit occupancies',[ov[i] for i in range(14)])
