from itertools import product,combinations
# Each edge on a positive 125 shore has no equal, nonzero y signs.
E=[(a,b) for a,b in product((-1,0,1),repeat=2) if not a==b!=0]
for e,f in product(E,repeat=2):
 if sum(e+f)>=2:
  assert sorted(e)==sorted(f)==[0,1] and (41+22-14*sum(e+f)-33)//2<2
assert 21*4+2*16 +25+22-2*(7*8+2*4)==35
assert all(25+22+21*3+2*9-14*ed+2*(7*(-6)+2*3)<44 for ed in [1,2,3])
A={(0,)*5}|set(product((-1,1),repeat=5))|{tuple((v if i==j else 0)for i in range(5))for j in range(5)for v in(-2,2)}
literal={a for a in product(range(-2,3),repeat=5) if len(set(x%2 for x in a))==1 and all(abs(x)+abs(y)<=2 for x,y in combinations(a,2))}
assert literal==A and len(A)==43
ok=0
for a,b in product(A,repeat=2):
 if tuple(x+y for x,y in zip(a,b))not in A:continue
 ok+=1
 if all(a) and all(b):assert sum(x!=y for x,y in zip(a,b))>=4
 if 2 in map(abs,a) and 2 in map(abs,b):assert all(x==-y for x,y in zip(a,b))
 if 2 in map(abs,a) and all(b):assert sum(x*y for x,y in zip(a,b))==-2
print('PASS: 49 oriented edge records; 43 vectors;',ok,'allowed ordered pairs; field defect arithmetic.')
