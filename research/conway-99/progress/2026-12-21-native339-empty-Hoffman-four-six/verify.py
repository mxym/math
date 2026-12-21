#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import gzip, json, sys

root=Path(__file__).parent
data=json.loads((root/'certificate.json').read_text())
with gzip.open(sys.argv[1], 'rt') as fb:
    j=json.load(fb)

def vec(z): return tuple(map(F,z))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(k,a): return tuple(k*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def addall(*args):
    return tuple(map(sum,zip(*args)))

Ineq={k:vec(z) for k,z in j['ie']}
v={k:vec(z) for k,z in j['native'].items()}
one=v['_o']
assert len(one)==138
T=sub(v['C123'],mul(99,one))
E=mul(693,Ineq['atom770'])
I=addall(v['C028'],mul(-12,T),mul(2,E))
R=mul(693,Ineq['atom486'])
D=mul(99,v["nonneg('C', (-1, 37, -1))"])
H=v['C222']
N=sub(sub(v['C339'],mul(231,one)),mul(22,H))
Eq={'_o':one,'extra0':N}
Eq.update({'U'+s:v['U'+s] for s in ('018','024','026','121','230')})
Eq['A13_exact']=addall(mul(8316,Ineq['atom420']),mul(1386,Ineq['atom784']),
                     mul(-196,I),mul(-1716,T),mul(372,E))
Ineq.update({'N337_floor':sub(v['G337'],mul(97150,one)),
             'N14_cap':sub(mul(4,one),v['G014']),
             'e1_339':sub(sub(N,T),E),
             'tightdouble':addall(D,mul(-140,I),mul(2,R),mul(-96,T),mul(40,E)),
             'doublesite':addall(D,mul(-130,I),mul(-48,T),mul(4,E))})
for k,z in data['geometry'].items():
    val=addall(*(mul(F(a),Ineq['atom'+i]) for i,a in z.items()))
    (Ineq if k.startswith('i:') else Eq)['geom'+k]=val

targets=[H,mul(-1,H)]
bounds=[F(43671209,11683560),-F(673167514,102566865)]
for (irows,erows),target,bound in zip(data['certificates'],targets,bounds):
    assert all(F(a)>0 for k,a in irows)
    assert dict(erows)['_o']==str(bound)
    assert addall(*(mul(F(a),table[k])
                    for rows,table in ((irows,Ineq),(erows,Eq))
                    for k,a in rows))==target
    print('Exact:',bound,'with',len(irows),'inequalities and',len(erows),'equalities')
assert 3<bounds[0]<4 and 6<-bounds[1]<7
print('4 <= C222 <= 6')

