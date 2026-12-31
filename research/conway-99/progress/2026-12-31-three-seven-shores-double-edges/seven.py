from itertools import combinations,permutations
E={(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(1,5),(3,5),(2,6),(4,6),(5,6)}
def generate():
 known={tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in E)) for p in [(0,)+q for q in permutations(range(1,7))]}
 blk=list(combinations(range(1,7),2));cnt=0
 for nb in combinations(range(1,7),4):
  for h in combinations(blk,7):
   ed=tuple(sorted(tuple((0,i) for i in nb)+h));g=[0]*7
   for i,j in ed:g[i]|=1<<j;g[j]|=1<<i
   if [v.bit_count() for v in g]!=[4]+[3]*6:continue
   if any((g[i]&g[j]).bit_count()>2-(g[i]>>j&1) for i,j in combinations(range(7),2)):continue
   assert ed in known,ed;cnt+=1
 assert cnt==len(known);return cnt
if __name__=='__main__':print('labelled degree-4-centered seven graphs',generate())
