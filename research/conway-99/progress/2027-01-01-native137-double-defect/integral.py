from fractions import Fraction as R
from math import ceil,floor
from itertools import product
from pathlib import Path
import sys,json
def rows(N,f):
 r=2-2*f
 maxD=(21700*N-14992136-25064*r)//4753
 for D in range(maxD+1):
  zlo=ceil(R(174014,539)+R(339,539)*(691-N)+R(349,1078)*r+R(7,44)*D)
  zhi=floor(R(1471401221,4556167)-R(1035008,4556167)*(691-N)-R(865773,1301762)*r-R(2643,92983)*D)
  for U in range(zlo,zhi+1):
   dupper=floor(R(794288,105693)-R(1035008,105693)*(692-N)-R(288591,10066)*r-R(92983,2157)*(U-323)-R(881,719)*D)
   Il2base=R(3264557,105693)+R(2107009,105693)*(692-N)+R(584187,10066)*r+R(186929,2157)*(U-323)+R(1858,719)*D
   for d in range(min(D,dupper)+1):
    # joint tariff Q,L; L=2d
    if 4753*D+588*d>21700*N-14992136-25064*r:continue
    ilo=max(0,ceil(Il2base)+2*d,20+D+ceil((R(155340107+263251*r-222855*N)+R(222855*343*2*d,29714))/52283))
    for M in range(max(0,2*d-D),d+1):
     for a in range(min(M,d//2)+1):
      # each receipt has at most 3 missing positive pairs
      for b in range(max(0,(M-a+1)//2),min(a,M-a,d-2*a)+1):
       cap2=2*((a*(a-1)//2+b*(b-1)//2)//2)
       iu=min(D-M+a+cap2,2*(d-a-b)+cap2)
       if ilo<=iu:yield N,f,U,D,d,M,a,b,ilo,iu
answers=[];excluded=[]
for f,start in enumerate([695,693,690,688,685,683,681,679,676]):
 for n in range(start,[702,700,698,696,694,691,689,687,684][f]):
  t=next(rows(n,f),None)
  if t:answers.append(n);print('FIRST RELAXED NECESSARY TUPLE',t,flush=True);break
  excluded.append((f,n));print('EXCLUDED',f,n,flush=True)


assert answers==[699,697,695,693,690,688,685,683,681]
assert len(excluded)==41, len(excluded)
