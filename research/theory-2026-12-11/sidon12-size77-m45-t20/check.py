#!/usr/bin/env python3
"""Verify the fixed source list and the complete native receipt index (not a native rerun)."""
import base64
import hashlib
import json
import re
import zlib
from ast import literal_eval
from pathlib import Path

D9 = "07437663dfc421d915982716164cdfaa407c5de02c6dc319fe6fd539b269c534"
NATIVE = {"ordinary.js", "fused.js", "lowpeak.js"}
REF = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()

def counts(s):
    arr = literal_eval(s)
    assert arr == sorted(arr) and len(dict(arr)) == len(arr)
    assert all(0 < rank <= 10 and n > 0 for rank, n in arr)
    return arr

def rank(vs):
    pivots = {}
    for v in vs:
        while v:
            j = v.bit_length() - 1
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)

def verify(read):
    assert __debug__
    b64 = re.search(r"inflateRawSync\(Buffer\.from\('([^']+)'", read("prelude.js"))[1]
    raw = zlib.decompress(base64.b64decode(b64), -15)
    assert hashlib.sha256(raw).hexdigest() == D9
    c20 = [list(map(int, a.split())) for a in raw.splitlines()]
    c20 = [c for c in c20 if len(c) == 20]
    assert len(c20) == 1681
    base, residual = [], []
    for i, c in enumerate(c20):
        assert len({x ^ y for j, x in enumerate(c) for y in c[:j]}) == 190
        w = [20 - 2 * sum((x & u).bit_count() & 1 for x in c) for u in range(1,512)]
        m = (20 + max(map(abs, w))) // 2
        if m > 15:
            continue
        j = len(base)
        base.append((i, m))
        r = rank([u for u, v in enumerate(w, 1) if abs(v) == 10])
        if r < 9:
            residual.append([j, i, m, r])
    assert len(base) == 846 and len(residual) == 273
    assert residual == json.loads(read("residual-map.json"))
    dec = {}
    for s in read("receipt-source-index.txt").splitlines():
        filename, engine, digest = s.split()
        assert filename not in dec and engine in NATIVE
        assert digest == sha(read("prelude.js")+read(engine))
        dec[filename] = engine
    assert len(dec) == 18
    generations, low_generations, low_finishes = {}, {}, {}
    skipped = []
    for fn, engine in dec.items():
        rank_meta = record = done = pool = None
        for s in read(fn).splitlines():
            if not s: continue
            tag, *f = s.split()
            if tag == "M45_T20_FIXED_SOURCE":
                i, atlas, m = map(int, f)
                assert base[i] == (atlas, m)
            elif tag == "M45_T20_LOW_FIXED_SOURCE":
                i, *z = map(int, f)
                assert residual[i] == z
            elif tag == "M45T20_ACTUAL_A29_RANKS":
                assert engine == "fused.js" and rank_meta is None
                i, rh, r = s.split(maxsplit=3)[1:]
                rank_meta = int(i), rh, counts(r)
            elif tag == "M45T20_GENERATION":
                assert engine != "lowpeak.js" and record is None
                i,n,ng,leaves,d,lo,hi,t = f
                i,n,ng,leaves,lo,hi = map(int,(i,n,ng,leaves,lo,hi))
                assert 0 <= lo <= hi <= n and leaves == 2*n
                if engine == "fused.js":
                    assert rank_meta[0] == i and sum(a[1] for a in rank_meta[2]) == n
                else:
                    assert rank_meta is None
                record = i,n,d,lo,hi,rank_meta
                rank_meta = None
            elif tag == "M45T20_LOW_GEN9":
                assert engine == "lowpeak.js" and record is None
                i,n,nn,leaves = map(int,f[:4])
                assert leaves == 2*n and i not in low_generations
                d,h = f[4:6]
                lo,hi,nlow = map(int,f[-4:-1])
                r = counts(" ".join(f[6:-4]))
                assert sum(z[1] for z in r) == n
                assert sum(z[1] for z in r if z[0] <= 9) == nlow
                assert lo == 0 and hi == nlow
                low_generations[i] = n,d,h,r
                if nlow:
                    record = i,n,d,lo,hi,None
            elif tag == "M45T20_LOW_GEN8":
                assert engine == "lowpeak.js" and record is not None
                i,n,nn,leaves = map(int,f[:4])
                assert i == record[0] and leaves == 2*n and n > 0
                pool = n
            elif tag == "NATIVE_DONE":
                assert record is not None and done is None and len(f) == 8
                done = list(map(int,f))
                assert done[0] == record[4]-record[3] and done[5] == 0
            elif tag in ("M45T20_END","M45T20_LOW_END"):
                i, status = map(int,f[:2])
                assert status == 0 and done is not None and record[0] == i
                i,n,d,lo,hi,r = record
                if tag == "M45T20_END":
                    assert engine != "lowpeak.js" and pool is None
                    if (lo,hi)!=(0,n):
                        skipped.append((i,lo,hi))
                    else:
                        assert i not in generations
                        generations[i] = n,d,r,done
                else:
                    assert engine == "lowpeak.js" and i not in low_finishes and lo == 0
                    assert pool is not None
                    low_finishes[i] = pool,done
                record = done = pool = None
            elif tag in ("NATIVE_QUOTAS", "PROCESS_EXIT"):
                if tag == "PROCESS_EXIT": assert f == ["0"]
            else:
                raise ValueError((fn, s))
        assert rank_meta is record is done is pool is None
    assert sorted(generations) == list(range(846))
    assert sorted(skipped) == [(i,0,256) for i in range(5)]
    total = [sum(z[3][i] for z in generations.values()) for i in range(8)]
    assert total == [4515794,147148037,17224409,632,11172,0,3419,17220354]
    needs = {}
    for j,(i,atlas,m,ground) in enumerate(residual):
        n,d,rm,_ = generations[i]
        if j in low_generations:
            n1,d1,rankhash,r = low_generations[j]
            assert (n,d)==(n1,d1)
            if rm is not None:
                assert rm == (i,rankhash,r)
        else:
            _,_,r = rm
        a = [(k,v) for k,v in r if k <= 9]
        if a:
            needs[j]=a
            pool,values=low_finishes[j]
            assert values[0] == sum(v for k,v in a)
            print(j, i, atlas, a, "Q8 pool", pool, "iterations", values[2], "legal", values[5])
    assert needs == {269:[(8,220)],272:[(8,220)]}
    assert set(low_finishes) == set(needs)
    assert len(low_generations) == 211
    print("phase one:", len(generations), "full scopes; five sample scopes ignored")
    print("ordinary totals:", *total)
    print("phase two:", 846-len(residual), "theory-only,",len(residual),"rank receipts,",440,"low owners all closed")
    print("Verified the fixed local m45/t20 receipt index; this is not a fresh native replay.")

if __name__ == "__main__":
    verify(lambda name: (REF/name).read_text())
