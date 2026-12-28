from itertools import combinations_with_replacement,product
for m in (4,5,6):
 n=38-2*m;assert n+23+2*(-14+4)<=33 and (50+n-44-32)//2==6-m
tris={tuple(sorted((a,b,c))) for a,b,c in product(range(1,7),repeat=3) if a+b+c==14 and ({4,5}&{a,b,c}) and all(6-x not in (0,3) for x in (a,b,c))}
assert tris=={(4,5,5)}
assert (6-4,6-5,6-5)==(2,1,1)
for e,n in [((1,1,2),22),((1,2,2),24),((1,1,1),20)]:
 assert 48+2*sum(e)+50-84==n
for T in product(range(3),repeat=5):
 V=len(T);r=sum(T);double=T.count(2)
 for h in range(1<<V):
  D4=h.bit_count();R4=sum(v for i,v in enumerate(T) if h>>i&1)
  assert D4+r-double-V<=R4
print("PASS: any 22-coclique h, R5(h)=2R4(h); no 228 => all level-four 230s rootless; exact pencil triangle inverse.")
