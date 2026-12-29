"""From-zero verifier. No search limits, SDP/LP solvers, or numerical accept/reject tests."""
import base64,json,zlib,tempfile,shutil,os,sys,subprocess,hashlib,time
from pathlib import Path
root=Path(__file__).resolve().parent
flags=set(sys.argv[1:])
if '--work'not in flags:
 with tempfile.TemporaryDirectory()as wd:
  for f in (root/'src').iterdir():shutil.copy(f,wd)
  os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
  p=subprocess.run([sys.executable,'-B',str(root/'verify.py'),'--work',*sorted(flags)],cwd=wd)
  raise SystemExit(p.returncode)
sys.path.insert(0,os.getcwd())
def data(n):
 if n=='j12.b64':
  b=b''.join((root/('j12.b64.'+str(i))).read_bytes()for i in range(4))
  assert hashlib.sha256(b).hexdigest()=="daa4c673291dd34f7b78432301b14f44e56240776be3070c85449de071cc25f6"
 else:b=(root/n).read_bytes()
 return json.loads(zlib.decompress(base64.b64decode(b)))
def go(arg,path=None,to=None,err=None):
 io=[];kw={'check':True}
 for n,f,mode in [('stdin',path,'rb'),('stdout',to,'wb'),('stderr',err,'wb')]:
  if f:w=open(f,mode);io.append(w);kw[n]=w
 try:subprocess.run(arg,**kw)
 finally:
  for w in io:w.close()
def py(n,to=None,*args,err=None):go([sys.executable,'-B',n,*args],to=to,err=err)
def nums(n):return [list(map(int,l.split()))for l in open(n)]
def check(W,b,sz,cert):
 size,yy,gap=cert; assert size==list(map(int,sz));y=np.zeros(len(b),np.int64)
 for k,v in yy:
  assert not y[k];y[k]=v
 assert max(abs(y))*max(W.shape)*max(abs(W.data))<2**62 and max(abs(y))*len(b)*max(abs(b))<2**62
 W=W.astype(np.int64);b=b.astype(np.int64)
 assert (W.T@y).min()>=0 and gap>0 and int(b@y)==-gap
for n in ['HtMixedD','HtMixOut','HtGeneric','HtRoot','HtTwoFull','HtR18','Ht40RowsFull']:go(['g++','-O3','-std=c++17',n+'.cpp','-o',n])
go(['./HtMixedD'],to='first.log')
assert len(Path('HtMixDisk.txt').read_text().splitlines())==257
go(['./HtMixOut'],path='HtMixDisk.txt',to='HtMixOut.txt')
from HtMixMom import read,run as solo,np
domains={d[0]:d for d in map(read,open('HtMixOut.txt'))};assert len(domains)==105
bank={i:(j,(s,yy,gap))for i,j,s,yy,gap in data('front.b64')};assert len(bank)==69
rem=[]
for i,d in domains.items():
 if i in bank:
  fr,cert=bank[i];a=solo(*d,fr,raw=True);check(a[0],a[1],a[-1],cert)
 elif not any(isinstance(solo(*d,fr,raw=True)[0],str)for fr in range(2)):rem.append(i)
