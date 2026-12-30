"""Direct coordinate check on the full published C,K station populations."""
from itertools import combinations
def audit(Q,kind,expected):
 assert sum(Q.values())==99
 E=[(1<<i)|(1<<j) for i,j in combinations(range(4),2)if kind=='K' or (j-i)%2==1];vectors=set()
 for a in E:
  for b in E:
   if kind=='K'and a&b:continue
   v=tuple((m&a).bit_count()-(m&(16*b)).bit_count()for m in sorted(Q) for _ in range(Q[m]))
   assert sorted(v)==[-1]*14+[0]*71+[1]*14
   vectors.add(min(v,tuple(-e for e in v)))
 assert len(vectors)==expected
def main():
 Q={0:31,**{1<<i|16<<j:3 for i in range(4)for j in range(4)},**{i:3 for i in [85,90,165,170]},**{i:1 for i in [53,83,92,106,154,166,169,197]}}
 audit(Q,'C',8)
 for t in [0,1]:
  q={0:17 if t else 14};q.update({1<<i|16<<j:(1 if i==j else 6)if t else 7 for i in range(4)for j in range(4)if t or i!=j})
  if t:q.update({a|16*(15^a):1 for a in range(16)if a.bit_count()==2})
  else:q[255]=1
  audit(q,'K',3)
 print('PASS: all collision axes genuine in each complete C,K0,K1 profile (8,3,3).')
if __name__=='__main__':main()
