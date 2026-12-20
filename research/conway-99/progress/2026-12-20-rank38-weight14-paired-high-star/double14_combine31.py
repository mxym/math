from itertools import combinations,permutations,product
from double14 import I,graph,cap
S=graph(7,I);L=(1,2,3,4,5,5,6,6)
def gen(t):
 if not t:yield ();return
 x=t[0]
 for j in t[1:]:
  if L[x]==L[j]:continue
  for m in gen(tuple(k for k in t[1:]if k!=j)):yield ((x,j),)+m
C=[tuple(next(b if a==k else a for a,b in m if k in(a,b))for k in range(8)) for m in gen(tuple(range(8)))];cidx={s:i for i,s in enumerate(C)}
D=list(permutations(range(4)));di={s:i for i,s in enumerate(D)}
grp=[]
for p in permutations(range(1,7)):
 q=(0,)+p
 if any((S[i]>>j&1)!=(S[q[i]]>>q[j]&1)for i,j in combinations(range(7),2)):continue
 for a,b in product(range(2),repeat=2):
  x=tuple(L.index(q[v])+(int(k%2!=(a if v==5 else b)) if v>=5 else 0)for k,v in enumerate(L))
  assert len(set(x))==8
  inv=tuple(x.index(j)for j in range(8));act=[cidx[tuple(x[m[inv[j]]]for j in range(8))]for m in C]; tail=x[4:];grp.append((act,tuple(j-4 for j in tail)))
def main():
 seen=set();o=[]
 for i,j,k in product(range(78),range(78),range(24)):
  if (i,j,k)in seen:continue
  ob=set()
  for ai,u in grp:
   for bi,v in grp:
    w=tuple(v[D[k][u.index(z)]]for z in range(4));ob.add((ai[i],bi[j],di[w]));ob.add((bi[j],ai[i],di[tuple(w.index(z)for z in range(4))]))
  assert (i,j,k)==min(ob);seen|=ob;o.append((i,j,k,len(ob)))
 assert(len(seen),len(o))==(146016,546)
 open('double14-wing31-reps.tsv','w').write(''.join(' '.join(map(str,r))+'\n'for r in o))
if __name__=='__main__':main()
