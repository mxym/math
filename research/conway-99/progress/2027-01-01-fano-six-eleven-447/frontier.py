from math import comb
if not __debug__: raise RuntimeError('keep assertions enabled')
B=(0,0,1,3,6,9,11,12)
for k in range(8):
    assert 6*B[k]<=11*k
    assert 42*B[k]<=72*k+5*k*(7-k)
def choices(n):
    c=1629492 if n==0 else 1614733
    for f in range(46):
        p=comb(f,2)
        for h in range(min(p,4*f)+1):
            if 4*h*h>f*f*(f-1): continue
            yield max(0,2*h,f*(f-43)+4*h,p+h-77*f//6,
                      (26*f*f-740*f+62*h+46)//47,
                      (c+292*(p-h)-18600*f-30223*n+2398)//2399),f,h
best=[min(choices(n))for n in range(55)]
print('no 018',best[0])
minima=[min(t+k*n for n,(t,f,h)in enumerate(best))for k in (9,10,11,12,13)]
assert best[0][0]==447 and minima==[365,403,433,442,443] and 55*9>max(minima)
print('T + k N, k=9,...,13:',minima)
print('thin',[(f,h)for t,f,h in choices(0)if t<=best[0][0]])
