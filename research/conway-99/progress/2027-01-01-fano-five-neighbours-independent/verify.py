#!/usr/bin/env python3
import importlib.util,sys
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P));import physical as p,finite
if __name__=='__main__':
 bp=Path(sys.argv[1]);s=importlib.util.spec_from_file_location('pairboard',bp/'boards.py');b=importlib.util.module_from_spec(s);s.loader.exec_module(b)
 p.init(b);p.configs();F=finite.table();print('finite 55/766; named charts 20+10 at each end; boards',len(p.AR),len(p.replist),flush=True)
 with TemporaryDirectory()as tmp:
  q=Path(tmp);ax=q/'axes';ar=q/'room';exe=q/'check';p.write_axes(F,ax);run(['g++','-O3','-std=c++17',str(P/'search.cpp'),'-o',str(exe)],check=True)
  c=[0]*4;tot=wits=mx=0
  for rn,w in p.replist:
   p.write_room(rn,ar);res=run([str(exe),str(ax),str(ar)],text=True,capture_output=True,check=True)
   assert not res.stdout,res.stdout
   v=res.stderr.split();assert len(v)==18 and v[6:13]==['H','0','0','0','0','inc','0'] and v[13]=='nodes',v
   r=int(v[1]);a=list(map(int,v[2:6]));n,m=int(v[14]),int(v[15]);assert n>0 and v[16]=='wits'
   c=[x+y for x,y in zip(c,a)];tot+=n;mx=max(mx,m);wits+=int(v[17]);print('board',rn,w,r,a,n,m,int(v[17]),flush=True)
  print('PASS',c,tot,mx,wits,flush=True)
