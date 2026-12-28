#!/usr/bin/env python3
from collections import Counter
from itertools import combinations,combinations_with_replacement
import argparse,hashlib,json
from pathlib import Path
def descriptor(Y,e):
    m=int(Y[0]);bits=int(Y[1]);pairs=list(combinations(range(5),2))
    ed=[(i,j) for q,(i,j) in enumerate(pairs) if (bits>>q)&1]
    ne=[{b if a==v else a for a,b in ed if a==v or b==v} for v in range(5)]
    PP=set(range(m,5));MM=set(range(m));u,v=e;h=int(bool(ne[u]&ne[v]&MM));a,b=len(ne[u]&MM),len(ne[v]&MM)
    k,l=sorted((1+a-h,1+b-h));c=1-h
    assert k+l-c==m+1 and 1<=k<=l<=4
    return (k,l,c,sum(i in PP and j in PP for i,j in ed))
def do(archive,maxonly=False):
    assert hashlib.sha256(archive.read_bytes()).hexdigest()=='990d2720a25b7c586a4246119a59cce11a5a45754a65fd282a3343d10e8d66aa'
    rows=json.loads(archive.read_text())['rows'];debit={};full={};types=set();E=list(combinations(range(5),2))
    for key in sorted(rows):
        m,b=map(int,key.split('.'));ep=[(i,j) for z,(i,j) in enumerate(E) if i>=m and b>>z&1]
        assert len(ep)==rows[key]['p_edges']
        d=[descriptor((m,b),e) for e in ep];types.update(d)
        debit[key]=[list(x) for x in d]
        if m==3 and d:assert len(d)==1;full[key]=d[0]
    assert full=={'3.676':(1,4,1,1),'3.680':(2,3,1,1),'3.684':(1,3,0,1),'3.716':(2,2,0,1)}
    def pop(x):return x.bit_count()
    result={}
    for j in (0,1,2):
        P=[(0,1),(2,3)][:j]; pn=[sum(1<<(b if a==i else a) for a,b in P if i in (a,b)) for i in range(4)]
        for S in range(16):
            k=pop(S);rows=[]
            for ts in combinations_with_replacement(range(1,16),k):
                if any(pop(S&T)>1 for T in ts):continue
                if any(pop(A&B)>1 for A,B in combinations(ts,2)):continue
                if any(sum((T>>p)&1 for T in ts)>2-((S>>p)&1)-pop(pn[p]&S) for p in range(4)):continue
                out=[];ok=True
                for T in ts:
                    l=pop(T);c=pop(T&S);e=1+sum(not(((1<<a)|(1<<b))&(S|T)) for a,b in P)
                    if (min(k,l),max(k,l),c,e) not in types:ok=False;break
                    out.append(T)
                if not ok:continue
                assert sum((S|T)==15 for T in out)<=(0,1,1,2,4)[k]
                rows.append(out)
            result[f'{j}.{S}']=rows
    return {'outgoing':result,'marked_shape_edges':debit,'shape_edge_tuple':['smaller degree','larger degree','common positive count','positive edges of Y']}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('--dump',type=Path);s=p.parse_args();out=do(s.archive)
    if s.dump:s.dump.write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
    print('PASS all 62 shape debits; four full-cover types; negative star column counts by j:',[sum(len(v) for k,v in out['outgoing'].items() if k.startswith(str(j)+'.')) for j in range(3)])

