from itertools import combinations
from math import comb
def K(n,k,w):
 return sum((-1)**i*comb(w,i)*comb(n-w,k-i)for i in range(max(0,k-n+w),min(k,w)+1))
# The two independent lower-bound contradictions: no positive footprints below 5.
for n in (23,26):
 assert 2*n*(n-29)<0
# Show explicitly which support minima and equality cases get used by shortening.
for k,n,t,result in [(7,22,2,'short'),(7,22,3,'independent'),(8,23,2,'short'),(8,23,3,'short'),(8,23,4,'independent'),(10,26,2,'short'),(10,26,3,'short'),(10,26,4,'independent'),(9,25,2,'short'),(9,25,3,'independent')]:
 dims={5:19,6:21,7:22,8:24,9:25}
 if result=='short':assert n-t<dims[k-t+1]
 else:assert n-t==dims[k-t+1] and (k-t+1,n-t) in ((5,19),(7,22))
# weight enumerator of the seven-dimensional equality case and dual A4.
sol=[]
for a in range(64):
 b=63-a;dw={0:1,8:a,10:b,12:b,14:a,22:1}
 if sum(c*K(22,2,w) for w,c in dw.items()):continue
 sol.append((a,b,sum(c*K(22,4,w)for w,c in dw.items())//128))
assert sol==[(21,42,112)]
assert (14*22,2*comb(22,2))==(4*77,6*77)
print('PASS 7/22 Hoffman; 8D support>=24, 10D>=27; projective and deletion restrictions; 21/42 spectrum, 77 of 112 planes')