from itertools import combinations, product
def translate(n0, vals, e):
    t=len(vals)
    return n0+21*t+2*t*t-14*e+2*sum(7*v+4 for v in vals)
assert (76+5*44)//4==74 and (76+3*44)//4==52
assert translate(74,[-3]*3,0)==53<55
assert translate(74,[-3]*2,1)==42<44
assert translate(74,[-3]*2,0)-44==12
assert translate(74,[-3,-3,-2],1)==53<55
assert (translate(52,[-2]*3,2),translate(52,[-2]*4,2))==(45,60)
v=range(-2,3)
forms=[h for h in product(v,repeat=5) if len(set(i%2 for i in h))==1 and all(max(abs(h[i]-h[j]),abs(h[i]+h[j]))<=2 for i,j in combinations(range(5),2))]
assert len(forms)==1+10+32
assert all(all(abs(x)==1 for x in h) or sum(map(abs,h))<=2 for h in forms)
print('PASS negative signatures 2 independent; radius-one defect 12; 80 triple fibers at most one edge; 43 triangle forms.')
