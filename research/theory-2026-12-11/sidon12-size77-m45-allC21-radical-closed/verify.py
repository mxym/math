#!/usr/bin/env python3
import re, sys, json, hashlib, zlib, base64
from pathlib import Path

def check(get, groups, require_complete=True):
    pre=get('atlas-prelude.js')
    digest=lambda x:hashlib.sha256(x.encode()).hexdigest()
    assert digest(pre)=='1f4a14326448225e82124f9018d2e6b69224a7a6ace035bfa77603cd9c12a8ba'
    assert digest(get('driver-c8c15.js'))=='1a56b65ebbe1f16617003a604362bbf60e8fd130178958da7730cba5ec620054'
    assert digest(get('driver-c4.js'))=='c9a7b7b50de339b15ec2cd0b4c0dcdedadc9443b5b7a02002791f690760698c2'
    b64=re.search(r"Buffer.from\('([^']+)','base64'\)",pre).group(1)
    atlas=[tuple(map(int,l.split())) for l in zlib.decompress(base64.b64decode(b64),-15).decode().strip().splitlines()]
    C=[a for a in atlas if len(a)==21]
    assert len(C)==738
    ww=lambda c,u:abs(sum(1-2*((x&u).bit_count()&1) for x in c))
    w=[[0]+[ww(c,u) for u in range(1,512)] for c in C]
    width=[(21+max(a))//2 for a in w]
    for mode in (16,17,45):
        expected={j for j in range(738) if (width[j]==mode if mode<45 else 14<=width[j]<=16)}
        legal=set();partial=set();stats=[0]*8;pts=0;analytic=set()
        for lane in groups[str(mode)]:
            t=''.join(get(f) for f in lane)
            assert 'NATIVE_LEGAL ' not in t
            if require_complete:
                assert t.rstrip().endswith('PROCESS_EXIT 0')
            cur=None
            for l in t.splitlines():
                a=l.split()
                if not a:continue
                tag=a[0]
                if tag=='M45C8OR15_ANALYTIC_EMPTY':
                    j,v,m=map(int,a[1:]);assert v==mode and width[j]==m and j not in expected and j not in analytic
                    analytic.add(j)
                if tag in ('M45C8OR15_INPUT','M45C4S_INPUT'):
                    assert cur is None
                    v,j,n=map(int,a[1:4]);assert v==mode and j in expected and j not in partial
                    partial.add(j);marks=[u for u in range(1,512) if w[j][u] in ({2*mode-21} if mode<45 else {7,9})]
                    cur={'j':j,'marks':marks,'pos':0,'pending':None,'count':None}
                    if mode<45:
                        m=re.fullmatch(r'\S+ \d+ \d+ \d+ (\[.*?\]) (\[.*?\]) \d+ \d+ [0-9.]+',l)
                        assert json.loads(m[1])==marks
                        cts=json.loads(m[2]);assert len(cts)==len(marks) and sum(cts)<=n
                        cur['counts']=cts
                    else:
                        assert int(a[4])==len(marks)
                if tag=='NATIVE_DONE':
                    n,r,y,b,tau,k,pc,co=map(int,a[1:])
                    assert mode<45 and cur is not None and cur['pending'] is None and k==0 and n==cur['counts'][cur['pos']]
                    cur['pending']=[n,r,y,b,tau,k,pc,co]
                if tag=='NATIVE_QUOTAS':
                    assert len(a)==3 and cur is not None and cur['pending'] is not None
                    assert min(map(int,a[1:]))>=0
                if tag=='M45C8OR15_MARK':
                    v,j,u,n=map(int,a[1:5]);assert v==mode and j==cur['j']
                    assert u==cur['marks'][cur['pos']] and n==cur['counts'][cur['pos']]
                    assert re.fullmatch('[0-9a-f]{64}',a[5]) and int(a[6])==0
                    assert cur['pending'][0]==n
                    stats=[a+b for a,b in zip(stats,cur['pending'])]
                    cur['pending']=None;cur['pos']+=1
                if tag=='M45C8OR15_END':
                    v,j,rc=map(int,a[1:]);assert v==mode and j==cur['j'] and rc==0 and j not in legal
                    assert cur['pos']==len(cur['marks']) and cur['pending'] is None
                    legal.add(j);pts+=len(cur['marks']);cur=None
                if tag=='M45C4S_END':
                    v,j,rc,done,need=map(int,a[1:6]);assert v==mode==45 and j==cur['j'] and rc==0 and j not in legal
                    assert done==need==len(cur['marks']) and re.fullmatch('[0-9a-f]{64}',a[6])
                    row=list(map(int,a[7:]));assert len(row)==8 and row[5]==0
                    stats=[a+b for a,b in zip(stats,row)]
                    legal.add(j);pts+=need;cur=None
            if require_complete:assert cur is None
        assert legal<=expected and not (legal&analytic)
        if require_complete:assert legal==expected
        print(mode,'completed sources',len(legal),'of',len(expected),'marks',pts,'native counters',stats)
        print('remaining',mode,sorted(expected-legal))
    assert [width.count(x) for x in (15,16,17,18)]==[16,679,40,3]

if __name__=='__main__':
    path=Path(__file__).resolve().parent
    get=lambda f:(path/f).read_text()
    check(get,json.loads(get('groups.json')),'--partial' not in sys.argv)
