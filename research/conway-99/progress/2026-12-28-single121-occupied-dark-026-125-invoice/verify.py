from pathlib import Path
from itertools import product
from collections import Counter
import hashlib,runpy,base64,gzip,json
D=Path(__file__).resolve().parent
def sha(s):return hashlib.sha256(s).hexdigest()
def replay():
 X=runpy.run_path(str(D/'physical.py'));J=X['G'];G=J['g'];ISO=runpy.run_path(str(D/'iso.py'))['canon'];DK=runpy.run_path(str(D/'darks.py'));MU=runpy.run_path(str(D/'moments.py'));R=json.loads((D/'manifest.json').read_bytes());A=G['A'];fs=[1]*8+[-1]*8;found=set()
 for p,q in G['orbs']:
  for b in G['boards'](p,q,(1,)):
   ds=[i for i,t in enumerate(b)if t in(7,8)]
   if len(ds)!=2 or any(G['zz'][b[i]]!=2*fs[i]for i in ds)or sorted(fs[i]for i in ds)!=[-1,1]:continue
   y,x=sorted(ds)
   if A[x]>>y&1:continue
   def d(t,i):return 3 if i==t else -(A[t]>>i&1)
   hh=[d(p,i)-d(q,i)-G['zz'][b[i]]-2*fs[i]-2*d(x,i)+2*d(y,i)for i in range(16)]
   if all(v==(2*fs[i]if i in(p,q,x,y)else 0)for i,v in enumerate(hh)):found.add(''.join(map(str,b)))
 K=tuple(sorted(found));assert K==J['K'];blob=gzip.decompress(base64.b64decode(b''.join((D/f'prices-{i:02}.b64').read_bytes().strip()for i in range(R['files'])),validate=True));assert sha(blob)==R['uncompressed_sha256'];prices,dark,mom=json.loads(blob)
 # Check root own degrees separately at every core/signed choice.
 for k,sg in product(K,(0,1)):
  ag,b,ff,_=J['chart'](k,sg);Y=[(2 if i==0 else -2 if i==1 else (G['zz'][t]-(t in(3,4))+(t in(5,6)))//2)-ff[i]for i,t in enumerate(b)]
  assert sum(Y[i]==1 for i in G['ids'](ag[0]))==sum(Y[i]==-1 for i in G['ids'](ag[1]))==2
 print('two core role descriptions',K,flush=True);seen=set();n=0
 for k,l,t in product(K,K,(0,1)):
  c,h=J['chart'](k,0),J['chart'](l,t);nodes,nn,no,pts=J['solve'](c,h);assert len(pts)==no;n+=no
  for a in pts:seen.add(ISO(k,l,t,a))
 assert(n,len(seen))==(R['labelled'],R['representatives']);txt=''.join('%s %s %s %s\n'%(k,l,t,' '.join(map(str,a)))for k,l,t,a in sorted(seen));assert sha(txt.encode())==R['canonical_sha256']
 print('labelled and isomorphism representatives',n,len(seen),flush=True);cnt=Counter();q28=q32=q36=0;ob=Counter()
 for v in txt.splitlines():
  h=sha(v.encode())[:16];pr=prices.pop(h);k,l,t,*a=v.split();t=int(t);a=tuple(map(int,a));B,ms,cc=X['setup28'](k,l,t);r,ret,feat=X['physical'](B,ms,a,cc)
  q28+=len(ret);cnt['H28_'+pr[0]]+=1
  if pr[0]!='open':X['verify'](r,ret,feat,pr);continue
  assert len(ret)==pr[1]
  f=J['chart'](k,0);h0=J['chart'](l,t)
  yy=[[(2 if i==0 else -2 if i==1 else (G['zz'][b]-(b in(3,4))+(b in(5,6)))//2)-s[i]for i,b in enumerate(B)]for s in(f[2]+(0,)*12,h0[2][:4]+(0,)*12+h0[2][4:])]
  for y,s in product(yy,(1,-1)):
   M=sum(1<<i for i,v in enumerate(y)if v==s);assert sum((a[i]&M).bit_count()for i in G['ids'](M))==4
  if h in mom:
   sr,col=MU['gen'](k,l,t,a,B,ms,ret);pp=mom.pop(h);MU['audit'](sr,col,pp);cnt['moment28']+=1;q36+=sum(v[1]for v in pp.values());print('all four budgets',h,len(col),flush=True);continue
  st=DK['g']['setup'](k,l,t);notes,H32=DK['gen'](f,h0,a,st);rs=dark.pop(h);assert len(H32)==len(rs);B2,ms2,cc2,arms=X['setup32'](k,l,t)
  for H,p in zip(H32,rs):
   r,ret,feat=X['physical'](B2,ms2,H,cc2,arms);X['verify'](r,ret,feat,p);q32+=len(ret);cnt['H32_'+p[0]]+=1
  print('four named dark points',h,len(H32),flush=True)
 assert not prices and not dark and not mom and (q28,q32,q36)==tuple(R[s]for s in('H28columns','H32columns','H36columns'))
 assert cnt==dict(H28_absent=711,H28_paid=100,H28_open=7,moment28=2,H32_absent=117,H32_paid=13) or (cnt['H28_absent']==711 and cnt['H28_paid']==100 and cnt['H28_open']==7 and cnt['moment28']==2 and cnt['H32_absent']+cnt['H32_paid']==130)
 print('PASS all paid',dict(cnt),'column occurrences',q28,q32,q36,flush=True)
if __name__=='__main__':replay()
