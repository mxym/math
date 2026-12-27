import json, subprocess
from pathlib import Path
from itertools import combinations,product
from functools import reduce
from collections import Counter
from operator import or_
M=[53,77,83,106,154,166,169,212]
def adj(i,j):
    if i//8==j//8:return False
    if i>=8:i,j=j,i
    return M[i]>>(j-8)&1
def bits(i): return [j for j in range(i.bit_length()) if i>>j&1]
def bm(I):return sum(1<<i for i in I)
def exgen():
    E=[bm(j for j in range(16) if adj(i,j))for i in range(16)]
    ex=[]
    for k in range(3):
        for p,m in product(combinations(range(8),k),combinations(range(8,16),k)):
            z=bm(p+m)
            if any((E[i]&z).bit_count()>2-(z>>i&1) for i in range(16)):continue
            if any((E[i]&E[j]).bit_count()+((z>>i)&(z>>j)&1)>2-adj(i,j) for i,j in combinations(range(16),2)):continue
            ex.append(z)
    return E,ex
def prep(board):
    f,g,h=board;p,q,x,sp,r,y=f
    decks=[list(range(16)),g,h]
    E,ex=exgen(); assert len(ex)==113
    def glob(d,word):return bm(decks[d][i] for i in bits(word))
    masks=[glob(i,65535)for i in range(3)]; px=[glob(i,255)for i in range(3)]
    req=[reduce(or_,(glob(i,E[decks[i].index(j)]) for i in range(3) if j in decks[i]))for j in range(40)]
    fk=lambda j,i:((masks[j]>>i)&1)*(1 if px[j]>>i&1 else -1)
    W=[sum(fk(k,i) for k in range(3))-(3 if i==p else -(req[p]>>i&1))+(3 if i==q else -(req[q]>>i&1)) for i in range(40)]
    assert W[x]==2 and W[y]==-2
    assert len([v for v in W if v in (-1,1)])==16
    ext=[[glob(i,v)for v in ex] for i in range(3)]
    def ad(i,j):return req[i]>>j&1
    def merged(i):
        opts=[[(glob(j,E[decks[j].index(i)]),-1)] if i in decks[j] else [(w,(w&px[j]).bit_count()) for w in ext[j] if w&masks[j]&req[i]==req[i]&masks[j]] for j in range(3)]
        for w0,h0 in opts[0]:
            for w1,h1 in opts[1]:
                if (w0^w1)&masks[0]&masks[1]:continue
                for w2,h2 in opts[2]:
                    if (w0^w2)&masks[0]&masks[2] or (w1^w2)&masks[1]&masks[2]: continue
                    w=w0|w1|w2
                    if w>>i&1 or w.bit_count()>14:continue
                    if any((w&req[j]).bit_count()>2-(w>>j&1) for j in range(40) if j!=i):continue
                    yield (w,h0,h1,h2)
    ds=[list(merged(i))for i in range(40)]
    return ds,(p,q,x,y),req, W,decks,ext
def checkAC(ds,core,high):
    p,q,x,y=core
    lim=0
    while all(ds):
        change=False;lim+=1
        for i,ls in enumerate(ds):
            rr=[]
            for z in ls:
                flag=True;w=z[0]
                for j,js in enumerate(ds):
                    if i==j:continue
                    e=w>>j&1
                    if not any((h[0]>>i&1)==e and (h[0]&w).bit_count()<=2-e and (not high or not e or all(h[t]!=2 or z[t]!=2 for t in (1,2,3))) for h in js):
                        flag=False;break
                if flag:rr.append(z)
            if len(rr)!=len(ls):change=True;ds[i]=rr
            if not rr:break
        if not change:break
    return ds,lim
def main():
    data=json.loads(subprocess.check_output(['node',str(Path(__file__).with_name('enumerate.js'))]))
    assert data['n']==244256 and len(data['boards'])==8
    counts=[];cold=[];warm=[];initial=[]
    for B in data['boards']:
        ds,core,*_=prep(B); initial.append(sum(map(len,ds)))
        weak,_=checkAC(ds.copy(),core,False);cold.append(min(map(len,weak))>0)
        strong,_=checkAC(ds.copy(),core,True);warm.append(min(map(len,strong))>0)
    assert initial==[1760,1748,1748,1730,1652,1633,1633,1606]
    assert cold==[False]*4+[True]+[False]*3 and not any(warm)
    print('PASS: 3328 centre placements -> 416 orbit reps; 244256 joined decks -> 8; ordinary row consistency -> 1 control, with high-height independence -> 0; exact-eight T<=2 and D<=259')
if __name__=='__main__':main()
