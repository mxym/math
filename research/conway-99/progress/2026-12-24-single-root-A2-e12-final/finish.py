#!/usr/bin/env python3
"""Combine the public 4160/4264 base and the two exact terminal streams, checking every old OPEN exactly once.
Usage: python finish.py BASEDIR [--full]. BASEDIR is the prior 2026-12-24-single-root-A2-e12 directory.
Files alongside this script: audit.py (new), extra97.txt, extra7.txt.
Default: independently recheck all NEW leaves and their exact equality to the old OPEN keyset. --full rechecks old+new leaves together.
"""
import base64,collections,json,pathlib,subprocess,sys,tempfile,zlib
R=pathlib.Path(__file__).resolve().parent;B=pathlib.Path(sys.argv[1])
T={"g0":(0,1,0),"g2":(2,1,0),**{f"g1a{s}":(1,4,s) for s in range(4)}}
def records(data):
 out={}
 for s in data.splitlines():
  if not s.strip() or s.startswith('GROUP '):continue
  p=s.split();assert len(p)==6 and p[0]=='E12';i=tuple(map(int,p[1:5]));assert i not in out;out[i]=p[5]
 return out
def decode(tag):
 a=json.loads((B/(tag+'.json')).read_text())
 return records(b''.join(zlib.decompress(base64.b64decode(s)) for s in a).decode())
def pretty(table):
 return ''.join('E12 '+' '.join(map(str,key))+' '+v+'\n' for key,v in sorted(table.items()))
base={t:decode(t) for t in T};allbase={}
for d in base.values():assert not(set(d)&set(allbase));allbase.update(d)
old={i for i,v in allbase.items() if v=='OPEN'};assert len(allbase)==4264 and len(old)==104 and {k[:3] for k in old}=={(1,4,4)}
a=records((R/'extra97.txt').read_text());b=records((R/'extra7.txt').read_text())
assert len(a)==97 and len(b)==7 and not(set(a)&set(b)) and set(a)|set(b)==old and all(v!='OPEN' for v in [*a.values(),*b.values()])
delta={**a,**b};full='--full' in sys.argv
with tempfile.TemporaryDirectory() as tmp:
 for tag,group in base.items():
  if not full and not (set(group)&old):continue
  D={i:delta.get(i,v) for i,v in group.items() if full or i in old}
  p=pathlib.Path(tmp)/(tag+'.txt');p.write_text(pretty(D))
  args=[sys.executable,str(R/'audit.py'),str(B/'mother.js'),str(p),*map(str,T[tag])]
  if not full:args+=['--prefix']
  subprocess.run(args,check=True)
print('PASS: original 4264 = 4160+104, each of those 104 covered exactly once; no OPEN. Eleven-edge census is separate.')
