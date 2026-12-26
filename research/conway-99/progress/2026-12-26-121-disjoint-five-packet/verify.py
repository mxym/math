from itertools import product
def dp(s,t):return sum(a*b for a,b in zip(s,t))//2
W=list(product((-1,1),repeat=6));a=(1,)*6;b=(1,1,1,-1,-1,-1)
V=set((dp(a,c),dp(b,c))for c in W)
AB=set((dp(a,c),dp(a,d),dp(b,c),dp(b,d))for c,d in product(W,repeat=2)if dp(c,d)==0)
assert len(V)==16 and len(AB)==96
n=0;data={0:set(),2:set()}
for p in AB:
 for q,s in product(V,repeat=2):
  H=tuple(sorted(36+2*(e*p[2*i+j]+f*q[i]+e*f*s[j])for i,j in product((0,1),repeat=2)for e,f in product((-1,1),repeat=2)))
  assert len({v%4 for v in H})==1
  if 18 in H or 26 in H: continue
  n+=1;data[H[0]%4].add(H)
assert n==16896 and [len(data[z])for z in (0,2)]==[65,32]
for z,c,k in [(0,32,3),(0,36,7),(2,34,6)]:
 assert min(sum(t<=c for t in H)for H in data[z])==k
print('PASS 24576 word signatures; 16896 formal survivors; real packets force 3/7 or 6 short matched-zero fields.')
