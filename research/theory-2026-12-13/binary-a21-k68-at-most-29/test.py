"""E=30 reduction, reusing the initial at-most-31 arithmetic."""
from prior import branches,gates
assert __debug__
rows=list(branches(30))
start=[r for r in rows if r[11]<=r[8]]
print('initial',len(rows),'after x<=l',len(start))
left=[]
for r in start:
 h,i,j,k,t,f,e,q,l,A,y,x,u,B,R=r
 (_,_,g,*_),flags=gates(r,30)
 d=l-x
 if not flags[-1]:continue
 if g>6*d or (e<4 and 2*g>3*d) or (e==4 and 2*g>9*d):continue
 left.append(r)
print('after actual deficit and H10',len(left))
for r in left:
 print(*r)
 h,i,j,k,t,f,e,q,l,A,y,x,u,B,R=r
 assert i==j==f==e==0 and q==60
 if h==36:continue
 assert (h,k,t,l)==(24,4,8,8)
 TT=t*(t-16)+12*l
 BB=k*(k+20)-12*(2*k-l)
 TB=t*k-12*l
 assert (TT,BB,TB)==(32,96,-64)
 assert TB<0 and TB*TB>TT*BB
assert len(left)==3 and sum(r[0]==36 for r in left)==1
print('only all H, e=0')
