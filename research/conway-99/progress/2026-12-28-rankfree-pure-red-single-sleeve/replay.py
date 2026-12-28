from pathlib import Path
import json,tempfile,subprocess,os,hashlib,sys
def verify(exe,b,cert):
 s='B '+' '.join(map(str,b))+'\n';run=subprocess.run([str(exe)],input=s,text=True,capture_output=True,check=True)
 lines=run.stdout.splitlines();r,n0,n3=map(int,lines[0].split()[1:]);assert lines[-1]=='E' and [r,n0,n3]==cert['header']
 n=n0 if r==0 else n3;assert len(lines)==n+2
 tests={k:(c,dict(w))for k,c,w in cert['prices']};seen=set();mins=[];ct=[0]*5
 for ix,line in enumerate(lines[1:-1]):
  a=line.split();k=int(a[1]);assert ix==k
  if a[0]=='C':
   status=int(a[2]);assert 1<=status<=3
   ct[status]+=1;continue
  assert a[0]=='L';nm=int(a[2]);B=list(map(int,a[3:39]));masks=list(map(int,a[39:]));assert len(masks)==nm and len(B)==36
  c,w=tests[k];seen.add(k)
  def slot(i,j):return i*(i+1)//2+j
  def gram(i,j):return 14-B[i].bit_count()if i==j else 2-(B[i]>>j&1)-(B[i]&B[j]).bit_count()
  total=63*c+sum(w.get(slot(i,j),0)*gram(i,j)for i in range(36)for j in range(i+1))
  price=None
  for m in masks:
   vs=[];h=m
   while h:t=h&-h;vs.append(t.bit_length()-1);h^=t
   p=c+sum(w.get(slot(i,j),0)for t,i in enumerate(vs)for j in vs[:t+1]);price=p if price is None else min(price,p)
  assert price>0 and total<0
  ct[4]+=1;mins.append([price,-total])
 assert seen==set(tests) and ct==cert['counts'];return ct,mins
if __name__=='__main__':
 root=Path(__file__).resolve().parent;b=tuple(map(int,(root/'example.txt').read_text().split()));cert=json.loads((root/'proof.json').read_text())
 assert hashlib.sha256((' '.join(map(str,b))+'\n').encode()).hexdigest()==cert['sha256']
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'proof';subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(root/'verify36.cpp'),'-o',str(exe)],check=True)
  c,p=verify(exe,b,cert);print('PASS: counts open/strict-negative-board/empty-cell/forced-cell/strict-price:',c,'; exact minimum margins by price:',p)

