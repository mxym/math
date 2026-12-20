"""Print the complete price/link split by left RREF plane, without treating cap hits as proofs."""
from collections import Counter
from replay_certificates import unpack
O,P,S=unpack();n=Counter(v[0]for v in O);k=Counter(v[0]for v,j in zip(O,P)if j[-1]>0);other=Counter(t[1]for b in S.values()for t in b)
assert n==k+other
print('plane : total, strict_price, certified_empty_link')
for j in range(57):
 if n[j]:print(j,n[j],k[j],other[j])
print('TOTAL',sum(n.values()),sum(k.values()),sum(other.values()))
