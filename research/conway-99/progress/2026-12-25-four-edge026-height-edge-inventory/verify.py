from itertools import product
assert 13*14-8-8*5-5*4==114
assert 12*13-8+2*13**2-(8+8*25+5*16)==198
assert 198-3*114+2*73==2
cases=[]
for exc in range(15):
 if (exc-1)*(exc-2)!=2:continue
 for n in range(73):
  m=72-n
  if exc+n+2*m==114 and exc*exc+n+4*m==198:cases.append((exc,n,m))
assert cases==[(0,30,42),(3,33,39)]
for t in range(6):assert 37-(1+5*t+4*(5-t))-2*8 == -t
for t in range(5):assert 38-(5*t+4*(4-t))-2*10 == 2-t
for h,p,n in product(range(4),range(4),range(4)):
 if max(p,n)>h:continue
 w=p+n
 assert 26-h-(p+5*n+4*(h-n))-(14-2*h)*2 == -2-h-w
for h,N,_ in cases:
 k=-2 if h==0 else 1
 for w in range(2*h+1):
  c=2+h+w
  if c>14-2*h:continue
  assert w<=3
  for X in range(41):
   total=3*N+2*X+k*w+k*c
   assert total==2*(43+X if h==0 else 52+X+w)
print('PASS rank-free e4 heights at every signed/zero vertex; H0/H3, w<=4, g>=-2 and exact induced Z1 edges.')
