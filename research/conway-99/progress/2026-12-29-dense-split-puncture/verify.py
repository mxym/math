from itertools import combinations
from fractions import Fraction
def v():
 for n,allowed in [(30,[0,1]),(44,[0,1,2])]:
  live=[]
  for t in range(20):
   if (2+7*t)**2>18*n:continue
   ns={n+18-2*abs(j) for j in (2+7*t,2-7*t)}
   if any(j<14 or j in {16,24} for j in ns):continue
   live.append(t)
  assert live==allowed
 for k in range(6):
  words=list(range(1<<k))
  assert max((a^b).bit_count()for a in words for b in words if a.bit_count()==b.bit_count())<=4
 for a in combinations(range(6),4):
  for n in (3,4):
   for b in combinations(range(6),n):assert set(a)&set(b)
 assert 4*6-17==7 and 30+22-2*14==24 and 30+20-2*14==22
 assert 25-20==5 and 2*(11-5)+10==22 and 30+18-2*9==30
 print('PASS 30/44 syndrome bins, six-point edge intersections, all omitted equal-weight words of lengths 0..5, 020/022 translation.')
if __name__=='__main__':v()
