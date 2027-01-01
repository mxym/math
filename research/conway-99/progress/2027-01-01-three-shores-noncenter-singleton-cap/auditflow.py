"""Fail-closed source-identity accounting for the three R-negative search programs."""
from hashlib import sha256
import json
H=lambda b:sha256(b).hexdigest()
def extract_indices(inp,out):
 # Compare the actual physical root bytes, not its nonunique parent number.
 it=iter(enumerate(inp));keep=[]
 for b in out:
  for i,a in it:
   if a==b:
    keep.append(i);break
  else:raise AssertionError('output is not an ordered subsequence of input')
 return keep
def audit_stage(nm,limit,block,q):
 ins=block.splitlines(keepends=True);outs=q.stdout.splitlines(keepends=True)
 keep=extract_indices(ins,outs)
 ls=q.stderr.decode().splitlines()
 assert ls and sum(line.startswith('END ') for line in ls)==1
 z=ls[-1].split()
 assert len(z)==(11 if nm=='capLdirect' else 17) and z[0]=='END'
 rec=list(map(int,z[1:5]));assert min(rec)>=0
 assert z[5::2][:3]==['FIN','EXT','SURV']
 fin,ext,surv=map(int,z[6:11:2]);assert min(fin,ext,surv)>=0
 ng,passn=rec[1:3]
 # All above-limit and all permissive roots are emitted, verbatim in input order.
 assert rec[0]==len(ins) and ng+passn==len(keep) and surv<=ng+passn and passn<=surv
 if nm!='capLdirect':
  assert z[11]=='GUARDS' and z[14]=='FULL'
  inner,other,full,nfull=map(int,z[12:14]+z[15:17]);assert min(inner,other,full,nfull)>=0
  # Both flags promote a full negative diagram to a kept root; they cannot certify a removal.
  assert inner+other<=surv
 if not outs:assert rec[1]==rec[2]==surv==0
 return [nm,limit,rec,keep,H(block),H(q.stdout),ls[-1]]
def verify_chain(block,logs,sched):
 assert 1<=len(logs)<=len(sched)
 run=block.splitlines(keepends=True)
 for (nm,g),(nm1,g1,rec,chosen,hs,ho,end) in zip(sched,logs):
  assert (nm,g)==(nm1,g1) and run and rec[0]==len(run) and rec[1]+rec[2]==len(chosen)
  assert H(b''.join(run))==hs and chosen==sorted(set(chosen))
  assert all(0<=i<len(run) for i in chosen)
  run=[run[i] for i in chosen];assert H(b''.join(run))==ho
 assert not run and logs[-1][2][1:3]==[0,0], 'OPEN or guarded final roots'
 return [r[2] for r in logs]

