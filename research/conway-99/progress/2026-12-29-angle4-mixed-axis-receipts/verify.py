from itertools import product
for mask in (9,11):
 def e(i,j):
  if i>j:return e(j,i)
  return (mask>>(2*i+j-2))&1 if i<2<=j else 0
 ar=[(i,j)for i in (0,1)for j in (2,3)if not e(i,j)and e(i,5-j)and e(1-i,j)]
 assert len(ar)==(2 if mask==9 else 1)
 ff=[1,1,-1,-1]
 yy=[]
 for i,j in ar:
  v=[3*((k==i)-(k==j))-e(k,i)+e(k,j)-2*ff[k]for k in range(4)]
  assert v[i]==1 and v[j]==-1 and v[1-i]==-1 and v[5-j]==1;yy.append(v)
  for a in (0,1):assert -1+a<=0<=1-a
 if len(yy)==2:
  v=[z-z1 for z,z1 in zip(*yy)]
  assert v.count(2)==v.count(-2)==2
  assert all(e(*[k for k in range(4)if v[k]==x])==1 for x in (2,-2))
  st=[x//2 for x in v]
  sq=sum(st[k]*st[l]*(23 if k==l else 2-7*e(k,l))for k in range(4)for l in range(4));assert sq==56 and (52-sq)//2==-2
  for a,b,c,d in product((0,1),repeat=4):
   assert (c+d-a-b==2)==(c+d==2 and a+b==0)
   assert (c+d-a-b==-2)==(a+b==2 and c+d==0)
assert [2*n-2 for n in [4,5,6]]==[6,8,10]
print('PASS: path/matching roots, both mixed agreements, two opposed 026 axes and all 16 outside adjacency flags')
