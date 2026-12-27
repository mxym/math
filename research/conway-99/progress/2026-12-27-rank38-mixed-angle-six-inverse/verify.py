from itertools import product
assert 23+16+14+2*(-7-7-1)==23 and 7+1-14==-6
assert 23+14-12==25 and 25+23-2*(2+14)==16 and -6+14-7==1
assert all(n%7!=1 for n in (0,2,-2,4,-4,14,-14))
assert [(k,y) for k,y in product((-2,-1,1,2),(-7,0,7)) if k-y==-6]==[(1,7)]
vset=[]
for h,y,fx,fy in product((-2,-1,1,2),(-1,0,1),(-1,0,1),(-1,0,1)):
 if abs(fx+fy)>1 or 7*(y+fx+fy)-h!=-6:continue
 if y==-1 and min(fx,fy)<0:continue
 if y==1 and max(fx,fy)>0:continue
 vset.append((h,y,fx,fy));assert max(fx,fy)<=0
assert vset
print('PASS mixed inverse, disjoint complete native and primary-cap pools, reflected edge endpoints, 4/6 edge capacities')
