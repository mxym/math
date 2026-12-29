from math import comb
def q(n,l):
 if l<0 or n<0 or (n==0 and l):return 10**8
 if not n:return 0
 t,r=divmod(l,n);return n*comb(t,2)+r*t
profiles={e:set()for e in range(5)};ct=0
for e,seen in profiles.items():
 for p in range(14):
  for m in range(14):
   s=p+m
   if s>22:continue
   for W in range(22-5*e):
    # Each selected shore subset is independent. Each of its incident
    # internal edges is counted once, giving d<=2e on the two shores.
    for d in range(min(s+W,e*(int(p>0)+int(m>0)))+1):
     L=52-4*s-d
     if q(22-s,L)+q(51+s,130-4*e-L)>78-9*e-W:continue
     ct+=1;seen.add(s)
     if s==0:assert 5*e+W<=13
     if e==4:assert 7+W<=2*s+d and 3*s+d<=31-W and 3<=s<=10
     if p==m and e==4 and 234-42*p>=0 and 234-42*p!=24:assert p in (2,3,4)
assert 0 not in profiles[3] and profiles[4]==set(range(3,11))
assert [234-42*k for k in range(6)]==[234,192,150,108,66,24]
print('PASS',ct,'relaxed signed profiles; e=4 support range',sorted(profiles[4]))

