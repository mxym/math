"""Validate the benchmark labels and run each allowed small-component orientation. No timeout is used."""
import json, subprocess
from pathlib import Path
import numpy as np
from mmeta import fromhex,INPUT,UU,domain
D=Path(__file__).resolve().parent
F=json.loads((D/'small-inputs.json').read_text()); _,H,*_=domain(6,0)
A=fromhex(INPUT[UU[6]])
for j in (13,26,27):
 s=F[str(j)];t=iter(map(int,s.split()));assert next(t)==4
 mat=lambda n,m:np.asarray([[next(t)for _ in range(m)]for _ in range(n)])
 W=mat(24,24);B=mat(12,12);K=mat(4,24);J=mat(2,12)
 assert all(set(np.flatnonzero(W[i]))==A[i]for i in range(24));assert np.array_equal(H,K)
 assert np.array_equal(B,B.T) and np.all(B.sum(axis=1)==3) and set(B.ravel())=={0,1} and np.diag(B).sum()==0
 assert (J[0]@(3*np.eye(12,dtype=int)-B)%7==0).all() and J[0].sum()%7==0 and J[0].any() and not J[1].any()
 n=next(t);lines=set(t);assert n==len(lines)==5 and lines=={7,764,1030,1331,1722}
 r=subprocess.run([str(D/'joinpfcheck'),'1','2401','1','1','150','1',str(D/'mmeta6.in')],input=s,text=True,stdout=subprocess.PIPE,check=True);print('B',j,flush=True);print(r.stdout,end='',flush=True)
 assert 'SUMMARYJOIN 1 1 2401 1 684 2 484 292 555386' in r.stdout
 assert any(q.startswith('ACSTARS 292 0 ')for q in r.stdout.splitlines())
