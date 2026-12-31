"""Incompatible native octad diagrams, exact integer replay."""
from pathlib import Path
from itertools import combinations, product
import json
assert __debug__
I=range(16)
def at(m,i):return m>>i&1
def pair(i,j):
    if i>j:return pair(j,i)
    if i==j:return 22
    if j<8:return 1 if i//4==j//4 or i%4==j%4 else 8
    if i>=8:return 1 if i//4!=j//4 else 8
    # The left B hand sees K mask 195 = L0,L1,R2,R3; the right sees its complement.
    return 1 if at(195,i)^(j>=12) else 8
U=[[pair(i,j) for j in I] for i in I]
H=[[(9*v-44)//7 for v in row] for row in U]
K={0:17}
K.update({1<<i|16<<j:1 if i==j else 6 for i,j in product(range(4),repeat=2)})
K.update({a|16*(15^a):1 for a in range(16) if a.bit_count()==2})
B={0:17,15:3,240:3}
for i,j in combinations(range(8),2):B[1<<i|1<<j]=5 if i//4==j//4 else 1
assert sum(B.values())==sum(K.values())==99
X=[a|(b<<8) for a,b in product(K,B)]
assert len(X)==713
def flag(*s):
    a=sum(1<<i for i in s)
    return [int((m&a)==a) for m in X]

eq=[([int((m&255)==u) for m in X],v) for u,v in K.items()]
eq.extend(([int((m>>8)==u) for m in X],v) for u,v in B.items())
eq.extend((flag(i,j),U[i][j]) for i,j in product(range(8),range(8,16)))
assert len(eq)==118
rows=eq+[([-x for x in col],-b) for col,b in eq]
for i,j,k in combinations(I,3):
    if i<8<=k and U[i][j]==U[i][k]==U[j][k]==8:
        col=flag(i,j,k)
        rows.extend([(col,4),([-v for v in col],-3)])
assert len(rows)==396
cuts,price=json.loads(Path(__file__).with_name('kb.json').read_text())
for k,d in cuts:
    assert k in I and len(d)==16 and d[k]==0 and all(type(z)==int for z in d)
    bound=sum(d[i]*d[j]*(27*H[i][j]+H[k][i]*H[k][j]+18*(U[k][i]+U[k][j])-88)
              for i in I for j in I)
    rows.append(([81*at(m,k)*sum(at(m,i)*d[i] for i in I)**2 for m in X],bound))
weights=[0]*len(X);cost=0
for i,w in price:
    assert 0<=i<len(rows) and type(w)==int and w>0
    col,r=rows[i]
    weights=[x+w*y for x,y in zip(weights,col)]
    cost+=w*r
assert min(weights)>=0 and cost<0
print("PASS",len(X),"columns,",len(cuts),"anchor tests,",len(price),"terms; deficit",-cost)
