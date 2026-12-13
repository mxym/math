"""Use the earlier, unchanged high-contact arithmetic. No long replay."""
from collections import Counter
from prior import branches, gates
assert __debug__
c=Counter()
ranges={}
rows=list(branches(31))
good=[r for r in rows if all(gates(r,31)[1])]
assert (len(rows),len(good))==(6428,278)
print('initial',len(rows),'after prior gates',len(good))
with open('actual-rows.txt','w')as out:
 print('h i j k t f e q l A y x u B R F Delta G case',file=out)
 for r in good:
  h,i,j,k,t,f,e,q,l,A,y,x,u,B,R=r
  assert i==j==f==0 and q==62
  (mf,_,g,*_),_=gates(r,31)
  for F in range(max(0,x-l),min(mf,x)+1):
   d=l+F-x
   if g>6*d or (e<4 and 2*g>3*d) or (e==4 and 2*g>9*d):continue
   z=u-2*t
   assert z>0
   if F>8:case='size'
   elif e<=4 and F>=5:
    if F>5:case='three'
    else:
     assert z>F*(1+e//2)
     case='sum'
   elif e==6:
    assert F==8 and z>=5
    case='support'
   else:
    assert e==0 and F==4
    # In this case each non-F cubic has zero or two marks;
    # the number with zero must be even.
    assert (2*(t-F)-(x-F))%4
    case='matching'
   c[case]+=1
   ranges.setdefault((case,h,t,e,F),[]).append(z)
   print(*r,F,d,g,case,file=out)
print('expanded',sum(c.values()),'by case',sorted(c.items()))
print('case h t e F min_excess max_excess number')
for key,a in sorted(ranges.items()):print(*key,min(a),max(a),len(a))
assert sum(c.values())==285
print('VERIFIED')
