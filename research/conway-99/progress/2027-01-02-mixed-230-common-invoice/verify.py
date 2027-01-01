from itertools import permutations,combinations
def test():
 F=(1,1,-1,0);D=(1,1,0,-1);n=0
 for seq in permutations(range(4)):
  T=seq[:2];g=[0]*4;k=[0]*4
  for i,j in enumerate(seq):g[j],k[j]=F[i],D[i]
  if set(T)=={0,1}:continue
  r1=3+7*sum(F[t]for t in T);r2=5+7*sum(D[t]for t in T)
  c1=4+7*sum(g[:2]);c2=4+7*sum(k[:2]);n+=1
  for x in (-4,-2,-1,1,2,4):
   y,z=r1-x,c1-x;w=r2-z
   if y not in (-4,-2,-1,1,2,4)or max(abs(z),abs(w))>4 or y+w!=c2:continue
   hits=[i for i in range(4)if F[i]*g[i]]
   # Z positive graph is edgeless on the whole heavy-pair side.
   assert len(hits)>abs(x) or any(x*F[i]*g[i]<0 for i in hits) or any(F[i]!=F[j]for i,j in combinations(hits,2))
 assert n==20
 print('PASS: 20 distinct-mark cross-type relabellings, zero compatible cross-tables.')
if __name__=='__main__':test()
