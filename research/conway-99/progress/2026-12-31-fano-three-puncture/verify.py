from collections import Counter
from itertools import product
p=list(range(1,8)); W=[]
for a in product((0,1),repeat=7):
  n=0
  for x,u in zip(p,a):
    if u:n^=x
  if not n:W.append(a)
assert len(W)==16
weights=Counter(); eligible=Counter()
for a,b in product(W,repeat=2):
    T=[[((a[i-1]^b[j-1])*(2-(i&j).bit_count()%2))for j in p]for i in p]
    rs=[sum(row)for row in T];cs=[sum(row)for row in zip(*T)];wt=sum(rs);weights[wt]+=1
    if wt not in (30,34) or max(rs+cs)>6:continue
    assert wt==34 and sorted(rs)==sorted(cs)==[4]*4+[6]*3
    ab=sum(s for s,q in zip(a,rs)if q==4);bb=sum(s for s,q in zip(b,cs)if q==4)
    assert min(ab,bb)+min(4-ab,4-bb)==2
    eligible[ab,bb]+=1
assert weights=={0:2,30:28,32:42,34:56,36:56,38:42,40:28,70:2}
assert eligible=={(1,3):28,(3,1):28}
print('PASS: 256 Fano shore words, 14 absent; 56 three-blind candidates, 28+28 opposite low-bit matches; all excluded.')
