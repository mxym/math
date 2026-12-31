import subprocess,sys,os,tempfile,base64,zlib,json,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here
for name,expected in [('orbits.py','df854aa7f2992f40e43bb0991ea3452ac1e212e15ad7200a81153e42de049c30'),('frames.py','739d0d2e7308170043180cfb709b3395a7c7e343d5637832213678084930bf6e')]:
 assert hashlib.sha256((old/name).read_bytes()).hexdigest()==expected,name
sys.path[:0]=[str(here),str(old)]
from p3blind import *
cert=json.loads(zlib.decompress(base64.b64decode((here/'prices.b64').read_bytes())))
stats=[0,0,0,10**20]
def verify_price(H,r,u,data):
 g,sc,entries=data;y=dict(entries);assert len(y)==len(entries) and sc>0 and all(0<=i<len(r) and isinstance(v,int) for i,v in entries)
 H=H.tocsc();defect=sum(int(v)*y.get(j,0) for j,v in enumerate(r))
 for j,bound in enumerate(u):
  h=sum(int(H.data[k])*y.get(int(H.indices[k]),0) for k in range(H.indptr[j],H.indptr[j+1]));defect-=int(bound)*max(0,h)
 assert defect==g and g>0
 stats[0]+=1;stats[1]+=len(u);stats[2]+=len(y);stats[3]=min(stats[3],g)
def emit(f,pr,it,es,t1,t2,K,out,k):
 # K is 39 roots; the two tag-singles are non-neighbours with masks indexed in the true B list.
 A=np.zeros((41,41),dtype=int);A[:39,:39]=K
 x=int(np.argmax(K[21:28,21:28].sum(axis=1)));ct=Counter(pr[1])
 for j,(q,B0) in enumerate(zip(it,(t1,t2))):
  a,b,c,m=q;assert m==1<<x and len(B0)==3
  l=[a,b,c,x+21]+[28+z for z in B0];A[j+39,l]=A[l,j+39]=1;ct[m]-=1
 assert not (A+A@A>2+12*np.eye(41,dtype=int)).any() and A[x+21].sum()==14 and sum(ct.values())==58
 print(k,x,*(sum(1<<int(i) for i in np.flatnonzero(row)) for row in A),*[ct[i] for i in range(128)],file=out)
def main():
 subprocess.run([sys.executable,'-IB',str(old/'orbits.py')],check=True)
 for src,exe in [('general.cpp','gen'),('fast41.cpp','peel')]:subprocess.run(['g++','-O3','-std=c++17',str(here/src),'-o',exe],check=True)
 with open('g2.rows','w') as out:s=subprocess.run(['./gen','0','330','2'],stdout=out,capture_output=False,stderr=subprocess.PIPE,text=True,check=True)
 assert s.stderr.split()==['e=2','RANGE','0','330:','415800','19742','788193','15700','15606'];print(s.stderr.strip(),flush=True)
 a=canon(2);assert len(a)==2600;Path('canon2.txt').write_text(''.join(' '.join(map(str,v))+'\n' for v in a))
 ff=p3flags();assert [i for i,_ in ff]==[1025,1027,1144,1162,1164,1350,1352,2258,2261]
 cases=0;cs30=0
 for i,f in ff:
  profiles=list(extpatterns(f));assert len(profiles)==len(set(profiles))
  print('PARENT',i,len(profiles),flush=True)
  for j,pr in enumerate(profiles):
   cases+=1;key=f'{i}-{j}'
   if key in cert['28']:
    verify_price(*sub(f,pr),cert['28'].pop(key));continue
   assert i in [1162,1164] and j in [1,2,3]
   cs=list(choices(f,pr));assert len(cs)==2
   for k,ch in enumerate(cs):
    cs30+=1;key=f'{i}-{j}-{k}'
    if key in cert['30']:
     verify_price(*deepmodel(f,pr,ch),cert['30'].pop(key));continue
    assert i==1162 and k==1
    it,e,A,M=ch;assert e==0
    x=int(np.argmax(A[21:28,21:28].sum(axis=1)))
    assert set(np.flatnonzero((A[x+21]!=0)&((A@A)[x+21]==0)))==set(np.flatnonzero(A[x+21,21:28])+21)
    bl=pr[0];assert sum(t==1<<x for t in bl)==2
    assert sorted(t^(1<<x) for t in bl if t>>x&1 and t!=1<<x)==sorted(1<<int(a) for a in np.flatnonzero(A[x+21,21:28]))
    p=Path('tail.in');count=0;tot=0
    with p.open('w') as fd:
     for es,g,m in g39(f,pr):
      tot+=1
      for t1,t2 in picks(g,m,it):
       emit(f,pr,it,es,t1,t2,g,fd,count);count+=1
    assert(tot,count)==[(522,216),(0,0),(522,216)][j-1]
    with p.open() as fd:q=subprocess.run(['./peel'],stdin=fd,stdout=subprocess.PIPE,text=True,check=True)
    rows=[tuple(map(int,l.split())) for l in q.stdout.splitlines()];assert [v[0] for v in rows]==list(range(count)) and all(v[-1]==0 for v in rows)
    assert sum(v[1] for v in rows)==(1167022 if count else 0)
    print('39+41 tail',j,tot,count,sum(v[1] for v in rows),flush=True)
 assert all(not z for z in cert.values()) and (cases,cs30)==(24,12), (cases,cs30)
 print('PRICES',stats,'PASS: induced D is a matching with at most two edges.',flush=True)
with tempfile.TemporaryDirectory() as d:os.chdir(d);main()
