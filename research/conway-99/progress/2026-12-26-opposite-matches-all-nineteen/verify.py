from itertools import product
assert [(op,same) for op in range(3) for same in range(15) if op-same==2]==[(2,0)]
sol=[(a,n,e) for a in range(15) for n in range(15) for e in range(106) if a+2*n==16 and 16+a+4*e==2*n]
assert sol==[(0,8,0)]
assert max(v.bit_count() for v in range(1<<14) if all((v>>(2*j))&3 != 3 for j in range(7)))==7
for w in range(3):
    t=2-w
    assert (30-2*w-22)//2==2+t
    assert (30-2*w+22)//2-2-8==14+t
# Complete residue kernel by solving (5I-J)v=0 over F7: each 5v_i equals sum v.
for x in product(range(7),repeat=5):
    assert all((5*v-sum(x))%7==0 for v in x)==(len(set(x))==1)
print("PASS: each occupied wing has exactly two opposite neighbors; zero and one positive compensation impossible; all-nineteen quartet-of-differences Gram rank four at seven.")
