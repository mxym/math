"""Five rational all-221 rows. Optional args: atlas.zip, small-shelf verify.py, three-stock check.py."""
from pathlib import Path
import runpy, json,sys
from math import ceil
from fractions import Fraction as F
P=Path(__file__).resolve().parent
q=runpy.run_path(str(P/'base.py'))
globals().update({n:q[n]for n in ['r','k','ar','D','N','a','b','x','vs','L','o','A125','A127','Fa','g']})
T=L[26]-4*g;assert ar['G125']-16*D==A125
E=693*(344*r['atom769']-343*r['atom770']);I=2772*o-g-8*D
n0relax=ar['G226']-8316*172*r['atom2857'];B=vs[(16,26,30),0]
r['squares56']=4158*o+E+6*Fa+2*b[4]-56*D
r['squares92']=8316*o+12*Fa+4*b[4]+n0relax-92*D
r['c1def']=13*I-8*D+436*o;r['c2def']=2*I-6*D+730*o;r['I0']=23*I-8*D
r['NNmax']=63*T-a[5]
for j in (2,6):r['NNredtur'+str(j)]=B-j*a[5]+9*j*(j+1)//2*T
r['DNNtan2']=vs[(22,24,26),0]+2*vs[(20,26,26),0]+B-2*a[5]+3*T
rows=0
for name,face,obj,threshold in [
 ('two','',A125+L[24],4125),
 ('weak26','',4*A125+4*L[24]+T,75750),
 ('one26','',A125+L[24]+T,19021),
 ('no24','k',A125+T,20738),
 ('no20no24','lk',A125+T,20801)]:
    eq=k.copy()
    for label,sh in [('l',20),('k',24)]:
        if label not in face:continue
        eq['zero/'+label]=L[sh];eq['ag/'+label]=a[(36-sh)//2];eq['bg/'+label]=b[(32-sh)//2]
        for (tr,j),y in vs.items():
            if isinstance(tr,tuple)and sh in tr:eq['zbox/'+str((tr,j))]=y
    d=json.loads((P/(name+'.json')).read_bytes());out=obj;seen=set()
    for typ,key,rat in d['rows']:
        w=F(rat);assert (typ,key)not in seen and typ in ('e','i') and (typ=='e' or w>0)
        seen.add((typ,key));z=(eq if typ=='e'else r)[key]
        out-=w*z
    assert len(out)==221 and all(t==0 for t in out[:-1]) and out[-1]==F(d['floor'])
    assert ceil(out[-1])==threshold
    print(name, len(seen),'terms; integer bound',threshold)
    rows+=len(seen)
print('PASS',rows,'exact coefficients')
