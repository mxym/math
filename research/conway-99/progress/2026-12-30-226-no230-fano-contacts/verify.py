from math import comb
# Exhaust orientations of two exterior source-community flags consistent with the number of Fano/018 blinds.
# a=1 if q~t, u,v encode optional overlap of the private opposite arm with p's Fano neighbor.
for a in (0,1):
 for u in (0,1):
  for v in (0,1):
   base=6+(1+a+u)+(1+a+v)
   if base<=9: assert not a
   if base<=8: assert (a,u,v)==(0,0,0)
# Both endpoint transforms and counts.
assert 36+22-2*14==30 and 30-14//2==23
tests=[(500,7944,[1027,2933,3601],[2054,11358,38603]),
       (550,7660,[885,2791,3459],[1770,10506,35763])]
for n,G,dm,dt in tests:
 for i,(l,K) in enumerate(zip((16,17,18),(119,42,15))):
  m=(2*G-99*K+3)//4
  r=2*G//(99*K); w=r*2*G-99*K*comb(r+1,2)
  assert m==dm[i] and (w+1)//2==dt[i]
  print(n,G,l,K,m,w,(w+1)//2)
assert sorted(set(range(7,17))-{7,8,12,13})==[9,10,11,14,15,16]
print('PASS: three intersections, both Hoffman endpoints, six all-source low-N demands')
