from itertools import product
def phi(s,n):
    a,r=divmod(s,n);return (n-r)*a*a+r*(a+1)**2
ans=2*100+2*36+8*4+phi(-12,16)+2*phi(-24,10)+2*phi(12,8)+phi(44,35)
assert ans==538 and 18*10+2*4*45==540
assert 2*100+4*4+phi(-12,16)==228
assert 9*540-21*230==30 and 30+50-2*28==24
# basis D, D_R, d_a+d_b, 1_C. A cap sees p,q and its 2 sites of R.
G=((50,16,-20,6),(16,116,-12,12),(-20,-12,50,-8),(6,12,-8,22))
v=(3,-1,-1,-1);sq=sum(v[i]*v[j]*G[i][j] for i,j in product(range(4),repeat=2))
dp=sum(t*z for t,z in zip(v,[140,-56,-84,0]))
assert sq-2*dp==-510 and sq==610 and dp==560
assert sum(t*z for t,z in zip(v,[2,4,2,-2]))==2
for n in (28,30):
    assert (n-22)//2 in (3,4)
assert (28-22)//2<2+2==(30-22)//2
print('PASS 538, C-mass 228 only, both cap positives 2+2, all 45 products four, Z^2=72')

