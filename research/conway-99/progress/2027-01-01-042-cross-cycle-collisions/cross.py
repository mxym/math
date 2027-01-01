from itertools import permutations,combinations,product
from collections import Counter
di=[tuple((c+s*i)%6 for i in range(6))for c in range(6)for s in(1,-1)]
ps=list(permutations(range(6)))
def transpose(E):
 return tuple(sum((E[j]>>i&1)<<j for j in range(6))for i in range(6))
def orb(E,f,g):
 return tuple(sum(1<<g[k]for k in range(6)if E[f[i]]>>k&1)for i in range(6))
def graph(E):
 F=transpose(E)
 return [1<<((i-1)%6)|1<<((i+1)%6)|(m<<6)for i,m in enumerate(E)]+[1<<(6+(i-1)%6)|1<<(6+(i+1)%6)|m for i,m in enumerate(F)]
def run():
 done=set();A=set();rr=[];st=Counter()
 for p in ps:
  for q in ps:
   if all(i!=j for i,j in zip(p,q)):A.add(tuple((1<<i)|(1<<j)for i,j in zip(p,q)))
 for E in sorted(A):
   if E in done:continue
   O={orb(V,f,g)for V in (E,transpose(E))for f in di for g in di};done|=O
   N=graph(E)
   if any((N[i]&N[j]).bit_count()+(N[i]>>j&1)>2 for i,j in combinations(range(12),2)):continue
   rr.append((E,O));st[1]+=len(O)
 assert (len(A),len(rr),st[1])==(67950,7,474);print('REG',len(A),len(rr),st,flush=True);return rr
if __name__=='__main__':run()
