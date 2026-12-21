#!/usr/bin/env python3
"""Universal fixed-extension four-family/016 trade. Usage: python verify.py CHART.json.gz"""
from fractions import Fraction as F
from pathlib import Path
import sys, gzip, json, hashlib
q=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('allrank-trip-joint-reduced.json.gz')
assert hashlib.sha256(q.read_bytes()).hexdigest()=='f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686'
with gzip.open(q,'rt') as fin:t=json.load(fin)
N=t['native'];rs=dict(t['ie']);assert len(t['basis'])==120 and t['rank']==3471
proof=json.loads(r'''{"rank":40,"abs":["024","026","121","125","228"],"obj":"016","bound":"708/11","i":[["fix:S","2190896/7823739"],["fix:nn:(0, 'W', (0, 20, 0, 0))","504/1027"],["fix:nn:(1, 'W', (-7, 91, 2, 3))","72043868/1185415"],["fix:nn:(1, 'W', (0, 20, 0, 0))","84/1027"],["fix:nn:(1, 'W', (-7, 101, 2, 3))","14/14885"],["fix:nn:('T0', 'W', (-6, 94, 3, 3, 3))","63616/33641"],["fix:nn:('T0', 'W', (0, 22, 0, 0, 0))","7952/33641"],["fix:nn:('T0', 'W', (-6, 86, 2, 3, 3))","7779328/711249"],["fix:nn:('T0', 'W', (-8, 100, 1, 2, 2))","3889664/711249"],["fix:nn:('T0', 'W', (-5, 71, 2, 3, 3))","1572224/64659"],["fix:nn:('T0', 'W', (-6, 72, 1, 1, 3))","2483296/711249"],["fix:nn:('T0', 'W', (-6, 68, 1, 1, 2))","47712/14885"],["fix:nn:('T0', 'W', (-6, 68, 1, 1, 1))","23856/14885"],["fix:nn:('T0', 'W', (-5, 55, 1, 1, 1))","2982/2321"],["fix:nn:('T1', 'W', (-7, 99, 2, 3, 1))","420000/370051"],["fix:nn:('T1', 'W', (1, 31, 0, 2, 0))","801024/370051"],["fix:nn:('T1', 'W', (-8, 100, 1, 2, 2))","260224/33869"],["fix:nn:('T1', 'W', (-8, 100, 1, 1, 2))","130112/33869"],["fix:nn:('T1', 'W', (-6, 68, 1, 2, 1))","5712/2977"],["fix:nn:('T1', 'W', (-5, 71, 2, 3, 1))","60128/237083"],["fix:nn:('T1', 'W', (-5, 57, 2, 2, 1))","91904/237083"],["fix:nn:('T1', 'W', (-5, 67, 1, 3, 1))","34608/14885"],["fix:nn:('T2', 'W', (-7, 99, 1, 2, 3))","55216/370051"],["fix:nn:('T2', 'W', (-6, 72, 1, 2, 2))","157504/711249"],["fix:nn:('T2', 'W', (-7, 91, 1, 3, 1))","89024/237083"],["fix:nn:('T2', 'W', (-8, 100, 1, 1, 2))","78752/711249"],["fix:nn:('T2', 'W', (-3, 35, 1, 1, 1))","672/14885"],["fix:nn:('T2', 'W', (-4, 44, 1, 1, 1))","196/2321"],["fix:nn:('T3', 'W', (0, 24, 0, 0, 0))","14/44655"],["fix:nn:('T3', 'W', (-4, 58, 0, 0, 3))","28/6963"]],"e":[["affine","708/11"],["abs:024","-29789/654940"],["abs:121","-5/33"],["abs:026","-1/66"],["abs:125","-4/33"]]}''')
V=[F(x)*8 for x in N['U016']]
price={'024':F(29789,654940),'026':F(1,66),'121':F(5,33),'125':F(4,33)}
for k,c in price.items():V=[v+8*c*F(x)for v,x in zip(V,N['U'+k])]
V=[v-F(708,11)*F(x)for v,x in zip(V,N['_o'])]
assert len(proof['i'])==30 and len(dict(proof['i']))==30
for k,coef in proof['i']:
 assert k.startswith('fix:') and F(coef)>0
 V=[v-F(coef)*F(x)for v,x in zip(V,rs[k[4:]])]
assert not any(V)
print("All 120 coordinates cancel with 30 strictly positive original terms; no vanishing shell was imposed.")
for r in [36,38,40,42]:
 p=7**((44-r)//2)+1
 print('rank',r,'whole weighted count >=',F(708*p,88),'and N016+66*D4 >=',F(66*p,8))
print('Rank 38 with no020 needs at least 20 distinct directions among 024,026,121,125.')
