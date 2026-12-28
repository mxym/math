from itertools import combinations,product
from collections import Counter
# Vertex order centre u=0, triangle nodes a=1, alpha=2, leaf b=3.
E={tuple(e) for e in ((0,1),(0,2),(0,3),(1,2))}
nbr=[{b for b in range(4) if tuple(sorted((a,b))) in E} for a in range(4)]
old=(0,1,0,1);D=[3-len(n) for n in nbr];new=[x-y for x,y in zip(D,old)]
assert 4*23+2*(4*(-5)+2*2)==60 and 7*sum(old)+16==30
assert new==[0,0,1,1] and [x-y for x,y in zip(D,new)]==list(old)
stock={}
for a,b in combinations(range(4),2):
    stock[(1<<a)|(1<<b)]=2-int((a,b) in E)-len(nbr[a]&nbr[b])
assert [x for x,n in stock.items() if n]==[9,10,12]
outside=[]
for m in range(16):
    if any(m&s==s and not c for s,c in stock.items()):continue
    for w in (-1,0,1):
        W=-m.bit_count()-w
        if W not in (-1,0,1):continue
        if w==1:assert m==0
        if m.bit_count()>=2:assert w==W==-1 and m in (9,10,12)
        outside.append((m,w,W))
for s,c in stock.items():
    if c:assert c==1 and [(w,W) for m,w,W in outside if m&s==s]==[(-1,-1)]
assert (1+3)-4==0
print('PASS: 60/30 paw exchange; four anchor signs; three distinct two-hit masks; no external positive incident to the paw.')
