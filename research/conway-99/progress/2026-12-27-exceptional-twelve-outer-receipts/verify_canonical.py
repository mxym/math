from pathlib import Path
from runpy import run_path
from itertools import combinations
bs=run_path(str(Path(__file__).with_name('verify.py')))['BOARDS']
res=[]
for t,j,b,e in bs:
 zero=[(u,v) for u,v in e if not (b[u]&b[v])]
 if not zero:continue
 assert len(zero)==1
 u,v=zero[0]; p=(127^(b[u]|b[v]));assert p.bit_count()==1 and b[u].bit_count()==b[v].bit_count()==3
 assert not any((b[a]&p) and (b[c]&p) for a,c in e)
 plus=n=0
 for s in b:n+=bool(s&p)
 assert n==6 and (14-2*n)//2==1
 res.append((t,j,u,v,p.bit_length()-1))
assert [(t,j,p)for t,j,u,v,p in res]==[('T1',5,6),('T2',18,6)]
assert 2*39-2*18==42 and 25+42+2*(-8-13)==25
print('PASS: both rare boards have a unique zero-capped negative edge, a unique missed positive and one whole zero pair',res)
