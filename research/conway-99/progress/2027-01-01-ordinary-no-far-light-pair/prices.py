from math import comb
if not __debug__:
    raise RuntimeError("assertions required")
def base(f,h):
    return 1976524+292*(comb(f,2)+3*f-h)-18600*f
def allrows(cap):
    for f in range(cap+1):
        for h in range(1+{26:13,25:28}.get(f,3*f//2)):
            if f==26 and h not in [3,4,5,6,7,8,9,13]:continue
            yield f,h,base(f,h)
for cap,b,k,slack,hmin in [(26,1606804,670,526,13),(25,1612848,673,1679,23),(24,1621228,676,496,35)]:
    rows=list(allrows(cap))
    assert min(x for f,h,x in rows)==b
    assert k*2399-b==slack<2399
    tight=[(f,h,n)for f,h,x in rows for n in range(3) if x+964*n<=k*2399]
    assert {f for f,h,n in tight}=={cap}
    assert min(h for f,h,n in tight)==hmin
    assert max(n for f,h,n in tight)==int(cap==25)
    if cap==25:assert min(h for f,h,n in tight if n==1)==26
    print("F <=",cap,"base",b,"bound",k,"slack",slack)
assert 526<min(964,9506,584) and 526//146==3
assert (2399*13*61-base(8,0)-964*61)//292==2
print("PASS no-far prices")
