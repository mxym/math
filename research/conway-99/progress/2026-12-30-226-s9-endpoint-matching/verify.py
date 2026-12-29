from itertools import product
seen=[]
for t,k,a,b in product(range(2),(1,2),range(2),range(2)):
    if max(a,b)+t>1:continue
    D=9-t
    l=max(0,2*(8-k)+a+b-D)
    v=max(0,8-a-b-(6+t))
    assert l+v>=9-2*k
    seen.append((t,k,a,b,l,v,16-l-v,17-l-v))
assert len(seen)==10
for t,k,a,b,l,v,ee,ne in seen:
    assert ne<11 if k==1 else ne<=12
    assert ee<=11
assert 54*8+18*3*7==810 and 54*8+18*2*7==684 and 3*3+15*6==99
assert 32+36-4*(7+4)==24 and 24+23-28==19
print('10 height rows; blind/light lower bounds 7,5; half-distances and capacities 810/684/99. PASS')
