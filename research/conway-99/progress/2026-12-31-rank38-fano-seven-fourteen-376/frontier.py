from math import comb

# Values above N=34 satisfy both stated inequalities without using the graph.
def lower(f,h,n):
    p=comb(f,2)
    return max(0,2*h,f*(f-43)+4*h,
               (7*f*(f-31)+4*h+12)//13,(4*f*f-130*f+10*h+6)//7,
               (1460913+292*(p-h)-18600*f-30223*n+2398)//2399)
rows=[(min((lower(f,h,n),f,h)for f in range(47)
           for h in range(min(4*f,f*f//4)+1)),n)for n in range(35)]
for k,answer in [(11,367),(12,376)]:
    val=min((t+k*n,n,f,h)for (t,f,h),n in rows)
    assert val[0]==answer
    print('k, minimum, N, F, h:',k,*val)
assert 11*35>=376
