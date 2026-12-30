from itertools import combinations_with_replacement, product, combinations
Y=(-13752,-2352,-2640,0,0,0,-2850,0,0,0,0,0,0,-636,0,0,0,0,0,0,0,0,0,0,57,0,-251,40,0,180)
n=(4,16,40,30,9)
types=[(0,(0,4,4,6,0)),(1,(1,3,4,6,0))]
for u,f in product(range(2),range(5)):
 d=(u,2-u,4*f+3*(1+2*u),6-3*u-2*f,3-3*u-2*f)
 if min(d)>=0:types.append((2,d))
for r,s in product(range(5),repeat=2):
 d=(r,4-r,4*s-2*r,5+r-2*s,5+r-2*s)
 if min(d)>=0 and(not r or s>=2):types.append((3,d))
for s in range(6):
 d=(0,0,4*s,10-2*s,4-2*s)
 if min(d)>=0:types.append((4,d))
def v(t,d):
 return ([int(t==i)for i in range(5)]+[(t==i)*d[j]-(t==j)*d[i]for i in range(5)for j in range(i)]
 +[d[i]*d[j]+(t==i)*d[j]for i,j in combinations_with_replacement(range(5),2)])
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
rhs=list(n)+[0]*10+[2*n[i]*n[j]+(12*n[i]if i==j else 0)for i,j in combinations_with_replacement(range(5),2)]
def check():
 assert len(types)==21 and all(sum(d)==14 for _,d in types)
 sums=[dot(Y,v(t,d))for t,d in types];assert min(sums)==0 and dot(Y,rhs)==-34200
 cnt=0
 for a,b,c,d in product(range(3),repeat=4):
  if max(a+b,c+d,a+c,b+d)>2:continue
  assert min(a,d)+min(b,c)<=2;cnt+=1
 cases=0
 # two crossed arm bonds (indices 0 and 1), two internal arm bonds.
 bonds=[(1,6),(2,7),(3,4),(8,9)]
 O=[[],[]]
 for j in range(2):
  for p in combinations(range(10),2):
   hubs=[i for i in p if i in(0,5)]
   ep=sum(i in p and k in p for i,k in bonds)+sum(h in hubs and i in p for h in(0,5)for i in range(h+1,h+5))
   if len(hubs)!=j or ep!=j:continue
   remain=[e for e in bonds if all(i not in p for i in e)]
   assert len(remain)==2+j
   nil=[e for e in remain if e in bonds[2:] and (5 if e[0]>=5 else 0)not in p]
   if j==1:
    assert len(nil)==1
    h=0 if hubs[0]==5 else 5
    assert set(range(h+1,h+5)).isdisjoint(p)
   if j==0 and len(nil)==0:
    assert all(len(set(e)&set(p))==1 for e in bonds[2:]) and remain==bonds[:2]
   cases+=1
 print('whole-class profiles',len(types),'rows',len(rhs),'min',min(sums),'right hand side',dot(Y,rhs),'matching tables',cnt,'positive choices',cases)
if __name__=='__main__':check()
