
import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert len(d["parts"])==5
m=0
for p,t in enumerate(d["parts"]):
    assert t["selector"]==p
    N=t["shape"][-1]
    seen=set()
    for a,b,source in t["closed"]:
        assert source and 1<=a<=b<=N
        q=set(range(a,b+1))
        assert not seen.intersection(q)
        seen.update(q)
    assert seen==set(range(1,N+1))
    m+=N
    print(t["type"],N,"fully covered")
assert m==7626
print("total",m)
