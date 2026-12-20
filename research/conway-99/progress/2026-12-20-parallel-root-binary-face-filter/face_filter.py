"""Binary polynomial tests on a putative 60-vertex two-group adjacency."""
from pathlib import Path
import sys
SIZE=60

def rank(rows):
    basis=[0]*SIZE
    for x in rows:
        while x:
            i=x.bit_length()-1
            if not basis[i]:
                basis[i]=x
                break
            x^=basis[i]
    return sum(bool(x) for x in basis)

def mul(A,B):
    z=[]
    for a in A:
        u=0
        while a:
            b=a&-a
            u^=B[b.bit_length()-1]
            a^=b
        z.append(u)
    return z

def face_tests(F):
    if len(F)!=SIZE or any(i>>SIZE for i in F):
        raise ValueError('Expected 60 binary rows.')
    if any((a>>i)&1 for i,a in enumerate(F)) or any((F[i]>>j&1)!=(F[j]>>i&1) for i in range(SIZE) for j in range(i)):
        raise ValueError('Expected a loop-free, symmetric adjacency matrix.')
    if rank(F)!=42:
        return 'binary adjacency rank differs from 42'
    B=[a^(1<<i) for i,a in enumerate(F)]
    G=mul(F,mul(mul(B,B),B))
    p=sum((g&1)<<i for i,g in enumerate(G))
    ones=(1<<SIZE)-1
    if not p or any(g != (p ^ (ones if (p>>i)&1 else 0)) for i,g in enumerate(G)):
        return 'face Gram does not recover a nonconstant parity word'
    if any(not ((p>>i)&63).bit_count()%2 for i in range(0,SIZE,6)):
        return 'face parity fails an individual prism check'
    if any(a.bit_count()%2 or (a&p).bit_count()%2 for a in F):
        return 'required zero vectors are missing from the kernel'
    K=[a^b for a,b in zip(mul(F,F),F)]
    if rank(mul(K,K))>8:
        return 'squared color Gram rank exceeds eight'
    return 'passes these necessary binary tests only'

if __name__=='__main__':
    raw=[''.join(l.split()) for l in Path(sys.argv[1]).read_text().splitlines() if l.strip()]
    if len(raw)!=SIZE or any(len(row)!=SIZE or set(row)-{'0','1'} for row in raw):
        raise SystemExit('Expected 60 rows of 60 binary entries.')
    F=[sum(int(b)<<i for i,b in enumerate(l)) for l in raw]
    print(face_tests(F))
