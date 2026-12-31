import json,sys,os,itertools,hashlib,subprocess,tempfile
from pathlib import Path
from functools import lru_cache
import importlib.util
import numpy as np
from collections import Counter
BASE=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def module(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def init(pole,chart,rows=None):
 global gg,cc,ctx,old,masks
 pole=Path(pole).resolve();chart=Path(chart).resolve()
 j=json.loads((BASE/'deps.json').read_text())
 for d,u in ((pole,'poles'),(chart,'charts')):
  for k,h in j[u].items():assert digest(d/k)==h,(u,k)
 gg=module('pole_generator',pole/'verify.py');sys.path.insert(0,str(chart));cc=module('root_charts',chart/'charts.py')
 with tempfile.TemporaryDirectory() as t:
  if rows is None:rows=Path(t)/'rows';subprocess.run([sys.executable,'-IB',str(pole/'verify.py'),str(rows)],check=True)
  assert digest(rows)==j['rows'];vals=dict(json.loads(a)for a in Path(rows).read_text().splitlines())
 masks={i:r.split()[-1]for i,r in vals.items()if r.startswith('LIVE ')};assert len(masks)==80;old={};ctx={}
 for i,pars in enumerate(gg.gen(6)):
  if i not in masks:continue
  d=gg.board(*pars);old[i]=d;F=np.array(list(d),dtype=int);sz=np.array(list(d.values()),dtype=int);G=(F.T*sz)@F;q=np.r_[[1]*4,[2]*4];g12=np.block([[G,7*F[4:8].T+2*q[:,None]],[7*F[4:8]+2*q[None,:],21*np.eye(4,dtype=int)+2]]);ctx[i]=g12
 cc.core=core
 return cc,ctx
@lru_cache(None)
def core(i):
 d=old[i];S=list(d);F=[];n=[];prev=[]
 def add(k,ls,m):
  if not m:return
  assert m>0;F.append((*S[k],*ls));n.append(m);prev.append(k)
 for k,(s,N)in enumerate(d.items()):
  if k<4:add(k,[-int(k in(h,(h+1)%4))for h in range(4)],N);continue
  if k<8:add(k,[3*int(k==4+h)for h in range(4)],N);continue
  if not any(s):continue
  wing=[c for c in range(4)if s[c]<0];bit=[c for c in range(4)if s[4+c]<0]
  p=[-int(len(wing)==len(bit)==1 and (wing[0],bit[0])in(((h+3)%4,h),((h+2)%4,(h+1)%4)))for h in range(4)]
  if any(p):assert sum(p)==-1;add(k,p,1);N-=1
  add(k,[0]*4,N)
 k=S.index((0,)*8);B=d[S[k]]
 for m in range(16 if B>=41 else 15):add(k,[-((m>>h)&1)for h in range(4)],1)
 e=np.zeros((len(S),len(S)),int);e[np.tril_indices(len(S))]=list(map(int,masks[i]));e+=np.tril(e,-1).T;e=e[np.ix_(prev,prev)].copy();e[np.diag_indices_from(e)]|=1
 return np.array(F),np.array(n),e,B
def pairs(i):
 r=[cc.united(i,c)[0]for c in range(4)];L=[]
 for c in (0,1):
  L.append([(a,b)for a in range(len(r[c][-1]))for b in range(len(r[c+2][-1]))if cc.pt(i,c,a)==cc.pt(i,c+2,b)])
 return L
