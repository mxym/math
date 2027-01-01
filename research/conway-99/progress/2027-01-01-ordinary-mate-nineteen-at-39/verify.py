from itertools import product
from math import comb
def side(a,c,r,g,t,f,v):
    private=max(0,t-2*v-g)
    lost=3*f-min(f,r+g)-min(2*v,v+comb(f,2))
    return max(0,2*c-3*a+r,3*a-r-3*c+private+max(0,lost))
def rows():
 for c,d in product(range(2,12),repeat=2):
    h=39-c-d
    for a in range(10,1+h//2):
     for b in range(max(1,19-a),min(a,22-a,h//2)+1):
      for r in range(min(11-c,a,h-2*a)+1):
       for t in range(min(11-d,b,h-2*b)+1):
        u=h-2*a-r;v=h-2*b-t
        g,f=11-c-r,11-d-t
        if (g and not u)or(f and not v):continue
        yield side(a,c,r,g,t,f,v)+side(b,d,t,f,r,g,u),(a,b,c,d,r,t,g,f,u,v)

if not __debug__: raise RuntimeError("enable assertions")
R=list(rows())
assert len(R)==32523
assert [(n,p) for n,p in R if n<3]==[(1,(10,9,10,8,1,2,0,1,0,1))]
assert (3*10-1-3*10+3)+(3*9-2-3*8)==3
print('PASS: at least',10*22-3*39+3,'collisions')

