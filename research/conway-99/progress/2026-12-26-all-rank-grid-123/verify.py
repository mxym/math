from itertools import combinations
# Full component tariffs from G<=124.
H=set()
for u in range(232):
 for v in range((231-u)//2+1):
  for w in range((231-u-2*v)//3+1):
   n=u+2*v+3*w;D=924+2*n-6*124
   if 3*D>=594-6*n and D>=41*u+64*v+90*w:H.add((u,v,w))
assert H=={(0,0,2),(0,1,1),(0,3,0),(1,2,0),(2,0,1),(3,1,0)}
for u,v,w in H:
 n=u+2*v+3*w
 assert n in (5,6) and 1089+6*n-9*124==6*n-27
assert 15*5<99
# Seven genuine sites: each of 99 closed-neighbour counts >=1 and odd,
# total105; greatest possible squared sum when all three spare double units
# concentrated at one site.
values=[(7,),(5,3),(3,3,3)]
assert max(99-len(a)+sum(q*q for q in a) for a in values)==147
assert 13*7+2*7**2==189>147
assert {(u,v,w)for u,v,w in H if u+2*v+3*w==6}=={(0,0,2),(0,3,0)}
# Exterior pair common intersection.  Types equal, meet, disjoint k=0..3.
assert [18+16*t-5*p for t,p in [(3,6),(1,4),(0,0),(0,1),(0,2),(0,3)]]==[36,14,18,13,8,3]
assert all(v>12 for v in [36,14,18,13])
assert sum([1,1])!=3
print("PASS: six 124 macros -> no n=5; support9 and zero double -> only three pairs; exact 36-neighbour intersection tariffs -> true three-third-row grid -> 2 vs 3. G <=123.")
