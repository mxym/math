from itertools import combinations as C, combinations_with_replacement as CW, product
from math import comb
for e in [0,1]:
 rows=[]
 for a,c,g in product(range(4,22),range(4,12),range(8)):
  b=11-e-c-g;R=33-(11-e-g)-2*a
  if not 0<=b<=a:continue
  if 3*a-2*b>comb(c,2)-max(0,c-6) or 3*a>comb(c+b,2)-max(0,c+b-6) or 3*a>(5-e)*c+b:continue
  if any(R<4*x+2*y-comb(x+y,2)for x in range(e+g+1)for y in range(b+1)):continue
  rows.append((a,b,c,g))
 assert all(a-c<=2 for a,b,c,g in rows)
 if e:assert {(a,b,c)for a,b,c,g in rows if a-c==2}=={(6,6,4)}
 print('active-mate',e,'types',len(rows),'upper a-c',{c:max(a-c for a,b,cc,g in rows if cc==c)for c in sorted({r[2]for r in rows})})
assert 4*21-2*33-(10+2*2)==4 and 33-4*4==17 and 2*21-4*6==18
# Designate a K4, and sort the 4 rows of its cross-neighborhoods.
E=list(C(range(4),2));PS=list(CW(range(16),4));pcs=[i.bit_count()for i in range(16)]
mx=0;count=0
for R in range(64):
 edges=[(i,j)for k,(i,j)in enumerate(E)if R>>k&1];r=len(edges)
 ds=[sum(v in e for e in edges)for v in range(4)]
 et=[sum((b>>i&1)and(b>>j&1)for i,j in edges)for b in range(16)]
 t0=sum(all(p in edges for p in C(Q,2))for Q in C(range(4),3))
 for M in PS:
  if 6+r+sum(pcs[b]for b in M)!=17:continue
  if any(d+sum(b>>v&1 for b in M)<3 for v,d in enumerate(ds)):continue
  T=4+t0+sum(et[b]for b in M)+sum(pcs[a&b]for a,b in C(M,2))
  mx=max(mx,T);count+=1
assert 15*15*27>17**3  # no K4-free graph on 17 edges can have 15 triangles
assert mx==15 and count>0
print('8 vertices, 17 edges, min degree 3: rooted boards',count,'maximum triangles',mx)
print('PASS')
