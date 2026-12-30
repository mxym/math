from itertools import permutations,combinations,product
from collections import Counter
from pathlib import Path
import json
D=Path(__file__).parent
N=range(5);NS=[[j for j in N if j!=i]for i in N];perm=list(permutations(N));de=[p for p in permutations(range(4))if all(i!=j for i,j in enumerate(p))]
arc=[(i,j)for i in N for j in NS[i]]
def charts():
 maps={}
 for p in perm:
  for i in N:
   old=p[i]
   for v in range(9):
    for rev in (0,1):
     h=de[v];h=tuple(h.index(j)for j in range(4))if rev else h
     maps[p,i,v,rev]=de.index(tuple(NS[i].index(p.index(NS[old][h[NS[old].index(p[j])]]))for j in NS[i]))
 seen=set();out=[]
 for f in product(range(9),repeat=5):
  if f in seen:continue
  orb={tuple(maps[p,i,f[p[i]],rev]for i in N)for p in perm for rev in (0,1)}
  assert not (orb&seen);seen.update(orb);out.append(f)
 assert len(seen)==59049
 return out
# A fixed point of p means a center adjacent to the noncenter, with no labels there.
Q=[]
for p in perm:
 b=sum(1<<arc.index((i,j))for i,j in enumerate(p)if i!=j);me=sum(1<<i for i,j in enumerate(p)if i==j)
 t=[None if i==p[i]else(NS[i].index(p.index(i)),NS[i].index(p[i]))for i in N]
 Q.append((b,me,t))
def check(f,price):
 allow=[(b,m,t)for b,m,t in Q if all(t[i]is None or de[f[i]][t[i][0]]!=t[i][1]for i in N)]
 ub=[4 if b.bit_count()>=3 else 6 if b else 2 for b,m,t in allow]
 eq=[[1]*len(allow)];rhs=[94]
 for i in N:eq.append([m>>i&1 for b,m,t in allow]);rhs.append(14)
 for i,j in combinations(N,2):eq.append([(m>>i)&(m>>j)&1 for b,m,t in allow]);rhs.append(2)
 for i in N:
  for u,v in product(range(4),repeat=2):
   if de[f[i]][u]==v:continue
   eq.append([int(t[i]==(u,v))for b,m,t in allow]);rhs.append(6 if u==v else 7)
 A=eq+[[-e for e in a]for a in eq];R=rhs+[-r for r in rhs]
 for k,(a,c)in enumerate(arc):
  for l,(e,h)in enumerate(arc[:k]):
   if len({a,c,e,h})!=4:continue
   vv=[b>>k&b>>l&1 for b,m,t in allow]
   A.extend([vv,[-i for i in vv]]);R.extend([8,-1])
 w,g=price;assert all(type(j)==type(a)==int and 0<=j<len(A) and a>0 for j,a in w)
 actual=sum(min(0,sum(a*A[j][i]for j,a in w))*u for i,u in enumerate(ub))-sum(a*R[j]for j,a in w)
 assert actual==g and g>0
 return len(allow),len(w),g
def main():
 cases=charts();p=json.loads((D/'prices.json').read_text());assert len(cases)==len(p)==324
 stats=[check(f,p[str(i)])for i,f in enumerate(cases)]
 print('PASS 59049 transition systems ->',len(cases),'classes -> 0;',sum(n for n,t,g in stats),'cycle-cover columns;',sum(t for n,t,g in stats),'terms;',sum(t==1 for n,t,g in stats),'single-row certificates; min gap',min(g for n,t,g in stats))
if __name__=='__main__':main()
