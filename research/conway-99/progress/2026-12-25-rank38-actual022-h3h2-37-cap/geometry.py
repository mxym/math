from itertools import product,combinations,combinations_with_replacement
from functools import lru_cache
import numpy as np
adj=[12,4,11,5];deck={0:50,1:11,2:10,4:10,8:11,3:1,6:1,10:1}
def bits(m):return [(m>>i)&1 for i in range(4)]
def getd(v,m,a,b):
 d=bits(m);eta=d[0]+d[1]
 dc=(10 if v<2 else 6 if v==7 else 2)+(eta if v>=2 else 0)-a-b
 d+=[2*a+4*(v==4),2*b+4*(v==5),dc-d[2]-d[3]]
 d+=[14-sum(d)]
 return d
