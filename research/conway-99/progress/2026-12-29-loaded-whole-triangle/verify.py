from itertools import product
for k in range(9): assert k<=1+int(k>=2)+max(k-2,0)
states=0
for bits in product((0,1,2),repeat=3): # non-double / double load<2 / double load>=2
 h=bits.count(2);T=h if min(bits)>0 else 0
 assert h-T<=2*bits.count(0)
 states+=1
for g in range(0,2773,2):
 assert 4*(3094-g)-6930+9*(g//2-693)==g//2-791
 for R in [max(0,2674-g),max(0,2674-g)+1,6*693]:
  assert 2*(g//2-791-R)+3*R==g+R-1582>=1092
assert (546+2)//3==182
print('PASS: nine edge loads,',states,'triangle statuses and 1,387 even g; 2T+3R>=1092; R=0 gives 546 edges in at least 182 triangles.')
