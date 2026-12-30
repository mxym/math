"""Full 489 verification; creates all derived files only in a temporary directory."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
from pathlib import Path
from collections import Counter
import json,subprocess,tempfile,sys
import numpy as np
import transfer,odd,frame,columns
here=Path(__file__).resolve().parent
def main():
 t,j=2,489;C=Counter();cert=json.loads((here/'prices.json').read_text());used=set();gaps=[]
 with tempfile.TemporaryDirectory() as d:
  old=os.getcwd();os.chdir(d)
  try:
   for n in ('third','xyopt','ocorr4','realten','farodd','bprop4'):
    subprocess.run(['c++','-std=c++17','-O2',str(here/(n+'.cc')),'-o',n],check=True)
   r=transfer.parent(t,j);s,n,g=transfer.board(r);nb=len(n)
   line=' '.join(map(str,[nb,*np.asarray(g).ravel(),*np.c_[n,s].ravel()]))+'\n'
   result=subprocess.run(['./third'],input=line,text=True,capture_output=True,check=True).stdout.split();assert result[0]=='LIVE' and len(result[2])==nb*(nb+1)//2
   Path('lowtriple-2.jsonl').write_text(json.dumps([j,'LIVE',int(result[1]),result[2]])+'\n')
   odd.go(t,j);O=json.loads(Path('lowographs-2-489.json').read_text());assert sum(map(len,O.values()))==1420
   transfer.pack(t,j,-1);by={}
   for f in Path('.').glob('realten-2-489-*.res'):
    k=int(f.stem.split('-')[-1])
    for line in f.read_text().splitlines()[1:]:
     w=int(line);assert w not in by;by[w]=k
   assert len(by)==553;frame.run(t,j);dat=Path('flo-2-489.input').read_text()+' '.join(map(str,[len(by),*sorted(by)]))+'\n'
   out=subprocess.run(['./farodd'],input=dat,text=True,capture_output=True,check=True);ww=list(map(int,out.stdout.split()));assert len(set(ww))==len(ww)==60;print(out.stderr.strip(),flush=True)
   for w in ww:
    c,a=columns.calc(t,j,by[w],w);C[c]+=1
    if c=='priced':
     gap,ds=cert[str(w)];assert w not in used;used.add(w);R,b,eq,h=a
     y=[0]*len(b)
     for i,z in ds:assert not y[i] and 0<=i<len(y) and (eq[i]or z<=0);y[i]=int(z)
     u=[0]*len(h)
     for i,z in enumerate(y):
      if z:
       for l in range(R.indptr[i],R.indptr[i+1]):u[R.indices[l]]+=z*int(R.data[l])
     g0=sum(int(bi)*yi for bi,yi in zip(b,y))-sum(max(a,0)*int(c)for a,c in zip(u,h));assert g0==gap and g0>0;gaps.append(g0)
    else:assert c in ('bounds','gram') and str(w)not in cert
   assert used==set(map(int,cert)) and C=={'priced':51,'gram':2,'bounds':7}
   print('PASS 1420 -> 553 -> 60 -> 0',dict(C),'minimum exact dual gap',min(gaps),flush=True)
  finally:os.chdir(old)
if __name__=='__main__':main()
