import os,sys,json,subprocess,shutil,tempfile,runpy,math
from pathlib import Path
D=Path(__file__).resolve().parent;X=runpy.run_path(str(D/'model.py'));s=37
H=list(X['hs'](37,6));assert len(H)==9
def pre(upstream):
 # Preserve the exact published 29-case check, not only its worst-case lower bound.
 proc=subprocess.run([sys.executable,'-IBu',str(upstream/'verify.py')],cwd=upstream,capture_output=True,text=True,check=True)
 assert proc.stdout.strip().endswith('PASS') and 'checked 37 roots 29' in proc.stdout
 good=set()
 for z in sorted(upstream.glob('price-37-*.jsonl')):
  for row in z.read_text().splitlines():
   q,(den,_,v)=json.loads(row)
   if v<=129*den:good.add(tuple(q))
 assert len(good)==5
 count=0;todo=[];allq=0;live=[]
 with tempfile.TemporaryDirectory()as wd:
  exe=Path(wd)/'meet';subprocess.run([shutil.which('g++')or'c++','-std=c++17','-O3',str(D/'meet.cpp'),'-o',str(exe)],check=True)
  for j,h in enumerate(H):
   pool=list(X['loc'](1,s,h));qs=list(X['loc'](0,s,h));allq+=len(qs)
   data=' '.join(map(str,[len(qs),len(pool),*h]))+'\n'
   for a,b,c,g,v in qs+pool:data+=' '.join(map(str,[a,b,c,g,*v]))+'\n'
   op=subprocess.check_output([str(exe)],input=data,text=True)
   head,ids=op.split(':');ids=list(map(int,ids.split()));assert len(ids)==int(head.split()[-1]);live.append(len(ids));count+=len(ids)
   for k in ids:
    if qs[k][:4] in good:todo.append((j,k,qs[k]))
 assert allq==504 and count==122 and len(todo)==38 and live==[0,0,24,71,0,0,0,27,0]
 return todo
def rows(j,Q):
 z,_,eq,le,nv=X['model'](s,Q,H[j],list(X['loc'](1,s,H[j])))
 keys=list(dict.fromkeys(list(eq)+list(le)+[k for col in z for k in col]));return z,eq,le,nv,keys
def price(z,eq,le,nv,y,Q):
 assert all(y.get(k,0)<=0 for k in le)
 if not nv:return 1
 assert nv<len(z)
 w=[-sum(y.get(k,0)*v for k,v in col.items())for col in z]
 return sum(y.get(k,0)*v for k,v in (eq|le).items())+12*min(w[:nv])+(s-Q[2]+23-Q[1])*min(w[nv:])
if __name__=='__main__':
 upstream=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D.parent/'2027-01-01-ordinary-thirteen-singleton-marked-edges'
 todo=pre(upstream);record=json.loads((D/'prices.json').read_text());assert len(todo)==len(record)
 cols=terms=0;mint=10**12
 for (j,k,Q),(jj,kk,ls,expected) in zip(todo,record):
  assert (j,k)==(jj,kk);z,eq,le,nv,keys=rows(j,Q);y={};seen=set()
  for idx,v in ls:
   assert type(idx)is int and type(v)is int and v and 0<=idx<len(keys)and idx not in seen;seen.add(idx);y[keys[idx]]=v
  val=price(z,eq,le,nv,y,Q);assert val==expected and val>0
  cols+=len(z);terms+=len(y);mint=min(mint,val)
 print('9 histograms, 504 roots -> 122 after actual mate sums -> 38 after the 29 certified singleton prices')
 print('terminal exact columns',cols,'terms',terms,'minimum contradiction',mint,'; P >= 130; PASS')
