
import itertools
L=[14,16,18]
A={(14,14):[1,2,4],(14,16):range(6),(14,18):range(7),(16,16):[0,1,2,3,4,5,6,8],(16,18):range(9),(18,18):[0,1,2,3,4,5,6,7,8,10]}
def ok(a,b,t):return abs(t) in A[tuple(sorted((a,b)))]
def configs(s):
 out=[]
 pairs=list(itertools.combinations_with_replacement(L,2))
 for (a,b),(c,d) in itertools.combinations_with_replacement(pairs,2):
  ab=(s-a-b)//2;cd=(s-c-d)//2
  if not ok(a,b,ab)or not ok(c,d,cd):continue
  for v in range(-10,11):
   w=a+ab-v;u=c+cd-v;z=b+ab-u
   if d+cd!=w+z:continue
   if all(ok(t1,t2,ip)for(t1,t2,ip)in [(a,c,v),(a,d,w),(b,c,u),(b,d,z)]):
    out.append(((a,b,c,d),(v,w,u,z),(a+c-2*v,a+d-2*w)))
 return out

# In these lists the second tuple represents the two cross-difference costs.
# Ignore types excluded by a graph theorem only after enumerating the full table.
want={
 32:{(16,16,16,16):{(16,16)},(16,16,18,18):{(18,18)},(16,18,16,18):{(16,20)},(18,18,18,18):{(16,24),(20,20)}},
 34:{(16,18,16,18):{(16,18)},(18,18,18,18):{(16,22)}},
 36:{(18,18,18,18):{(16,20)}},38:{},40:{(18,18,18,18):{(16,16)}},42:{}}
for s,v in want.items():
 D={}
 for k,ip,c in configs(s):D.setdefault(k,set()).add(tuple(sorted(c)))
 assert D==v,(s,D,v)
 print(s,D)
# Triangle products are necessarily balanced up to orientations.
# With a fixed true, all-positive triangle, build the three double outputs.
X=[(1,0,0),(0,1,0),(0,0,1)]
def ip(a,b):return sum((18 if i==j else 10)*a[i]*b[j] for i in range(3)for j in range(3))
def sub(a,b):return tuple(i-j for i,j in zip(a,b))
def plus(a,b):return tuple(i+j for i,j in zip(a,b))
H=[]
for i in range(3):
 j,k=[r for r in range(3)if r!=i];h=sub(plus(X[j],X[k]),X[i])
 assert ip(h,h)==34 and all(ip(sub(h,X[t]),sub(h,X[t]))==16 for t in (j,k))
 assert ip(h,X[i])==2
 H.append(h)
assert all(abs(ip(a,b))!=34 for i,a in enumerate(H)for b in H[:i])
print('PASS cross products (32–42) and all three real triangle outputs.')
