from itertools import combinations,combinations_with_replacement,product,permutations
from math import comb
def edges(n):return list(combinations(range(n),2))
assert 252-7*16+72==212 and (88+212-72)//4==57 and 99+57-110==46
cases=set()
for e,u,a,v in product(range(0,17,4),range(4),range(49),range(3)):
 if e!=2*a+8:continue
 # v=0 no exception in O, v=1 positive P, v=2 negative M
 pmax=int(v==1);mmin=-9-int(v==2);twop=a-2*u;twom=2*e-2*u-3*a-36
 if twop>2*pmax or twom<2*mmin:continue
 assert v and twop==2*pmax and twom==2*mmin
 cases.add((e,u,v))
pairs=edges(3);allL=set();ksets={}
for E in combinations_with_replacement(range(3),4):
 if max(E.count(i)for i in range(3))>2:continue
 for z in (1,2,3):
  rem=[i for i in (1,2,3)if i!=z]
  if E[0]==E[z]or E[rem[0]]==E[rem[1]]:continue
  for flags in product(range(2),repeat=3):
   if any(flags[i]for i in E):continue
   u=sum(flags);allL.add(u);assert u<2
   if u:assert sorted(E.count(i)for i in range(3))==[0,2,2]
   for x in range(3):
    k=sum(x in pairs[i]for i in E);h=sum(flags[i]for i in range(3)if x in pairs[i])
    if k<3+h:continue
    assert k in (3,4)and h==0
    if k==3:assert sorted(E.count(i)for i in range(3))==[1,1,2]and not u
    ksets.setdefault(u,set()).add(k)
assert allL=={0,1} and ksets=={0:{3,4},1:{4}}
assert {(e,u,v)for e,u,v in cases if u in allL}=={(8,0,2),(12,1,2),(12,0,1),(16,1,1)}
for zz in ((0,1),(0,2)):
 full=[(2*i,2*i+1)for i in range(7)if not(set(zz)&{2*i,2*i+1})]
 k4=set()
 for a,b in combinations(full,2):
  for t in product(range(2),repeat=2):
   k4.add(tuple(sorted((tuple(sorted((a[t[0]],b[t[1]]))),tuple(sorted((a[1-t[0]],b[1-t[1]])))))))
 k3=[(x,y,v,bs) for edge in full for x,y in permutations(edge)for other in full if other!=edge for v in other for bs in range(2)]if zz!=(0,1)else[]
 assert (len(k4),len(set(k3)))==((30,0)if zz==(0,1)else(20,160))
print('PASS four complete (e,u,exception) profiles; k=3/4 flags and 30 or 20+160 marked capacities')
