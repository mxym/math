'''Python 3.10+ and a C++17 compiler with signed __int128; --minors-only is a terminal spot check, not the complete proof.'''
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import argparse,hashlib,re,runpy,subprocess
src=Path(__file__).resolve().parent

def det(M,p):
 M=[r.copy()for r in M];v=1
 for j in range(len(M)):
  t=next((i for i in range(j,len(M)) if M[i][j]%p),None)
  if t is None:return 0
  if t!=j:M[t],M[j]=M[j],M[t];v=-v
  v=v*M[j][j]%p;iv=pow(M[j][j]%p,-1,p)
  for i in range(j+1,len(M)):
   h=M[i][j]*iv%p
   for k in range(j,len(M)):M[i][k]=(M[i][k]-h*M[j][k])%p
 return v%p

def minors(data):
 hist=Counter()
 for line in data.splitlines():
  d=line.split(); assert d[0]=='MINOR' and len(d)==127
  p,*v=map(int,d[1:]);assert p in (5,11);E=v[:35];f=v[35:49];pa=v[49:63];rr=v[63:94];cc=v[94:125]
  assert set(pa)==set(range(14)) and all(pa[pa[j]]==j and pa[j]!=j for j in range(14))
  assert len(set(rr))==len(set(cc))==31 and all(0<=j<35 for j in rr+cc)
  assert all(0<=x<(1<<35)for x in E+f) and all(not(E[i]>>i&1) for i in range(35))
  assert all((E[i]>>j&1)==(E[j]>>i&1)for i in range(35)for j in range(35))
  tt=[{j for j,x in enumerate(f)if x>>i&1}for i in range(35)];assert all(len(s)==2 for s in tt)
  assert all(not (f[j]&f[pa[j]])for j in range(14))
  M=[[24*(i==j)+2-8*(E[i]>>j&1)-3*len(tt[i]&tt[j])-len({pa[k] for k in tt[i]}&tt[j])for j in cc]for i in rr]
  a=det(M,p);assert a;hist[p,a]+=1
 assert sum(hist.values())==12;return hist

def main():
 ap=argparse.ArgumentParser();ap.add_argument('boards',nargs='?',type=Path);ap.add_argument('--jobs',type=int,default=1);ap.add_argument('--minors-only',action='store_true');args=ap.parse_args();assert 1<=args.jobs<=32
 bundled=(src/'matched-minors.txt').read_text();h=minors(bundled);print('All stored 31x31 minor determinants nonzero:',sorted(h.items()),flush=True)
 if args.minors_only:return
 assert args.boards is not None
 with TemporaryDirectory() as tmp:
  t=Path(tmp);rr=runpy.run_path(str(src/'prepare.py'))['build'](args.boards,src/'excluded-ids.txt',t/'templates');hh=Counter(s for _,_,s,_,_,_ in rr);assert hh=={(0,3,5,5,6,6):375,(1,2,4,5,6,7):893,(1,3,5,5,6,6):536};n=len(rr)
  for exe in ('search','positive','labels','cover'):subprocess.run(['c++','-std=c++17','-O3',str(src/(exe+'.cpp')),'-o',str(t/exe)],check=True)
  def one(rg):
   ia,ib=rg;tag=t/str(ia);oe=t/(str(ia)+'.s');pe=t/(str(ia)+'.p')
   with oe.open('wb')as a,pe.open('wb')as b,tag.open('wb')as out:
    p=subprocess.Popen([str(t/'search'),str(t/'templates'),str(ia),str(ib),'1','1',str(int('135566',8))],stdout=subprocess.PIPE,stderr=a);q=subprocess.Popen([str(t/'positive'),'/dev/stdin','1'],stdin=p.stdout,stdout=out,stderr=b);p.stdout.close();rs=q.wait();ss=p.wait();assert (ss,rs)==(0,0),(rg,oe.read_text(),pe.read_text())
   search=oe.read_text();positive=pe.read_text();a=re.search(r'EXACT NEGATIVE (\d+)\nCOMPLETE (\d+)\nTOTAL (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)',search);b=re.search(r'integer negatives: (\d+) (\d+) proposals conservatively retained (\d+)\nrows (\d+) pass (\d+)',positive);assert a and b
   z=list(map(int,a.groups()));v=list(map(int,b.groups()));assert (z[2],z[3])==rg and z[1]==v[3];return tag,[z[0],z[1],*z[4:7],*v[:3],v[4]]
  count=12 if args.jobs>1 else 1;rg=[(n*i//count,n*(i+1)//count)for i in range(count)];total=[0]*9
  with (t/'retained').open('wb')as out,ThreadPoolExecutor(max_workers=args.jobs)as ex:
   for tag,values in ex.map(one,rg):out.write(tag.read_bytes());total=[x+y for x,y in zip(total,values)]
  assert total==[177686794,1271143,1149184,97706,97706,10708952,40803,0,1986],total;print('35-station and four-positive stages:',total,flush=True)
  with (t/'feet').open('wb')as o:r=subprocess.run([str(t/'labels'),str(t/'retained'),'1'],stdout=o,stderr=subprocess.PIPE,check=True)
  assert 'TOTAL 1986 893568 300440 1932 proved negative 593128' in r.stderr.decode();print(r.stderr.decode().strip(),flush=True)
  r=subprocess.run([str(t/'cover'),str(t/'retained'),str(t/'feet'),'1'],capture_output=True,text=True,check=True);assert 'complete board count 1986 with elementary supply 1932 search nodes 211670 covers before pairing 48 matched 12 not excluded 0' in r.stderr
  h2=minors(r.stdout);assert h2==h and Counter(r.stdout.splitlines())==Counter(bundled.splitlines());print(r.stderr.strip());print('PASS (3,3,1,1,1) completely excluded, 12 terminal matched configurations strictly over rank 30.')
if __name__=='__main__':main()
