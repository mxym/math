#!/usr/bin/env python3
from pathlib import Path
rows=(Path(__file__).resolve().parent.parent/'terminal'/'machine.txt').read_text().strip().split('_')
assert len(rows)==8 and all(len(r)==6 for r in rows)
M={q+str(i):r[3*i:3*i+3] for q,r in zip('ABCDEFGH',rows) for i in (0,1)}
def incoming(q):return {k+':'+v[:2] for k,v in M.items() if v[2]==q}
for q,edges in dict(A='A1:1R B0:1R H1:1R',B='F0:1R',C='A0:1R',
    D='C0:0R D1:0L G0:0L',E='D0:0L E1:1L',F='E0:0L F1:1L',
    G='B1:0R C1:1R',H='G1:0R').items():assert incoming(q)==set(edges.split())
def conf(q,l,r):return q,0,{i-len(l) for i,c in enumerate(l+r) if c=='1'}
def step(q,h,o):
    w,d,z=M[q+str(int(h in o))]
    if w=='1':o.add(h)
    else:o.discard(h)
    return z,h+(1 if d=='R' else -1),o
def run(cfg,n):
    for _ in range(n):cfg=step(*cfg)
    return cfg
def shift(cfg,k):return cfg[0],cfg[1]+k,{i+k for i in cfg[2]}
def test():
    for s in range(1,20):
        for L in ('','1011001'):
            for R in ('','10111'):
                old='0'+'1'*(s-1)+'01'
                got=run(conf('E',L+old,'0'+R),s+6)
                assert got==shift(conf('E',L,'0'+'1'*s+'00'+R),-len(old))
    count=0
    for j in range(1,9):
        for b in range(j,j+5):
            w,h,v=2*j-1,2*j-2,2*b+4
            for tail in ('1','0001011','11101001'):
                R='1001100'+tail
                c=conf('C','1'*v+'00'+'1'*h,R)
                post=run(c,h+v+5)
                target=conf('F','','0'+'1'*v+'0'*(h+5)+'1100'+tail)
                assert post==shift(target,-(h+v+3))
                ordinary=conf('E','','0'+'1'*(2*b+1)+'0'*(2*j+4)+'1100'+tail)
                canon=run(ordinary,4*b+12)
                assert canon==shift(target,canon[1])
                if j>=2:
                    precursor=conf('E','1'*(v-1)+'0'+'1'*w+'0010101','0'+tail)
                    port=run(precursor,15+2*w+3)
                    assert port==shift(conf('C','1'*v+'00'+'1'*h,R),port[1])
                    assert run(port,h+v+5)==shift(target,port[1]-h-v-3)
                count+=1
    cfg=conf('C','1'*6+'00','10011001')
    t=0
    while cfg[0]!='Z' and t<1000000:cfg=step(*cfg);t+=1
    assert cfg[0]=='Z' and len(cfg[2])==403
    print('8 incoming-edge sets; 76 exterior-preserving header tests;',count,'full-tape interfaces')
    print('Assigned b=j=1 native terminal:',t,'steps and',len(cfg[2]),'ones')
if __name__=='__main__':test()
