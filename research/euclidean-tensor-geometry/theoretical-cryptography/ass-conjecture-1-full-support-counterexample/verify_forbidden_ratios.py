"""Independent binomial export and exact forbidden-ratio probability."""
from math import comb,gcd

primes=(2,3,5,7,11,13,17,19,23,29,31)
panels=all_shifts=0
zero_below_12=[]
for q in primes:
    for p in primes:
        if p>=q:
            break
        for r in range(1,p):
            counts=0
            for a in range(q):
                v=[0]*r
                # Ordinary binomial expansion first; no recurrence in the quotient.
                for j in range(p+1):
                    v[j%r]=(v[j%r]+comb(p,j)*pow(a,p-j,q))%q
                counts+=all(v)
                all_shifts+=1
            if q<=11 and counts==0:
                zero_below_12.append((p,q,r))
            if r>=2:
                H={pow(a,r,q) for a in range(1,q)}
                assert len(H)==(q-1)//gcd(r,q-1)
                assert counts==(q-1)//len(H)*(counts*len(H)//(q-1))
                assert counts*len(H)>=(q-1)*max(0,len(H)-(p-r+1))
                if p<2*r:
                    B={-comb(p,s)*pow(comb(p,s+r),-1,q)%q for s in range(p-r+1)}&H
                    assert counts==gcd(r,q-1)*(len(H)-len(B))
                    panels+=1
assert zero_below_12==[(7,11,5)]
print("PASS: exact two-term probability panels =",panels,"binomial shifts =",all_shifts)
print("PASS: zero-probability triplets with q<=11 =",zero_below_12)
