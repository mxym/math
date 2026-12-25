from itertools import product
def cases(frames,reps):
 V,g0,F0,_=list(frames())[20]
 for b,a0 in enumerate(reps):
  for t0,t1,h in product(range(3),range(3),range(2)):
   a=a0[:]+[0]*39;g=g0+[0]*39;f=[f+[0]*39 for f in F0]
   Q=[int(v>0)for v in g]
   for r,c,tt in (((0,1),(2,3),t0),((2,3),(0,1),t1)):
    for i,j in product(range(2),repeat=2):
     x=r[i];y=4+c[j];choices=[8+k for k,p in enumerate(V)if p==(x,y)]
     assert len(choices)==2 and a[choices[0]]==a[choices[1]] and not any(Q[v] for v in choices)
     for v in choices[:tt if i==j else 2-tt]:Q[v]=1
   shared=[i for i in range(60)if f[0][i] and f[1][i]];v,w=shared
   assert a[v]>>w&1
   # 1 both, 5 only-v, 5 only-w, 28 neither. h in both,
   # 2-h in each private 5, 14+h in neither.
   groups=[(60,1,h,(v,w)),(61,5,2-h,(v,)),(66,5,2-h,(w,)),(71,28,14+h,())]
   for st,ln,num,center in groups:
    for j in range(st,st+ln):
     Q[j]=int(j<st+num)
     for u in center:a[u]|=1<<j;a[j]|=1<<u
   R=list(range(8))+shared;assert sum(Q)==44 and len(R)==10
   yield (b,t0,t1,h),a,g,f,Q,R
