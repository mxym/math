'''Full two-shape replay. Give the pinned 5196-board output folder and the preceding both-optional proof directory.'''
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import argparse,hashlib,re,subprocess,runpy,json
src=Path(__file__).resolve().parent

def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def det(M,p):
 M=[r.copy()for r in M];v=1
 for j in range(len(M)):
  t=next((i for i in range(j,len(M))if M[i][j]%p),None)
  if t is None:return 0
  if t!=j:M[t],M[j]=M[j],M[t];v=-v
  v=v*M[j][j]%p;iv=pow(M[j][j]%p,-1,p)
  for i in range(j+1,len(M)):
   h=M[i][j]*iv%p
   for k in range(j,len(M)):M[i][k]=(M[i][k]-h*M[j][k])%p
 return v%p

def minors(data):
 H=Counter()
 for l in data.splitlines():
  d=l.split();assert len(d)==127 and d[0]=='MINOR';p,*v=map(int,d[1:]);assert p in (5,11);E=v[:35];f=v[35:49];ma=v[49:63];rr=v[63:94];cc=v[94:125]
  assert set(ma)==set(range(14))and all(ma[ma[j]]==j and ma[j]!=j for j in range(14));assert len(set(rr))==len(set(cc))==31 and all(0<=j<35 for j in rr+cc)
  assert all(0<=x<1<<35 for x in E+f) and all(not(E[j]>>j&1)for j in range(35)) and all((E[i]>>j&1)==(E[j]>>i&1)for i in range(35)for j in range(35));T=[{j for j,x in enumerate(f)if x>>i&1}for i in range(35)]
  assert all(len(s)==2 for s in T)and all(not(f[j]&f[ma[j]])for j in range(14));K=[[24*(i==j)+2-8*(E[i]>>j&1)-3*len(T[i]&T[j])-len({ma[k]for k in T[i]}&T[j])for j in cc]for i in rr];a=det(K,p);assert a;H[p,a]+=1
 return H

def main():
 ap=argparse.ArgumentParser();ap.add_argument('boards',type=Path,nargs='?');ap.add_argument('predecessor',type=Path,nargs='?');ap.add_argument('--jobs',type=int,default=1);ap.add_argument('--minors-only',action='store_true');args=ap.parse_args();assert 1<=args.jobs<=32
 expected=json.loads((src/'counts.json').read_text());shapes=['035566','124567'];hashes=expected['predecessor']
 for s in shapes:
  h=minors((src/(s+'-minors.txt')).read_text());assert sum(h.values())==expected[s][-2];print(s,'nonzero terminal minors',sorted(h.items()),flush=True)
 if args.minors_only:return
 prev=args.predecessor;assert args.boards and prev
 for name,digest in hashes.items():assert sh(prev/name)==digest,name
 with TemporaryDirectory()as td:
  t=Path(td);rows=runpy.run_path(str(prev/'prepare.py'))['build'](args.boards,prev/'excluded-ids.txt',t/'templates');n=len(rows);assert n==1804
  data={s:[]for s in shapes}
  for k,(i,fl,h,opt,cm,M)in enumerate(rows):
   if opt:continue
   txt=''.join(map(str,h));
   if txt=='124567':
    c=next(j for j in range(3)if not(M[j]&7));u=next(j for j in range(3,9)if M[j]&7==1<<c);m=next(j for j in range(9,17)if M[j]>>c&1)
    if M[m]>>u&1:continue
   data[txt].append(k)
  assert [len(data[s])for s in shapes]==[375,137]
  for e,d in [('search',src),('positive',prev),('labels',prev),('cover',prev)]:subprocess.run(['c++','-O3','-std=c++17',str(d/(e+'.cpp')),'-o',str(t/e)],check=True)
  def work(it):
   s,L,H=it;pre=str(t/(s+'-'+str(L)));a=Path(pre+'.s');b=Path(pre+'.p');out=Path(pre+'.keep');labs=Path(pre+'.labs')
   with a.open('wb')as aa,b.open('wb')as bb,out.open('wb')as o:
    x=subprocess.Popen([str(t/'search'),str(t/'templates'),str(L),str(H),'1','0',str(int(s,8))],stdout=subprocess.PIPE,stderr=aa);y=subprocess.Popen([str(t/'positive'),'/dev/stdin','0'],stdin=x.stdout,stdout=o,stderr=bb);x.stdout.close();ys=y.wait();xs=x.wait();assert (xs,ys)==(0,0),(a.read_text(),b.read_text())
   sd=a.read_text();pd=b.read_text();sr=re.search(r'EXACT NEGATIVE (\d+)\nCOMPLETE (\d+)\nTOTAL (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)',sd);pr=re.search(r'integer negatives: (\d+) (\d+) proposals conservatively retained (\d+)\nrows (\d+) pass (\d+)',pd);assert sr and pr
   xx=list(map(int,sr.groups()));yy=list(map(int,pr.groups()));assert xx[2:4]==[L,H] and xx[1]==yy[3]
   with labs.open('wb')as o:r=subprocess.run([str(t/'labels'),str(out),'1'],stdout=o,stderr=subprocess.PIPE,check=True)
   lb=list(map(int,re.fullmatch(r'TOTAL (\d+) (\d+) (\d+) (\d+) proved negative (\d+)\s*',r.stderr.decode()).groups()));assert lb[0]==yy[-1] and lb[1]==lb[2]+lb[4]
   r=subprocess.run([str(t/'cover'),str(out),str(labs),'0'],capture_output=True,text=True,check=True);cc=list(map(int,re.fullmatch(r'complete board count (\d+) with elementary supply (\d+) search nodes (\d+) covers before pairing (\d+) matched (\d+) not excluded (\d+)\s*',r.stderr).groups()));assert cc[0]==lb[0] and cc[1]==lb[3] and cc[-1]==0
   ans=[xx[0],xx[1],*xx[4:7],*yy[:3],yy[-1],*lb[1:],*cc[2:]];return s,ans,r.stdout
  worklist=[]
  for s in shapes:
   K=8 if args.jobs>1 else 1;ids=data[s];cut=[0]+[ids[len(ids)*i//K]for i in range(1,K)]+[n];worklist.extend((s,i,j)for i,j in zip(cut,cut[1:]))
  totals={s:[0]*len(expected[s])for s in shapes};results={s:[]for s in shapes}
  with ThreadPoolExecutor(max_workers=args.jobs)as ex:
   for s,a,cert in ex.map(work,worklist):assert len(a)==len(totals[s]);totals[s]=[x+y for x,y in zip(totals[s],a)];results[s].extend(cert.splitlines());print('completed chunk',s,a[1],a[8],a[-2],flush=True)
  for s in shapes:
   assert totals[s]==expected[s],(s,totals[s]);got=Counter(results[s]);want=Counter((src/(s+'-minors.txt')).read_text().splitlines());assert got==want and sum(minors('\n'.join(results[s])).values())==totals[s][-2];print(s,'PASS complete',totals[s])
  print('PASS both remaining nine-site shapes: the shared-center a=3,b=6 interface is impossible on this selected face.')
if __name__=='__main__':main()