assert len(rem)==19 and set(bank)<=set(domains)
Path('front.lst').write_text(' '.join(map(str,rem)))
j6=[i for i in rem if int(domains[i][4][0]@domains[i][4][1])==6];assert len(j6)==5
assert all(int(domains[i][4][0]@domains[i][4][1])==12 for i in rem if i not in j6)
print('front: 257 -> 105 -> 14+5 (69 exact prices, 17 empty).',flush=True)
def lines(fn):return Path(fn).read_text().splitlines()
def j6run():
 import Ht40Mom as mod
 # For rootinput restrict to j6; j12 separately runs the true 018 completion.
 Path('front.lst').write_text(' '.join(map(str,j6)))
 py('HtRootInput.py','HtRoot.in')
 go(['./HtRoot','dump'],'HtRoot.in','HtRoot.out','HtRoot.log');assert (len(lines('HtRoot.in')),len(lines('HtRoot.out')))==(40,860)
 py('HtCanon.py','HtCanonRoot.txt','root')
 A=nums('HtCanonRoot.txt');assert len(A)==860 and len({tuple(z[4:8])for z in A})==61
 # For EACH original index there is a direction whose entire domain maps into the selected pool.
 for i in j6:assert any(all(z[5]==0 for z in A if z[:2]==[i,fr])for fr in (0,1))
 py('HtTwoInput.py','HtTwo.in',err='HtTwoInput.log');assert len(lines('HtTwoInput.log'))==25 and len(lines('HtTwo.in'))==75
 go(['./HtRoot','dump'],'HtTwo.in','HtTwo.out','HtTwo.log');assert len(lines('HtTwo.out'))==736
 py('HtTwoFillInput.py','HtTwoFill.in')
 go(['./HtTwoFull','0','dump'],'HtTwoFill.in','HtTwoFull.out','HtTwoFull.log')
 ll=nums('HtTwoFull.log');assert len(ll)==736 and sum(l[2]for l in ll)==236872 and sum(l[3]for l in ll)==160 and sum(l[4]for l in ll)==160
 ff=data('forty.b64');psd={(a,h):(k,z,g)for a,k,h,z,g in ff['psd']};du={a:(sz,yy,gap)for a,diag,sz,yy,gap in ff['dual']if not diag};assert len(du)==24
 ds=mod.load_all();keep=[];seen=0
 for line in open('HtTwoFull.out'):
  tag,I,V=mod.graph(line);entry=psd.get((tag,hashlib.sha256(V.tobytes()).hexdigest()))
  if entry is None:keep.append(line);continue
  k,y,g=entry;y=np.array(y,dtype=np.int64);G=mod.bd(read(ds[tag]),I,V)[0]if k==0 else 11*(4*np.eye(len(I),dtype=int)+V)-2
  assert max(abs(y))**2*len(y)**2*int(abs(G).max())<2**62 and g>0 and int(y@G@y)==-g;seen+=1
 assert seen==136 and len(keep)==24
 Path('Ht40passes.out').write_text(''.join(keep));go(['./Ht40RowsFull','dump'],'Ht40passes.out','Ht40rows.log')
 assert len(lines('Ht40FullWords.dat'))==24
 for ll,wl in zip(keep,open('Ht40FullWords.dat')):
  uid,k,rows=mod.pack(wl);key,I,V=mod.graph(ll);assert k==key;r=mod.calc(read(ds[k]),I,V,rows,uid);assert r[0]=='matrix';check(*r[1:],du.pop(uid))
 assert not du
 print('j6: 25 stars -> 736 double stars -> 236872 nodes -> 160 complete 40-site plates -> 136 real witnesses + 24 exact prices -> 0.',flush=True)
if '--j12-only'not in flags:j6run()
if '--j6-only'in flags:sys.exit(0)
Path('front.lst').write_text(' '.join(map(str,rem)))
py('Ht18boards.py','Ht18boards.log');vv=lines('Ht18boards.log');assert len(vv)==14 and sum(int(x.split()[-1])for x in vv)==64
py('HtCanon.py','HtCanon18.txt');assert len({tuple(r[2:4])for r in nums('HtCanon18.txt')})==8
py('HtR18Input.py','HtR18.in',err='HtR18input.log');assert len(lines('HtR18.in'))==24
go(['./HtR18','dump'],'HtR18.in','HtR18.out','HtR18.log');assert len(lines('HtR18.out'))==300
py('HtR18Canon.py','HtCanonR18.txt');CS={tuple(k[4:8])for k in nums('HtCanonR18.txt')};assert len(CS)==188
import HtR18Mom as rm
bn=data('j12.b64');ds={(r[0],*r[1]):[v,*rest]for (r,v,*rest) in bn['prices']};mats=bn['matrices']
for f,x in mats.items():assert f.startswith('HtP2mat-')and '/'not in f;Path(f).write_bytes(base64.b64decode(x))
eg=0
for line in open('HtR18.out'):
 s,x=line.split(' Info ');d=read(s);ix=d[0];rt,mi,num=map(int,x.split());key=(ix,rt,mi,num)
 if key not in CS:continue
 CS.remove(key);ck=(ix,mi,num);u=ds.pop(ck,None);diag=bool(u and u[0])
 h=rm.solve(d,rt,(mi,num),diag)
 if u:assert h[0]=='matrix';check(*h[1:],u[1:])
 else:assert h[0]in('rootempty','empty','emptyC');eg+=1
assert not ds and not CS and eg==60 and len(mats)==1 and len(bn['prices'])==128
print('j12: 64 -> 8 core types -> 24 full three-high stars -> 300 joined plates -> 188 marked representatives -> 0;',eg,'empty, others exact prices.',flush=True)
print('PASS: at most one high over T. The 153 required high fields exceed both ternary inventories 96/135.')
