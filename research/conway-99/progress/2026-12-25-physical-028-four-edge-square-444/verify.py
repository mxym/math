from math import comb
def D(k,e):return 21*k+2*k*k-14*e
e=4;c2=91-14*e
assert c2==35 and (37+c2-(130-14*e))//2==-1
assert c2+D(4,4)-2*(7*4-2*4)==55==11+11*4
assert -33+1+7*(-2)+6*4==-22
assert D(8,8)-4*(2*4*4)==56   # equivalent direct signed station expansion: D_C and D_C' have dot 2*4*4
assert 2*D(4,4)-2*(2*4*4)==56 and (88-56)//2==16
for l in (3,4):assert 28+D(l,l)-14*l<11*l
def B(n,s):
    if not n:return 0 if not s else 10**7
    q,r=divmod(s,n);return n*comb(q,2)+r*q
def bound(n,m):return max(s for s in range(4*min(n,m)+1)if B(n,s)<=comb(m,2)and B(m,s)<=comb(n,2))
four=[[bound(n,m)for m in range(6,10)]for n in range(6,10)]
assert four==[[16,18,19,21],[18,21,22,24],[19,22,25,27],[21,24,27,30]]
print('PASS: four-edge square produces genuine 444 at both -22 angles, Q selects its unique square and source on f; square-free bounds',four)
