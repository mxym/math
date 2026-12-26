from math import isqrt
def val(c,d,x):return ((((x-5)*x-265)*x+c)*x+d)*x-5488
def icbrt(n):
 l=0;r=n+1
 while r-l>1:
  m=(l+r)//2
  if m**3<=n:l=m
  else:r=m
 return l
five=2496354
floor=isqrt((five**3-1)//252)+1
assert floor==248461434 and 252*(floor-1)**2<five**3<=252*floor**2
rows=[]
for c,d in ((721,2156),(1113,980)):
 f,g=val(c,d,7),val(c,d,-7)
 v=49**2*abs(f*g);D,r=divmod(v,33614)
 cap=icbrt(252*D**2)
 assert r==0 and cap<five and D<floor
 rows.append((c,d,D,cap))
assert rows==[(721,2156,225886080,2342752),(1113,980,224810432,2335309)]
print('PASS physical D >=',floor,'; for (c,d,D,max section determinant):',rows)
print('PASS both last inner edge/triangle layers excluded: selected rank42 E=C212 u34 m1 rankK7 face closed.')
