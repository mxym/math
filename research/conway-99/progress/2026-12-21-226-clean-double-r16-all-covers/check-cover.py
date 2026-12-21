import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert len(d["parts"])==5
for k,t in enumerate(d["parts"]):
    assert t["selector"]==k and len(t["shape"])==5
    N=t["shape"][-1]
    seen=set()
    for a,b in t["closed"]:
        assert 1<=a<=b<=N
        ran=set(range(a,b+1))
        assert not ran&seen
        seen|=ran
    assert seen==set(range(1,N+1))
    print(k,t["cycles"],N,len(seen),"exactly covered in ledger")
