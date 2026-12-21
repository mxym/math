#!/usr/bin/env python3
"""Rank-38 physical 018, 026, 337 envelope, directly in the 138 physical chart; Python stdlib only."""
import sys,hashlib,gzip,json,tarfile,math
from functools import cache
from pathlib import Path
from fractions import Fraction as F
here=Path(__file__).resolve().parent
j=json.load(gzip.open(sys.argv[1],'rt'))
def sh(a):return hashlib.sha256(a).hexdigest()
assert sh(json.dumps(j,sort_keys=True,separators=(',',':')).encode())=='15399a77b63044ffd5edcd70166a30efda2f88f253bb81b4be3bfd39966ef7f8'
fn=Path(sys.argv[2])
if tarfile.is_tarfile(fn):
 with tarfile.open(fn) as t:
  v=[m for m in t if m.name.split('/')[-1]=='certificates.json.gz'];assert len(v)==1
  buf=gzip.decompress(t.extractfile(v[0]).read())
else:buf=gzip.decompress(fn.read_bytes())
assert sh(buf)=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7'
N=j['native'];A=dict(j['ie'])
@cache
def nr(k):return tuple(map(F,N[k]))
@cache
def ar(k):return tuple(map(F,A[k]))
def add(terms):
 out=[F(0)]*len(nr('_o'))
 for c,a in terms:
  for i,v in enumerate(a):
   if v:out[i]+=c*v
 return tuple(out)
o=nr('_o');S={};I={}
for rec in json.loads(buf):
 assert rec['name'].startswith('GLOBAL-')
 for sd,book in [('i',I),('e',S)]:
  for tag,v,w in rec[sd]:
   if tag[0]!='color':continue
   if sd=='i':assert F(w)>0
   key=json.dumps([tag,sd],separators=(',',':'));vs=add((F(c),ar('atom'+i))for i,c in v.items())
   if key in book:assert book[key]==vs
   book[key]=vs
I.update({'G121cap':add([(2772,o),(-1,nr('G121'))]),'G016cap':add([(2300,o),(-1,nr('G016'))]),'cold9':add([(83160,o),(9,nr('G020')),(-52,nr('G016')),(-84,nr('G014'))])})
I['cold9univ']=add([(83160,o),(9,nr('G020')),(-52,nr('G016'))])
I.update({'round9':add([(63855,o),(9,nr('G020')),(-40,nr('G016'))]),'fano256':add([(256,o),(-1,nr('G014'))]),'G014016':add([(6930,o),(-3,nr('G016')),(-7,nr('G014'))]),'orth24':add([(1386,o),(172,nr('U024')),(-1,nr('G121'))])})
table={'Price8_1':'362317/8','Price27_3':'80632479/592','016':'1251605027400/14520659773','127':'1251605027400/14520659773','026':'1070833457/7712','228':'44991874059105971389/9201756448212696'}
table['COV_020_230']='28413016734363217978/1272794014750599'
table['COV_024_230']='1695643423180/437490509'

seen=set()
bounds={}
for f in sorted(here.glob('*.json')):
 d=json.loads(f.read_text());t=d['target'];assert t not in seen;seen.add(t)
 cond=not t.startswith('Price');rhs=F(table[t]);assert(d['scope'],d['s'],d['abs'],F(d['rhs']))==(0,1,'018,337'if cond else '',rhs)
 lhs=[]
 for (s,k),w in d['ii']:
  assert s in ('A','D')and (k not in ('cold9','G014016') or cond)and F(w)>0
  lhs.append((F(w),ar(k)if s=='A'else I[k]))
 for (s,k),w in d['ee']:
  assert s=='D'or(cond and s=='N'and k in ('U018','U337'))
  lhs.append((F(w),S[k]if s=='D'else nr(k)))
 if cond:
  targs=t[4:].split('_') if t.startswith('COV_')else[t]
  obj=[(344,nr('U'+q))for q in targs]
 else:
  a,b=map(int,t[5:].split('_'))
  obj=[(a,nr('G018')),(344,nr('U026')),(b,nr('G337'))]
 assert add(lhs)==add(obj+[(-rhs,o)])
 bounds[t]=rhs
 print(t,rhs,'terms',len(d['ii']),len(d['ee']))
assert seen==set(table)
assert math.ceil(bounds['Price8_1']/8)==5662 and 2*math.ceil(bounds['026']/2)==138854
assert 2*math.ceil(bounds['016']/2)==88 and math.ceil(bounds['127'])==87 and math.ceil(bounds['228'])==4890
assert math.ceil(bounds['COV_020_230'])==22324 and math.ceil(bounds['COV_024_230'])==3876
