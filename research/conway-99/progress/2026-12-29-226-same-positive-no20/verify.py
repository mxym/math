from itertools import combinations,product
from math import comb
N=26;adj=[set()for _ in range(N)]
def ed(i,j):adj[i].add(j);adj[j].add(i)
P={0,1};H={2,3};L=set(range(4,8));U={*range(12,16),*range(16,21)};V={*range(8,12),*range(21,26)}
for p,h in product(range(2),range(2)):
 leaf=4+2*p+h;ed(p,2+h);ed(p,leaf);ed(2+h,leaf)
for i in range(4):ed(2,8+i);ed(3,12+i);ed(8+i,12+i)
assert len(U)==len(V)==9 and len(P|H|L|U|V)==26
groups=[[(p,x)for p in P for x in U|V],[(p,x)for p in P for x in L if x not in adj[p]],[(p,x)for p in H for x in U|V],[(p,x)for p in H for x in L if x not in adj[p]],list(combinations(L,2)),list(combinations(U,2))+list(combinations(V,2)),list(product(U,V))]
res=[sum(2-int(j in adj[i])-len(adj[i]&adj[j])for i,j in g)for g in groups];w=[10,-10,2,-8,-5,-10,5]
assert res==[56,4,56,4,8,132,158] and sum(a*b for a,b in zip(res,w))==30
ct=[]
for grp,total in enumerate([3,5,4]):
 vv=[]
 for a in range(total+1):
  for b in range(total-a+1):
   if grp==0 and a*b:continue
   l=total-a-b
   score=5*a*b-10*(comb(a,2)+comb(b,2))-5*comb(l,2)
   score+=[10*(a+b-l),2*(a+b)-8*l,0][grp];vv.append(score)
 assert max(vv)==0;ct.append(len(vv))
print('PASS',len(set(tuple(sorted((i,j)))for g in groups for i,j in g)),'marked unordered pairs;',res,'gives +30; all',ct,'local score lists have maximum zero')
