from itertools import product,combinations
u=(-1,0,1)
cnt=0
for f,g,h,k in product(u,repeat=4):
 if (f+g)*(h+k)<0:continue
 d=int(f*h<0)+int(g*k<0);cost=int(f*g<0)+int(h*k<0)
 assert d<=cost
 cnt+=1
R=((1,1,-1,0),(1,1,0,-1))
S=((-1,0,1,1),(0,-1,1,1))
assert all(sum(a*b<0 for a,b in zip(U,V))==2 and sum(a*b>0 for a,b in zip(U,V))==0 for U,V in product(R,S))
forms={tuple(sorted((x,-3-x)))for x in range(-5,6)if abs(-3-x)<=5}
assert forms=={(-5,2),(-4,1),(-3,0),(-2,-1)}
assert 2*(5-2)>2+2
assert 23+2*16-2-28==25
print('PASS: 4 cross forms, 4 marked pairs,',cnt,'local sign tuples, strict diagonal charge 6>4, true 125 cost 25')
