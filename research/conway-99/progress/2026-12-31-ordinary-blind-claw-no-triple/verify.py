#!/usr/bin/env python3
"""Complete reconstruction of the adjacent claw case. No input data or search service."""
from pathlib import Path
import subprocess as sp,sys,os,tempfile,argparse
from hashlib import sha256
h=Path(__file__).resolve().parent
def run(*a,**kw):return sp.run(list(map(str,a)),check=True,**kw)
def getlines(p):return list(map(lambda l:tuple(map(int,l.split())),open(p)))
with tempfile.TemporaryDirectory() as t:
 os.chdir(t)
 for n in ('blind','clawHigh','clawC8','clawReal'):run('g++','-std=c++17','-O3',h/(n+'.cpp'),'-o',n)
 run(sys.executable,'-IB',h/'decks.py')
 with open('raw','w')as w:run('./blind',input='8 28 32 1 1 1 2 128 64\n',text=True,stdout=w)
 assert sum(1 for _ in open('raw'))==612888
 run(sys.executable,'-IB',h/'canclaw8.py','h','raw','blindh8.can')
 assert sha256(Path('blindh8.can').read_bytes()).hexdigest()=='241805663af1f4be782f70bc2078ed85b860bbfdacaf6219c1b3dc22172c308b'
 for prog,a,b,n in [('clawHigh','blindh8.can','root',5786),('clawC8','root','shell',1164),('clawReal','shell','final',1164)]:
  with open(a)as f,open(b,'w')as w:run('./'+prog,stdin=f,stdout=w)
  vals=getlines(b);assert len(vals)==n and len(set(vals))==n
 v=getlines('final');assert [r[0]for r in v]==list(range(1164));assert len({r[1]for r in v})==435
 assert all(len(x)==17 and x[3]==sum(x[5:]) and x[4]==x[5]for x in v)
 z=[sum(x[i]for x in v)for i in range(2,17)]
 print('COMPLETE literal five-tip assignments, cap/degree viable, unresolved, classification:',z,flush=True)
 assert z[0:2]==[5148594,44588]
 assert z[2]==0, 'NOT a complete exclusion'
 print('PASS all-rank: blind claw plus two isolated edges precludes a height-one station with three X neighbors.',flush=True)
