import argparse,base64,collections,functools,gzip,hashlib,json,os,runpy,subprocess,tempfile
from pathlib import Path
D=Path(__file__).resolve().parent
def sibling(s):return runpy.run_path(str(D/s))
sha=lambda b:hashlib.sha256(b).hexdigest()
def domain(td):
 A=sibling('actual.py');I=sibling('iso.py');g0=A['elig'](0);rep=I['reps'](0)
 assert len(g0)==36 and len(rep)==16 and sorted(t for v in rep.values()for t in v)==list(range(36))
 rows=[]
 for j,(u,v)in enumerate(g0):
  if j not in rep:continue
  g,y,hi,ss,pm,cols,sg=A['setup'](0,u,v)
  rows+=['M '+' '.join(map(str,[0,j,u,v,len(y)])),' '.join(map(str,g))];rows+=[' '.join(map(str,z))for z in y]
  for i in range(29):
   ms=[m for a,m in cols if a==i];rows.append(' '.join(map(str,[len(ms),*ms])))
 compiler=os.environ.get('CXX','g++')
 for x in ('save_all','exactpack'):subprocess.run([compiler,'-std=c++17','-O3',str(D/(x+'.cpp')),'-o',str(td/x)],check=True)
 p=subprocess.run([str(td/'save_all'),'50000000'],input='\n'.join(rows)+'\n',text=True,capture_output=True,check=True)
 summ=[list(map(int,l.split()))for l in p.stdout.splitlines()];assert all(a[2]==1 for a in summ)and len(summ)==16
 out=p.stderr.splitlines();assert len(out)==sum(a[6]for a in summ)==1328
 return out
def dfs(m,r,ne,V,cap,bin):
 st=['%d %d %d'%(len(m),len(V),ne),' '.join(map(str,r)),' '.join(str(1 if v.bit_count()>=3 else 71)for v,ys in V)]
 for row in m:st.append(' '.join(map(str,[len(row),*(a for pair in row for a in pair)])))
 w=subprocess.run([str(bin),str(cap)],input='\n'.join(st)+'\n',capture_output=True,check=True,text=True)
 return tuple(map(int,w.stdout.split()))
def checkprice(cols,r,ne,w,L=None,U=None):
 W=dict(w);assert len(W)==len(w)and all(type(i)is int and type(c)is int and 0<=i<len(r)and (i<ne or c>=0) for i,c in W.items())
 z=[sum(W.get(i,0)*w for i,w in col)for col in cols]
 rhs=sum(r[i]*w for i,w in W.items())
 if U is None:assert min(z,default=0)>=0 and rhs<0
 else:assert sum(v*(l if v>=0 else u)for v,l,u in zip(z,L,U))>rhs
def main():
 a=argparse.ArgumentParser();a.add_argument('--receipts',type=Path,required=False);a.add_argument('--limit',type=int,default=0);z=a.parse_args();M=sibling('margins.py')['material']
 with tempfile.TemporaryDirectory()as t:
  td=Path(t);rows=domain(td);print('domain',len(rows),sha(('\n'.join(rows)+'\n').encode()),flush=True)
  if not z.receipts:return
  co=collections.Counter()
  for j,line in enumerate(rows):
   if z.limit and j>=z.limit:break
   f=z.receipts/f'{j:05d}.json';rec=json.loads(f.read_text());c,n,ans=rec;assert c==sha(line.encode());z0=line.split();k,id=map(int,z0[1:3]);G=list(map(int,z0[3:]));data=M(k,id,G)
   if ans[0]=='234-direct':assert data is None;co['native']+=1;continue
   V,ch,B,C,r,ne=data;assert len(V)==n
   if ans[0]=='price':checkprice(C,r,ne,ans[1]);co['price']+=1
   elif ans[0]=='integer' and ans[1]==0:assert dfs(B,r,ne,V,ans[2]+1,td/'exactpack')==(0,ans[2],ans[3]);co['DFS']+=1
   else:co['OPEN']+=1
  print('VERIFIED SCOPE',dict(co),'(OPEN is not excluded)',flush=True)
if __name__=='__main__':main()
