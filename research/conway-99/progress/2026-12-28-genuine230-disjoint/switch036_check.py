from itertools import product
# Generic station sum of an adjacent/nonadjacent pair and the true -4 inner products.
def costD(e):return 2*23+2*(2-7*e)
assert costD(0)+30-2*(2*(7+4))==36
assert [costD(e)+36+2*(2*(-14)) for e in (0,1)]==[30,16]
for old,k in product((-1,0,1),range(3)):
 if old==1 and k==2:continue # P has maximum degree one
 v=-k-old
 assert -2<=v<=1 and (v==-2)==((old==1 and k==1) or (old==0 and k==2))
for k in range(5):assert (abs(-1-k)<=1)==(k==0)
# Mixed switch order (a,b,v,z): edges a-v, a-z, b-z.
A=[[0,0,1,1],[0,0,0,1],[1,0,0,0],[1,1,0,0]]
old=[1,1,1,0];new=[3-sum(row)-ov for row,ov in zip(A,old)]
assert new==[0,1,1,1]
print('PASS switch costs 36 / 30 / forbidden 16; exact negative double types; mixed switch values',new)
