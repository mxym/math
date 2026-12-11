#!/usr/bin/env python3
"""Exact N=132, maximum section 48, final flag certificate (stdlib)."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb as C
N=132
DEN=99463
h48={8:(8,1),9:(32,0),11:(16,1),14:(4,1),15:(32,0),16:(60,2),17:(80,1),18:(84,0),19:(48,2)}
ps=[a for a in product(range(3),repeat=7) if any(a) and next(x for x in a if x)==1]
ix={a:i for i,a in enumerate(ps)}
norm=lambda u:tuple(x*next(v for v in u if v)%3 for x in u)
res=[-sum(x*x for x in u[:4])%3 for u in ps]
line=Counter()
for i,a in enumerate(ps):
 for j in range(i+1,len(ps)):
  b=ps[j]
  k=ix[norm(tuple((x+y)%3 for x,y in zip(a,b)))]
  l=ix[norm(tuple((x-y)%3 for x,y in zip(a,b)))]
  if j<k and j<l:
   line[tuple(sorted([res[i],res[j],res[k],res[l]]))]+=1
assert line=={(0,0,0,0):7717,(0,0,1,2):52488,(0,1,1,1):13068,(0,2,2,2):13068,(1,1,2,2):13122}
assert sum(line.values())==DEN
flag_coeff = [0,165871543,56356561,-358306825,12988547,219696,4794681750,76145094,68191959,-660842733,22056019,-2177232,-353259731,128748376,39995052,-370400200,13216744,278535,0,83888354,39872431,-257733722,9834449,78285,-1928139414,109559862,29431502,-231629010,8836243,960108,377997399,37642602,32236040,-227519522,8852051,-166991,605903985,38653884,25295259,-177069944,7292762,-338569,157792988,10621252,24878365,-114162459,5208557,-99506,216593906,15296742,19317491,-82915166,4195274,-173921,-303940579,-8703299,19206754,-2619575,1473884,124907,-97086528,-16513013,16876675,0,1336746,313,206365154,-5195114,12117395,11147931,958934,-217922,0,-8157377,10140803,53189179,-528428,-107014,-21882520,-11304267,8628470,64973174,-1017592,-101843,-31524651,-8625838,6299786,89574679,-1944193,-106065,0,-1059386,3762626,96518590,-2257473,-141383,-12517768,0,2577644,91698154,-2180042,-133666,163520567,447329,1161396,98756241,-2506853,-238692,261164704,2760826,0,90856257,-2299892,-295431,211378547,1432267,-747940,90852560,-2420953,-230673,343322326,-4172178,-1114445,86886421,-2386851,-271010,465990920,-5487898,-1744482,71470614,-1903950,-308921,439354876,-8807798,-1987171,65370289,-1831908,-235542,377659369,-10588268,-2311082,51309720,-1476858,-132166,313906016,-4268847,-3335849,33442056,-961581,-48220,161174468,-3716345,-3630672,13949811,-428442,133127,0,0,-4245024,-8932370,229630,325281,-43395292,-4769869,-4206887,-30481670,839494,478581,-742295158,0,0,-56017209,1466549,861382]
h48_coeff = [0,0,0,0,0,0,0,0,-216628585,0,0,315046473,0,0,286415776,195793278,0,-240187690,-552459242,-932879987]
line_coeff = [-30553,-10042,-4478,4391,0]
V=[]
for hs in combinations_with_replacement(range(20,49),4):
 x,r=divmod(sum(hs)-N,3)
 if r or not 0<=x<=19 or any(not 0<=h-x<=45 for h in hs):continue
 if x==19 and hs!=(47,47,47,48):continue
 g=tuple(sorted(h%3 for h in hs))
 if g not in line:continue
 if 48 in hs:
  if x not in h48:continue
  q=h48[x][1]
  j=hs.index(48)
  if any(h%3!=q for i,h in enumerate(hs) if i!=j):continue
 score=0
 for i,h in enumerate(hs):
  m=N-h;t=[v-x for j,v in enumerate(hs) if i!=j]
  p=sum(C(b,2) for b in t);q=sum(C(b,3) for b in t)
  W=(364*x-121*h,364*C(x,2)-40*C(h,2),364*C(x,3)-13*C(h,3),364*p-121*C(m,2),364*q-40*C(m,3),364*x*p-40*h*C(m,2))
  score+=sum(flag_coeff[(h-20)*6+j]*v for j,v in enumerate(W))
  if h==48:
   score+=sum(w*(364*(k==x)-h48.get(k,(0,0))[0]) for k,w in enumerate(h48_coeff))
 score+=sum(w*(DEN*(g==k)-line[k]) for k,w in zip(sorted(line),line_coeff))
 V.append((score,x,hs))
assert len(V)==5906
assert min(V)[0]==92848043 and max(t[0] for t in V)==1510555807042
print('Exact #090 N=132 max h=48 flag/Gram separator:',len(V),min(V),max(V))
