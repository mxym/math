"""Rebuild all physical cores, then verify rational separation using integers only."""
from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
from subprocess import run
import json,base64,lzma
from frames import reps,visit
from basecheck import model
from extend import gen
H=Path(__file__).resolve().parent
def first():
 bases=sum((visit(r)for r in reps),[]);assert len(reps)==29 and len(bases)==194
 prices=json.loads((H/'stage1.json').read_text())
 rest=[]
 for k,(X,Y) in enumerate(bases):
    if str(k) not in prices:rest.append(k);continue
    pr=prices.pop(str(k));b,cols=model(X,Y);y=[0]*len(b)
    for i,c in pr:assert type(i)==int and 0<=i<len(b) and type(c)==int and c and not y[i];y[i]=c
    assert sum(v*w for v,w in zip(b,y))<0
    for col in cols:assert sum(y[i]*c for i,c in col)>=0
 assert not prices and len(rest)==24
 K,stats=gen(bases,rest)
 assert stats=={'extensions on retained orientations':10909,'distinct full boards before PSD':3916} and len(K)==2755
 return K
def make_stream(K,prices):
 def price(p):
    assert p and all(type(i)==int and type(c)==int for i,c in p)
    return ' '.join(map(str,[len(p)]+[v for q in p for v in q]))
 rows=[str(len(K))];t=Counter()
 for (_,B),d in zip(K,prices,strict=True):
    rows.append(' '.join(map(str,B)));typ,p=d
    if typ=='U':
        t['direct boards']+=1;rows.append('U '+price(p))
    else:
        assert typ=='T';t['conditioned boards']+=1;rows.append('T '+str(len(p)))
        for mask,q in p:
            if q=='neg':line='N'
            elif q=='uncovered':line='M'
            else:assert isinstance(q,list);line='P '+price(q)
            rows.append(str(mask)+' '+line);t['conditioned branches']+=1
 return '\n'.join(rows)+'\n',t
def decoded():
 raw=lzma.decompress(base64.b64decode(''.join(p.read_text().strip()for p in sorted(H.glob('prices.*.b64'))),validate=True))
 it=iter(raw)
 def var():
    v=0;t=0
    while True:
        a=next(it);v+=(a&127)<<t
        if a<128:return v
        t+=7;assert t<70
 def price():
    y=[]
    for i in range(354):
        w=var()
        if w:y.append((i, -1-w//2 if w&1 else w//2))
    return y
 R=[]
 for n in range(2755):
    k=next(it);assert k in (0,1)
    if k==0:R.append(('U',price()));continue
    sub=[]
    for j in range(var()):
        mask=var();t=next(it);assert t in(0,1,2)
        sub.append((mask,('neg','uncovered')[t] if t<2 else price()))
    R.append(('T',sub))
 assert next(it,None) is None
 return R
def main():
 K=first();args=decoded()
 stream,t=make_stream(K,args)
 with TemporaryDirectory() as tmp:
    exe=str(Path(tmp)/'verify-columns')
    run(['c++','-std=c++17','-O2',str(H/'columns.cpp'),'-o',exe],check=True)
    run([exe],input=stream,text=True,check=True)
 print('PASS: 194 endpoint frames -> 24 -> 3916 full-support orbits -> 2755 exact positive-semidefinite candidates. All terminal cases excluded:',dict(t),'. No minimum-two-root X28 axis.')
if __name__=='__main__':main()
