from itertools import product
from math import comb
S1=(-4,-2,-1,1,2,4)
assert all(abs(sum(t))<12 or set(map(abs,t))=={4} for t in product(S1,repeat=3))
assert [14-2-2,14-2-4,14-2-4]==[10,8,8]
M=[(a,b)for a,b in product(range(-6,7),range(-4,5))if a+b==10]
assert M==[(6,4)]
N=[(p,q,8-p,8-q)for p,q in product(range(-4,5),repeat=2)if p+q==12-4]
assert N==[(4,4,4,4)]
assert 6-(-2)-(-2)==10 and max(S1)-10 < -4
# C_u+,C_u-,C_v'+,C_v'-.  Aligned owners u,v'; v=-v'.
g=[[22,15,9,7],[15,22,7,9],[9,7,22,15],[7,9,15,22]]
dot=lambda a,b:sum(a[i]*b[j]*g[i][j]for i,j in product(range(4),repeat=2))
u=(1,-1,0,0);v=(0,0,-1,1);f=(-1,1,1,-1) # f records pairings with endpoints
h1=(1,0,-1,0);h2=(0,-1,0,1)
assert dot(u,v)==-4 and dot(h1,h2)==-16
for h in (h1,h2):
 assert dot(h,h)==26 and dot(u,h)==dot(v,h)==5
 assert sum(x*y for x,y in zip(f,h))==-2 and -2-6 < -4 and -5-4 < -4
assert set(10+x for x in range(-4,5))==set(range(6,15))
n=26;h=13;b=n*14//2;a=comb(n,2)-h-b
assert (b,a)==(182,130) and 640-a-2*h==484 and 484+h==497
slack=2399*640+30223-(1957313+292*(comb(n,2)-h)-18600*n)
assert slack==766 and slack//292==2
print('PASS: 216 signed triples; unique saturation (6,4)/(4,4); two heavy orientations; endpoint 484/497, allowance 766.')
