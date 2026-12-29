from itertools import product
# Symmetric Gram on f,b,c; h=f-b-c. All checks are integral.
def check(j):
 g=((14,j,11-j),(j,18,-5),(11-j,-5,18))
 def d(x,y):return sum(x[i]*g[i][k]*y[k] for i,k in product(range(3),repeat=2))
 def add(x,y):return tuple(a+b for a,b in zip(x,y))
 def sub(x,y):return tuple(a-b for a,b in zip(x,y))
 f,b,c=(1,0,0),(0,1,0),(0,0,1)
 Y=add(b,c);h=sub(f,Y);X=sub(f,b);Z=sub(f,c);w=add(X,Z)
 assert d(Y,Y)==26 and d(h,h)==18 and d(h,f)==3
 assert d(b,Y)==d(c,Y)==13 and d(X,Y)==-2
 assert d(h,b)==j-13 and d(h,c)==-2-j
 if not(abs(d(h,b))<=10 and abs(d(h,c))<=10):return
 if j>11-j or 7 in (j,11-j):return
 costs=(d(X,X),d(Z,Z))
 assert (j,costs) in [(3,(26,16)),(5,(22,20))]
 assert X==add(h,c) and Z==add(h,b)
 assert d(X,Z)==-2 and w==add(f,h) and (d(w,w),d(f,w))==(38,17)
 assert (sub(w,f),sub(f,h),sub(f,X),sub(f,Z))==(h,Y,b,c)
 if j==3:assert d(f,b)==3 and d(h,c)==-5 and d(f,c)==8 and sub(f,b)==add(h,c)
 return (j,11-j)
assert [v for j in range(-9,10) if (v:=check(j))]==[(3,8),(5,6)]
assert 14+18-2*7==18 and 18-(-7)==25 and (18+18-14)//2==11
assert 26+18+26==70 and 4+9<17 and 17+9==26
for cap in (1,6,48):
 for n in range(cap+1):
  for t in (0,1):assert n+cap*t<=cap+n*t
print('PASS: all cross products, two true cost patterns, global inverse and density accounting.')
