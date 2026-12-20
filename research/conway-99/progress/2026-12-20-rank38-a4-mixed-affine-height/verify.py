"""Exact certificates, Python 3 standard library, no optimizer or matrix package."""
from pathlib import Path
import json,sys,gzip,itertools
HERE=Path(__file__).resolve().parent
def load(j):
    x=list(map(int,(HERE/f'weak4_{j}.in').read_text().split()));assert x[0]==4 and len(x)==842 and not any(x[829:])
    mat=lambda d,n:[d[i:i+n] for i in range(0,len(d),n)]
    B=mat(x[1:577],24);S=mat(x[577:721],12);hh=mat(x[721:817],24);g=x[817:829]
    W=[r+[0]*12 for r in B]+[[0]*24+r for r in S];color=[i//8 for i in range(24)]+[i//4 for i in range(12)]
    assert all(sum(r)==3 for r in W) and W==list(map(list,zip(*W)))
    Q=[[10 if i==j else 2-W[i][j]-int(color[i]==color[j])-sum(W[i][t]*W[t][j] for t in range(36)) for j in range(36)] for i in range(36)]
    assert all(q>=0 for r in Q for q in r)
    return W,color,hh,g,Q
univ={(j,f):wt for j,f,wt in json.loads((HERE/'orbits.json').read_text())}
prior={}; groups={}
for line in (HERE/'prior.tsv').read_text().splitlines():
    a,b,w,src=line.split();key=(int(a),int(b));w=int(w)
    assert key not in prior and univ[key]==w
    prior[key]=w;groups.setdefault(src,set()).add(key)
assert sorted(map(len,groups.values()))==[1,1,2,2,3,5,8,121]
if len(sys.argv)>1:
    records=json.load(gzip.open(sys.argv[1],'rt'));assert {(r[0],r[1]) for r in records}==groups['atlas121']
assert len(univ)==612 and sum(univ.values())==7200 and len(prior)==143 and sum(prior.values())==1690
out={}
for j,f,wt,z in json.loads((HERE/'witnesses.json').read_text()):
    key=(j,f);assert key not in prior and key not in out and wt==univ[key];out[key]=wt
    W,c,H,g,Q=load(j)
    h=[sum(((f//7**l)%7)*H[l][i] for l in range(4))%7 for i in range(24)]+g
    scalar=next((a for a in range(1,7) if all((z[i]-a*h[i])%7==0 for i in range(36))),0);assert scalar
    assert sum(z)==21;v=[sum(x*y for x,y in zip(r,z)) for r in Q]
    assert all(a%7==0 for a in v)
    dot=sum(a*b for a,b in zip(v,z))
    assert dot==49*28;assert 10*sum(z)//7==30
    print('B%d/f%d'%(j,f),'weight',wt,'scalar',scalar,'sum z',sum(z),'zTQz',dot,'sum h',30,'sum h²',28,'sum h(h−1)',-2)
assert len(out)==3 and sum(out.values())==48
print('old exclusions: 143/612, 1690/7200; new disjoint: 3/48; cumulative: 146/612, 1738/7200; open: 466/612, 5462/7200')
