"""Rebuild the eight signed 016/121 one-dark charts and their permitted outside signatures."""
from pathlib import Path
import runpy, json
from collections import Counter
def generate(native,out):
 G=runpy.run_path(str(native));A=G['A'];Z=G['zz'];bs=set()
 for p,q in G['orbs']:
  for board in G['boards'](p,q,(1,)):
   dark=[i for i,t in enumerate(board)if t in(7,8)]
   if len(dark)==1 and Z[board[dark[0]]]==(2 if dark[0]<8 else -2):bs.add(board)
 assert len(bs)==8
 core=[];role=[];sign=[];external=[];modes=Counter()
 for b in sorted(bs):
  p,q=b.index(0),b.index(1);x=next(i for i,t in enumerate(b)if t in(7,8));s=1 if x>=8 else -1
  p,q=(p,q)if s==1 else(q,p);sw0=(1,0,2,6,5,4,3,8,7,9)
  t=[(v if s==1 else sw0[v])for v in b];f=[s*(1 if i<8 else -1)for i in range(16)]
  assert f[p]==1 and f[q]==f[x]==-1 and t[p]==0 and t[q]==1 and t[x]==8
  d=lambda a,i:3 if a==i else -(A[i]>>a&1);ds=[d(p,i)-d(q,i)for i in range(16)]
  assert all((ds[i]-Z[t[i]])%2==0 for i in range(16))
  D=[(ds[i]-Z[t[i]])//2-f[i]-d(x,i)for i in range(16)];FW=[(ds[i]+Z[t[i]])//2-f[i]for i in range(16)]
  assert set(D)=={-1,0,1} and max(map(abs,FW))==1 and D[p]==1 and D[q]==D[x]==-1
  r0=[i for i in range(16)if D[i]==1 and A[p]>>i&1];assert len(r0)==1;r,=r0
  assert f[r]==-1 and not any(A[r]>>v&1 for v in(q,x))
  nm=sum((y<0)<<i for i,y in enumerate(D));pm=sum((y>0)<<i for i,y in enumerate(D))
  dq=(A[q]&nm).bit_count();assert dq<=1 and (A[q]&nm)&~A[r]==0
  assert (A[p]&nm)==1<<q; assert (A[x]&pm&A[q]).bit_count()==0;assert (A[x]&pm&A[p]).bit_count()==0
  goodtip=sum((t[i]==5)<<i for i in range(16));assert goodtip.bit_count()==2 and (goodtip&A[x]).bit_count()==2-dq
  modes[dq]+=1;ix=[p,q,x,r]+[i for i,y in enumerate(D)if y<0 and i not in(q,x)]+[i for i,y in enumerate(D)if y>0 and i not in(p,r)]+[i for i,y in enumerate(D)if y==0]
  assert [D[i]for i in ix]==[1,-1,-1,1,-1,-1,1,1,1]+[0]*7
  core.append([sum((A[i]>>u&1)<<k for k,u in enumerate(ix))for i in ix]);role.append([t[i]for i in ix]);sign.append([f[i]for i in ix]);ops=[[]for t in range(10)]
  for m,old in G['model'](list(b))[2]:
   ops[old if s>0 else sw0[old]].append(sum((m>>i&1)<<k for k,i in enumerate(ix)))
  external.append(ops)
 assert modes=={0:4,1:4}
 text=lambda obj:str(obj).replace('[','{').replace(']','}')
 out.write_text('const int core[8][16]='+text(core)+';\nconst int co_f[8][16]='+text(sign)+';\nconst int co_role[8][16]='+text(role)+';\nconst int POP[10]='+text(list(G['pop']))+';\nconst int R[10][10]='+text(G['row'])+';\nconst vector<int> FPT[8][10]='+text(external)+';\n')
 print('eight charts, four with each possible minority degree of q',dict(modes),flush=True)
 return core,role,sign,external,list(G['pop']),G['row']
