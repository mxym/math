from itertools import combinations

B=list(combinations(range(7),4))
T=list(combinations(range(7),3))
tindex={s:i for i,s in enumerate(T)}
patterns=list(combinations(range(4),3))
cols=[0]*175
masks=[]
slots=[]
for i,b in enumerate(B):
    for w in range(8):
        sig=[0,w&1,w>>1&1,w>>2&1]
        row=[140+i]
        for a,c,d in patterns:
            t=(b[a],b[c],b[d])
            u=(sig[a]^sig[c])+2*(sig[a]^sig[d])
            row.append(4*tindex[t]+u)
        r=len(masks)
        masks.append(sum(1<<c for c in row))
        slots.append(row)
        for c in row:
            cols[c] |= 1<<r

def union(ids):
    y=0
    for i in ids:
        y |= cols[i]
    return y

conflict=[union(row) for row in slots]
available=(1<<280)-1
todo=(1<<175)-1
for j in range(4):
    r=8*B.index((0,1,2,3+j))+j
    assert available>>r&1
    available &= ~conflict[r]
    todo &= ~masks[r]

visits=0
def search(A,R):
    global visits
    visits+=1
    if not R:
        return True
    best=281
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

assert not search(available,todo)
assert visits==472
