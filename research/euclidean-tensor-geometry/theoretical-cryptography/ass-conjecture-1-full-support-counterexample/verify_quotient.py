"""Multiply directly in just the fixed 5-dimensional quotient ring."""
p,q,r=7,11,5
hist={}
missing_first={}
for a in range(q):
    v=[1,0,0,0,0]
    for _ in range(p):
        v=[(a*v[s]+v[(s-1)%r])%q for s in range(r)]
    mask=tuple(s for s in range(r) if v[s]==0)
    assert mask
    hist[len(mask)]=hist.get(len(mask),0)+1
    if a:
        y=pow(a,5,q)
        assert y in (1,q-1)
        missing_first[y]=missing_first.get(y,0)+1
        assert v[0 if y==1 else 1]==0
    else:
        assert v==[0,0,1,0,0]
assert missing_first=={1:5,10:5}
print("PASS: fixed quotient tested all",q,"shifts; full support = 0")
print("PASS: nonzero shift classes =", sorted(missing_first.items()), "missing-count histogram =", sorted(hist.items()))
