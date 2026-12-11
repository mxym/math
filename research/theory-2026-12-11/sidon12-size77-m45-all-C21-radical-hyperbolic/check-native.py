#!/usr/bin/env python3
"""Check the native receipt coverage for the standalone 21+8+8+8 rank-one exclusion."""
from ast import literal_eval
import base64, hashlib, re, zlib
from pathlib import Path
assert __debug__
D9='07437663dfc421d915982716164cdfaa407c5de02c6dc319fe6fd539b269c534'
PILOT={47,54,185,383,719,722,737}
def verify(read):
    pr=read('prelude.js')
    b64=re.search(r"inflateRawSync\(Buffer\.from\('([^']+)'",pr)[1]
    raw=zlib.decompress(base64.b64decode(b64),-15)
    assert hashlib.sha256(raw).hexdigest()==D9
    C=[list(map(int,l.split())) for l in raw.splitlines() if len(l.split())==21]
    assert len(C)==738
    m=[]
    for c in C:
        assert len(c)==21 and len({x^y for j,x in enumerate(c) for y in c[:j]})==210
        mx=max(abs(21-2*sum((x&u).bit_count()&1 for x in c)) for u in range(1,512))
        m.append((21+mx)//2)
    binding=hashlib.sha256((pr+read('native-rank1.js')).encode()).hexdigest()
    input_lanes={}
    fn=[]
    for row in read('native-receipt-index.txt').splitlines():
        lane,n,sha=row.split()
        assert n not in fn and sha==binding
        fn.append(n)
        input_lanes[lane]=input_lanes.get(lane,'')+read(n)
    assert set(input_lanes)=={'pilot','0','1','2','3','4','5'}
    chosen=set(); analytic=set(); total=[0]*8
    for lane,note in input_lanes.items():
        if lane=='pilot':
            expected=PILOT
        else:
            i=int(lane)
            expected=set(range(123*i,123*(i+1)))-PILOT
        found=set()
        shape=done=None
        for row in note.splitlines():
            if not row:continue
            t,*f=row.split()
            if t=='M45C21_FIXED':
                i,cap,mx,lo,hi=map(int,f)
                assert i in expected and cap==1 and 0<=lo==0 and hi==10**9 and mx==m[i]<=16
            elif t=='M45C21_ANALYTIC_EMPTY':
                i,c,mx=map(int,f)
                assert c==1 and mx==m[i]>16 and i not in found and i in expected and i not in analytic
                analytic.add(i);found.add(i)
            elif t=='M45C21_SMALL_SHAPE':
                assert shape is done is None
                cap,i,n,nn,gn,leaves=map(int,f[:6])
                assert cap==1 and n==nn and leaves==2*n
                assert i in expected and i not in found and m[i]<=16
                sh=f[6];hist=literal_eval(' '.join(f[7:-3]))
                lo,hi=map(int,f[-3:-1])
                assert lo==0 and hi==n and hist==([(1,n)] if n else [])
                assert len(sh)==64 and all(t in '0123456789abcdef' for t in sh)
                shape=i,n
            elif t=='NATIVE_DONE':
                assert shape is not None and done is None
                done=list(map(int,f)); assert len(done)==8 and done[0]==shape[1] and done[5]==0
            elif t=='M45C21_SMALL_END':
                cap,i,lo,hi,code=map(int,f[:5])
                assert cap==1 and lo==0 and code==0 and shape==(i,hi) and done is not None
                assert i not in chosen and i not in found
                chosen.add(i);found.add(i)
                for k,x in enumerate(done):total[k]+=x
                shape=done=None
            elif t in ('NATIVE_QUOTAS','PROCESS_EXIT'):
                if t=='PROCESS_EXIT': assert f==['0']
            else:
                raise ValueError((lane,row))
        assert shape is done is None and found==expected, (lane,expected-found,found-expected)
        print(lane,'verified sources',len(found))
    assert len(chosen)==695 and len(analytic)==43 and len(chosen|analytic)==738
    assert not chosen&analytic
    assert total==[1380122,124478172,112418685,0,1285906,0,165154,112194893]
    print('Complete mode-one cover:',len(chosen),'native negative and',len(analytic),'analytic empty')
    print('Native counters:',*total)
    print('This checks the intact native receipts, not a fresh compiled search.')
if __name__=='__main__':
    base=Path(__file__).resolve().parent
    verify(lambda name:(base/name).read_text())
