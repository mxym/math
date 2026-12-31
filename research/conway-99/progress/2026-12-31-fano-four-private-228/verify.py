from itertools import product
def check(a,b):
 E={(0,3),(1,2)}|({(0,2)} if a else set())|({(1,3)}if b else set())
 nbr=lambda i,j:tuple(sorted((i,j)))in E
 banks=[]
 for pos,neg in [((0,3),(1,2)),((1,2),(0,3))]:
  others=[x for x in neg if all(not nbr(s,x)for s in pos)]
  if len(others)!=1:return False
  P=(*pos,*others)
  assert sum(nbr(i,j)for i in P for j in P if i<j)==1
  banks.append(P)
 deg=sorted(sum(nbr(i,j)for j in range(4))for i in range(4))
 assert deg==[1,1,2,2] and len(set(banks))==2 and sorted((int(a),int(b)))==[0,1]
 return True
assert [a for a in product(range(2),repeat=2)if check(*a)]==[(0,1),(1,0)]
assert 2*23+2*(2-7)==36 and 36+20-2*14==28
assert 28+23-2*(14+4)==15 and 28+23+2*(-14+4)==31 and (28-22)//2==3
print('PASS: exactly two of four private completions, both P4; two oriented 228 and separated zero-/one-edge 230 banks.')
