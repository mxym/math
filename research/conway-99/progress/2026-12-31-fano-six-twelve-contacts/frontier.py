"""Integer consequences of the six- and seven-label bounds."""
from itertools import combinations_with_replacement
from math import comb


def lower(f,h,n):
    p=comb(f,2)
    return max(0,2*h,f*(f-43)+4*h,p-14*f+h,
               (1460913+292*(p-h)-18600*f-30223*n+2398)//2399)

def counts(n):
    for f in range(47):
        for h in range(min(comb(f,2),4*f)+1):
            yield lower(f,h,n),f,h

def partial(s,f,loss):
    # Nonzero, non-seven entries of the station deficit vector.
    total=693-14*f
    for length in range((s+11)//12,s//6+1):
        for v in combinations_with_replacement(range(1,7),length):
            rem=total-sum(v)
            if rem<0 or rem%7 or rem//7+length>99:continue
            if sum(x*(7-x)for x in v)!=s:continue
            if sum(max(0,2*(7-x)-comb(7-x,2)) for x in v)>loss:continue
            yield v

if not __debug__:raise RuntimeError('keep assertions enabled')
mins=[min(counts(n)) for n in range(38)]
for k,y in [(10,345),(11,371),(12,376)]:
    val=min((t+k*n,n,f,h)for n,(t,f,h)in enumerate(mins))
    print(k,val)
    assert val[0]==y
assert 10*38>=376
out=[(f,h)for t,f,h in counts(0)if t<=376]
assert out==[(42,h)for h in (100,101,102,103)]
end=[]
for f,h in out:
    for a in range(377-2*h):
        b=comb(f,2)-a-h
        S=2*(a-f*(f-43)-2*h)
        if S<0 or not 0<=b<=14*f:continue
        for v in partial(S,f,28*f-2*b):end.append((h,a,b,S,v))
assert end==[(100,174,587,32,(2,2,3)),(100,175,586,34,(1,1,2,3)),
             (100,176,585,36,(1,2,2,2)),(100,176,585,36,(1,1,1,1,3)),
             (100,176,585,36,(1,1,1,6,6,6)),(101,174,586,28,(1,2,4))]
print('Necessary counts at N=0,T=376:',end)
