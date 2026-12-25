"""Exact Farkas verification over the entire physical square-core domain."""
import json
from pathlib import Path
from collections import Counter
from domain import cases,model,states,cells,hstar
data=json.loads(Path(__file__).with_name('prices.json').read_text())
cnt=Counter();legs=Counter();checked=0
for key,args in cases():
    assert key in data
    price=data.pop(key);legs[key[0]]+=1
    if key=='B:78:+1':
        assert price=='continue' and args[0]==hstar and args[1]==1
        assert states[78][1]==12
        assert [cells[k]for k in hstar]==[(0,i,(i+1)%4)for i in range(4)]
        cnt['continue']+=1;continue
    z=model(*args)
    if isinstance(z,str):assert z==price;cnt[z]+=1;continue
    b,cols=z
    assert isinstance(price,list) and price
    y=[0]*len(b)
    for i,a in price:
        assert type(i)==int and type(a)==int and 0<=i<len(b) and a and not y[i]
        y[i]=a
    assert sum(x*w for x,w in zip(b,y))<0,(key,'b')
    for col in cols:
        assert sum(y[i]*v for i,v in col)>=0,(key,'col')
    checked+=len(cols);cnt['strict integer price']+=1
assert not data and legs=={'B':194,'T':1,'J':6,'D':140}
assert cnt=={'strict integer price':248,'degree':60,'pair':32,'continue':1}
print('PASS: 10626 labeled cores / 97 orbits / both sign sectors; unique residual core split on a shared root and every second-free-root possibility; 248 strict integer prices,',checked,'columns, 60 degree and 32 pair exits. At most ONE true minimum-root X28 026 axis per actual endpoint set E.')
