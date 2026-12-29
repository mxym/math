from itertools import product
valid={22-s for s in range(1,23) if s*(s-7)>=0 and (s-7)*(s-11)>=0}
seen=set()
for p,m in product(range(8),repeat=2):
 t=3*(p+m)-6
 if not 0<=t<=15 or min(p,m)>=2 or (min(p,m)==1 and max(p,m)>3):continue
 a,b=sorted((t+p,t+m))
 if a not in valid or b not in valid:continue
 seen.add((a,b,t,min(p,m),max(p,m)))
expected={(0,2),(1,1),(3,6),(4,5),(6,10),(7,9)}
assert {(a,b)for a,b,*_ in seen}==expected
assert {v for v in seen if v[0]%7==v[1]%7==1}=={(1,1,0,1,1)}
assert not any(8 in (a,b) for a,b,*_ in seen) and 414-1-22*15==83
print('PASS six possible unordered intersections:', sorted(expected),'; native third only (1,1) across the shores.')

assert 7*15==105 and 105+2<414
