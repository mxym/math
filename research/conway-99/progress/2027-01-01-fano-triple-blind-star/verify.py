from math import comb
out=[]
for c in (0,1):
 p=6-3*c;cross=3*(2-c)**2
 for h in (1,2):
  e=12+2*h-c
  for d in range(cross+1):
   if 4*p+2*d<=e-8*c+cross-d:out.append((c,h,d))
assert out==[(0,1,0),(0,2,0),(0,2,1)]
print('PASS',out)
