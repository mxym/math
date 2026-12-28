from itertools import product
w=(0,36,59,74,69,64)
for s,a,b in product(range(6),range(2),range(2)):
    if s*(a+b)==0:
        assert 10*s+178*(a+b)+2*w[s]<=178+178*a*b
assert 4688==45*32+10*40+16*178 and 740124==178*4158
assert [max(0,(4688*d-740124+177)//178)for d in (158,180,200)]==[4,583,1110]
assert 740124//(4688-178*8)==226 and 740124//4688==157
print('PASS exact pure-red interpolation; boundaries 4, 583, 1110; D 226 and 157')
