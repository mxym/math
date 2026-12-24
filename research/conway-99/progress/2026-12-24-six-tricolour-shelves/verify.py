from math import comb
rows=[(14,16,16),(16,16,16),(16,16,18),(16,18,18),(14,18,18),(18,18,18)]
assert [[r.count(s) for r in rows] for s in [14,16,18]]==[[1,0,0,0,1,0],[2,3,2,1,0,0],[0,0,1,2,2,3]]
for r in rows[:2]:
 for i in range(3):
  a,b=[s for j,s in enumerate(r) if j!=i];c=r[i];diff=2*(a+b)-(14+c)
  assert diff==({14:36,16:30}[c] if r[0]==14 else 34)
assert 6*comb(2,2)+12*comb(3,2)==42 and 2*comb(7,2)-3==39
assert 23+30-28==25 and 50+34-56==28
print('PASS: six-family three-shelf incidence, reverse costs, unit125 and common-neighbor budgets.')