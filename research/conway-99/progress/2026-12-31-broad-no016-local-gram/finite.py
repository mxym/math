from itertools import product
def finite():
 def dot(x,y):return sum(a*b*c for a,b,c in zip(x,y,(1,1,1,3)))%7
 def neg(x):return tuple(-a%7 for a in x)
 V=[x for x in product(range(7),repeat=4) if dot(x,x)==4 and x<neg(x)];n=len(V);assert n==175
 E=[];O=[]
 for x in V:
  t=[dot(x,y) for y in V]
  O.append(sum(1<<j for j,d in enumerate(t)if d==0));E.append(sum(1<<j for j,d in enumerate(t)if d in (0,1,6)))
 mn=[0,0]+[999]*8;mx=[0,0]+[-999]*8
 def walk(C,S,m,v):
  mn[m]=min(mn[m],v);mx[m]=max(mx[m],v)
  while C:
   b=C&-C;C-=b;j=b.bit_length()-1
   walk(C&E[j],S|b,m+1,v+(O[j]&S).bit_count())
 for good in (0,1):
  mask=O[0] if good else E[0]&~O[0];b=mask&-mask;y=b.bit_length()-1
  walk(E[0]&E[y],1|b,2,good)
 assert mn[:8]==[0,0,0,0,0,0,3,6]and mx[:8]==[0,0,1,3,4,6,7,6]and mn[8:]==[8,999]and mx[8:]==[8,-999]
 return mn[:8],mx[:8]
if __name__=='__main__':print(finite())
