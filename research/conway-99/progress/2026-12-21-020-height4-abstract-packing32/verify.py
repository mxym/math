from itertools import combinations, permutations

B0 = (0,1,2,3)
B1 = (0,1,2,4)
B = [b for b in combinations(range(7),4) if b not in (B0,B1)]
T = list(combinations(range(7),3))
tindex = {t:i for i,t in enumerate(T)}
holes = list(combinations(B0,3)) + list(combinations(B1,3))
cols=[0]*181
masks=[]
slots=[]
def add(row):
    r=len(masks)
    masks.append(sum(1<<c for c in row))
    slots.append(row)
    for c in row:
        cols[c] |= 1<<r

for i,b in enumerate(B):
    for w in range(8):
        sig=[0,w&1,w>>1&1,w>>2&1]
        row=[140+i]
        for a,c,d in combinations(range(4),3):
            t=(b[a],b[c],b[d])
            u=(sig[a]^sig[c])+2*(sig[a]^sig[d])
            row.append(4*tindex[t]+u)
        add(row)
for j,t in enumerate(holes):
    for u in range(4):
        add([173+j,4*tindex[t]+u])

def union(ids):
    z=0
    for i in ids:
        z |= cols[i]
    return z

conflict=[union(row) for row in slots]
visits=0
def search(A,R):
    global visits
    visits+=1
    if not R:
        return True
    best=len(masks)+1
    V=R
    while V:
        bit=V&-V
        V-=bit
        D=cols[bit.bit_length()-1]&A
        weight=D.bit_count()
        if not weight:
            return False
        if weight<best:
            best=weight
            choices=D
            if best==1:
                break
    while choices:
        bit=choices&-choices
        choices-=bit
        r=bit.bit_length()-1
        if search(A&~conflict[r],R&~masks[r]):
            return True
    return False

for order in permutations(range(4)):
    A=(1<<len(masks))-1
    R=(1<<181)-1
    for i,u in enumerate(order,1):
        b=B.index((0,i,5,6))
        r=8*b+2*(u&1)+4*(u>>1)
        assert A>>r&1
        A &= ~conflict[r]
        R &= ~masks[r]
    assert not search(A,R)
assert visits==37664

print('PASS', visits)
