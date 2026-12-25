from itertools import combinations,combinations_with_replacement as cwr
T=[set(x)for x in combinations(range(5),3)]
for a,b in combinations(T,2):
 if len(a&b)<=1:assert len(a&b)==1 and len(a|b)==5
assert not any(all(len(x&y)<=1 for x,y in combinations(q,2))for q in combinations(T,3))
samples=list(cwr(range(1,5),5));pair=[]
for P in samples:
 for N in samples:
  if sum(P)!=sum(N):continue
  f=P.count(1)+N.count(1);X=40-sum(P);Cmin=P.count(4)+N.count(4)
  if max(P.count(1),N.count(1))>2:continue
  if 5*X+f+Cmin>143:continue
  if P.count(1)==2 and(2 not in N or max(N)>3):continue
  if N.count(1)==2 and(2 not in P or max(P)>3):continue
  assert f<=2
  if X==28 and P.count(1)==2:pair.append((P,N))
assert pair==[((1,1,3,3,4),(2,2,2,3,3))]
print('PASS at most two light singletons, same shore X>=26; exact X28 endpoint profile.')
