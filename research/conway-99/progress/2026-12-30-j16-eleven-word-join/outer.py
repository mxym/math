from itertools import combinations,permutations,product
from functools import lru_cache
def pos(a,b):return max(a,b)*(max(a,b)-1)//2+min(a,b)
def mask(s):return sum(1<<pos(a,b)for a,b in combinations(s,2))
def induce(g,P):return sum((g>>pos(a,b)&1)<<pos(i,j)for j,b in enumerate(P)for i,a in enumerate(P[:j]))
def embed(g,P):return sum((g>>pos(i,j)&1)<<pos(a,b)for j,b in enumerate(P)for i,a in enumerate(P[:j]))
U=[0,1,4,5,6,7];V=[0,1,2,3,8,9];E=list(range(2,10));ext=[0,1,8,9,10,11,12,13,14,15]
def six(P):return {mask(A)|mask(set(P)-set(A))for A in combinations(P,3)}
def run():
 T={g for a in six(U)for b in six(V)if (a^b)&1==0 for g in[a|b]}
 big=set()
 for g in (0,6402816,31965120,33150580):
  for p in permutations(E):big.add(embed(g,p))
 sc=mask(U)|mask(V);ov=sc&mask(E);D={t:[]for t in set(g&ov for g in big)}
 for g in big:D[g&ov].append(g)
 G={a|b for a in T for b in D.get(a&ov,())};print('raw',len(T),len(big),len(G),flush=True)
 # Actual six-word native relations apply also to the four other exterior labels.
 for P in(U,V):
  G={g for g in G if good(g,P)}
 # Sum mod2 for all three words: each exterior station label has even singleton degree to every binary word.
 for P in(U,V,E):
  G={g for g in G if all(sum(g>>pos(i,j)&1 for j in P if i!=j)%2==0 for i in range(10))}
 # The zero-sum closure of any additional real relation of the 8 word is optional; keep all such overcollections.
 perms=[list(range(2))+[j for k in range(4)for j in ((2+2*k+b[k]),(3+2*k-b[k]))]for b in product(range(2),repeat=4)]
 H={min(induce(g,p)for p in perms)for g in G}
 print('labeled',len(G),'canon',len(H),flush=True)
 return H
def good(g,P):
 a=P[0];left={a}|{b for b in P if a!=b and g>>pos(a,b)&1};right=set(P)-left;assert len(left)==len(right)==3
 return all(sum((g>>pos(i,j)&1)*(1 if j in left else -1) for j in P if j!=i)==2*(int(i in left)-int(i in right))for i in range(10))
if __name__=='__main__':
 print('\n'.join(str(g)for g in sorted(run())))

