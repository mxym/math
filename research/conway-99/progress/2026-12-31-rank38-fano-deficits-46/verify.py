"""Exact deficit check at 47 Fanos. No external input."""
if not __debug__:
    raise RuntimeError('enable assertions')

def pieces(total,top=7):
    if not total:
        yield ()
        return
    for x in range(min(top,total),0,-1):
        if x!=6:
            for rest in pieces(total-x,x):
                yield (x,)+rest

eligible=[v for v in pieces(35) if sum(x%2 for x in v)>=9]
def val(v):return sum(x*x for x in v)
for z in range(5):
    m=max(val(v)for v in eligible if v.count(7)==z)
    print('sevens',z,'max D',m,'max 4D - 84z',4*m-84*z)
keep=[v for v in eligible if 4*val(v)-84*v.count(7)>=629]
assert keep==[(5,5,5,5,5,5,3,1,1)]
v,=keep
D=val(v)
assert D==161
Emax=(4*D-629)//3
assert Emax==5 and (2*D-185)%4!=0
smallest=sorted(x*y for i,x in enumerate(v)for y in v[:i])
assert sum(smallest[:3])==7>Emax
print('survivor before even degrees:',v,'D',D,'E at most',Emax)
print('PASS: rank 38 forces F <= 46.')
