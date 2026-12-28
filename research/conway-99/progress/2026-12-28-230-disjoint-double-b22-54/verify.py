# Standalone driver apart from the named SHA-pinned public Conway verifiers.
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
import argparse,hashlib,os,subprocess,sys,tempfile,runpy,struct
from time import monotonic as time
ap=argparse.ArgumentParser()
ap.add_argument('old00',type=Path);ap.add_argument('old26',type=Path);ap.add_argument('ledgers',type=Path)
aa=ap.parse_args();old00,old26,ledger=[x.resolve() for x in (aa.old00,aa.old26,aa.ledgers)]
home=Path(__file__).resolve().parent
def pin(p,h):assert hashlib.sha256(p.read_bytes()).hexdigest()==h,(p,h)
PINS={'isolated_payment_input.py': '90912219af6fb925b88369774f9225c8001160c318110fb84d619f2790da2a10', 'isolated_payment_join.cpp': 'b6c970dd9c490f2c93cb23f178baad9abcf33cf8866164bcf3b615dc3c8e7dd8', 'payment_even_check.py': '267431b0be2e4cac541ef2156cc06483ed8f3f65c1e5f4fd9a0c7210c293354f', 'links.py': '62ccfe63ad0dccb88b8ea4b0a32e6b380ba3732a50e6418a1615a86f5f0cd5a1', 'native.py': '90e4f7eaabf6d9a356ed8f6141ed707ad268635852c7f360a3a0d39e2729650c', 'core.py': '7b629d33b756b96f9614cfed64ec84fad9dc0cc90c581d7aeafcb8c690851613'}
for path,hh in PINS.items():pin((old00 if path in ('isolated_payment_input.py','isolated_payment_join.cpp','payment_even_check.py') else old26)/path,hh)
pin(ledger,'8a0b456ef176220b981d39ef1dd6d5c68c72f54805cd398dd9cface4359bd1e0')
sys.path.insert(0,str(old26))
from core import relabel,exterior,group,parse
from links import prep,metadata,filled
word=runpy.run_path(str(old00/'payment_even_check.py'))['word']
oldstages=[[0, 3, 6, 19, 23, 30, 54, 57, 67, 71, 97, 107, 111, 114, 117, 123, 126, 130, 131, 134, 137, 138, 141, 142, 145, 148, 151, 154, 157, 158, 161, 162, 165, 168, 172, 173, 176, 179, 350, 353, 370, 386, 391, 397, 408, 412, 415, 418, 426, 430, 438, 441, 444, 449, 452, 455, 608, 612, 638, 644, 645, 649, 655, 680, 692, 698, 703, 709, 1468, 1471, 1474, 1477, 1480, 1481, 1488, 1489, 1492, 1493, 1496, 1497, 1501, 1504, 1505, 1508, 1511, 1512, 1515, 1516, 1519, 1522, 1523, 1526, 1802, 1803], [18, 26, 44, 50], [20, 120, 127, 169, 209, 366, 387, 626, 1484, 1485], [405, 1500, 1800], [40, 191, 200, 203, 206, 221, 251, 254, 257, 272, 290, 332, 360, 398, 434], [84, 275, 281, 287, 293, 445, 618, 622, 630, 684, 699, 1707, 1716]]
def pull(ms,t):return sum(((ms>>v)&1)<<i for i,v in enumerate(t))
def mhat(sets,T):return [pull(sets[u],T) for u in T]

def wpop(w,A,b):
 h=[0]*32
 for q,m in zip(w,A):
  if q!=1:h[(m&15)+16*int(q==0)]+=1
 inv=0
 for i in range(2):
  for j in range(2,4):
   u=2-sum(m>>i&m>>j&1 for m in A);assert u>=0
   h[(1<<i)|(1<<j)]+=u;inv+=u
 h[16]+=99-b-inv;assert min(h)>=0 and sum(h)==95
 return h
def can(a,b):
 R=tuple(a)+tuple(x for x in b if x not in a);I={x:i for i,x in enumerate(R)};rt,key=relabel(tuple(range(16)),tuple(I[x] for x in b))
 return [tuple(R[x] for x in t) for t in rt],key
def sig(q,t):return tuple(mhat(q[5],t)),tuple(mhat(q[6],t)),tuple(q[7][i] for i in t),tuple(q[8][i] for i in t)
def target(h,P):return tuple(h[16*v+sum((r>>i&1)<<p for i,p in enumerate(P))] for v in (0,1) for r in range(16))
def make():
 raw=ledger.read_text().splitlines();cored=group(raw);assert len(raw)==3872 and len(cored)==211
 gone=set(sum(oldstages,[]));assert gone<=set(cored) and len(gone)==139 and sum(len(x) for k,x in cored.items() if k not in gone)==1111
 db=defaultdict(list);ng=0
 for sn,entries in cored.items():
  ID=int(sn)
  if ID in gone:continue
  q=parse(raw[ID]);ts,key=can(*q[4]);sg=min(sig(q,t) for t in ts);hg=set();ts=[t for t in ts if sig(q,t)==sg]
  P=tuple(i for i,v in enumerate(sg[2]) if v==1);assert len(P)==4
  for nr in entries:
   qr=parse(raw[nr]);sr,k=can(*qr[4]);assert k==key;hh=qr[9].copy()
   for val,m in zip(qr[7],qr[5]):
    if val!=1:hh[(m&15)+16*int(val==0)]+=1
   ok=False
   for t in sr:
    if sig(qr,t)!=sg:continue
    hg.add(target(hh,[t[i] for i in P]));ok=True
   assert ok
  qq,F=prep(q)
  if qq is None:continue
  dom=metadata(qq,[],word);allgr={}
  for g in filled(qq,dom):
   r=list(qq);r[5]=g;r[6]=[(1<<26)-1]*26
   e=exterior(r,word)
   for t in ts:
    gg=tuple(mhat(g,t));ew=frozenset(pull(w[0],t) for w in e)
    assert gg not in allgr or ew==allgr[gg]
    allgr[gg]=ew
  if allgr:db[key].append((ID,sg,P,hg,allgr))
  ng+=len(allgr)
 print('make',len(cored)-len(gone),sum(map(len,db.values())),ng,flush=True)
 assert len(cored)-len(gone)==sum(map(len,db.values()))==72 and ng==123
 return db
def extract(rec): 
 b,n=struct.unpack_from('ii',rec);rt=[tuple(struct.unpack_from('16i',rec,8+j*64)) for j in range(4)]
 A=struct.unpack_from('Q'*n,rec,296);F=struct.unpack_from('Q'*n,rec,296+8*n)
 return n,rt,A,F
def gen():
 fn=Path('base.bin');buf=fn.read_bytes();i=0
 while i<len(buf):
  n=struct.unpack_from('i',buf,i+4)[0];rec=buf[i:i+296+16*n];i+=len(rec);yield extract(rec)
def sidepair(rt,j):
 a,b=rt[j],rt[j+2];return len(set(a)&set(b))
def scan(db):
 cnt=Counter();ids=Counter();orig=Counter();dead=set();start=time();stats=[]
 for idx,(n,rt,A,F) in enumerate(gen()):
  ty=tuple(sidepair(rt,j) for j in (0,1));orig[tuple(sorted(ty))]+=1
  # All 32,112 source joins are checked, not assumed to have their proposed red subtypes.
  for j in (0,1):
   u,v=rt[j],rt[j+2];P=set(u[:8])&set(v[:8]);N=set(u[8:])&set(v[8:]);t=(set(u[:8])&set(v[8:]))|(set(u[8:])&set(v[:8]));assert len(P)==2 and len(N)==len(t)
   if ty[j]==6:assert len(t)==2 and len(set(u.index(y)<8 for y in t))==2 and all(A[y]>>z&1 for y in P for z in N) and all(A[y]>>z&1 for y,z in combinations(t,2))
  if 4 in ty:continue
  w=[3*int(i in (0,1))-(a&3).bit_count()-(2*int(i in rt[0][:8])-int(i in rt[0]))-(2*int(i in rt[2][:8])-int(i in rt[2])) for i,a in enumerate(A)]
  assert set(i for i,v in enumerate(w) if v==1)==set(range(4));h=wpop(w,A,n);each=[]
  for j in (0,1):
   if ty[j]==2:each.append([None]);continue
   u,v=rt[j],rt[j+2];ts,key=can(u,v);res=[]
   for t in ts:
    z=tuple(w[i] for i in t);K=tuple(mhat(F,t));G=tuple(mhat(A,t));sn=t.index;mask=sum(1<<a for a in t)
    for ID,sg,P,hg,GGS in db.get(key,[]):
     if z!=sg[2] or any((a^b)&c&d for a,b,c,d in zip(G,sg[0],K,sg[1])) or target(h,[t[i] for i in P]) not in hg:continue
     for gi,(gg,ex) in enumerate(GGS.items()):
      if any((a^b)&c for a,b,c in zip(G,gg,K)):continue
      res.append((ID,gi,t))
   each.append(list(dict.fromkeys(res)))
  ct=tuple(sorted(ty));key=(ct,len(each[0])>0,len(each[1])>0);cnt[key]+=1
  if all(each):stats.append((idx,each));ids[ct]+=1

 print('done',orig,cnt,ids,flush=True)
 assert dict(orig)=={(2,2):256,(2,4):2432,(2,6):2816,(4,4):5224,(4,6):13640,(6,6):7744}
 assert dict(ids)=={(2,2):256,(2,6):576,(6,6):324}
 return dict(stats)
def emit(d,S,fd,R):
 def pr(*xs):print(*xs,file=fd)
 lib={}
 for k,it in d.items():
  for ID,_,_,_,mo in it:
   for gi,(g,ws) in enumerate(mo.items()):lib[(ID,gi)]=(g,ws)
 pr(len(lib))
 for (i,j),(g,w) in sorted(lib.items()):pr(i,j,*g,len(w),*sorted(w))

 pr(len(S))
 for i,(n,rt,A,F) in enumerate(gen()):
  if i not in S:continue
  print(i,*sum((list(r) for r in rt),[]),file=R)
  pr(i,n,*A,*F)
  for su in S[i]:
   if su==[None]:pr(0);continue
   pr(len(su)); 
   for i0,j,t in su:pr(i0,j,*t)
def run():
 rc=old00/'isolated_payment_join.cpp';s=rc.read_text();pat='stats[8]++;if(stats[8]<=maxOutput)'
 assert s.count(pat)==1
 out='stats[8]++;{static_assert(sizeof(int)==4 && sizeof(U)==8);static FILE*fi=fopen("base.bin","wb");assert(fi);fwrite(&n,4,1,fi);fwrite(&n,4,1,fi);fwrite(root,4,64,fi);fwrite(dm,8,4,fi);fwrite(adj,8,n,fi);fwrite(fixed,8,n,fi);}if(stats[8]<=maxOutput)'
 Path('dump.cpp').write_text(s.replace(pat,out));subprocess.run(['c++','-O3','-std=c++17','dump.cpp','-o','dump'],check=True)
 data=subprocess.check_output([sys.executable,'-IB',str(old00/'isolated_payment_input.py'),'00'])
 u=subprocess.run(['./dump','00'],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 assert '188192 161568 32112 hist 261' in u.stderr.decode()
 db=make();ss=scan(db)
 with open('stream','w') as f,open('rt','w') as r:emit(db,ss,f,r)
 subprocess.run(['c++','-O3','-std=c++17',str(home/'joint.cpp'),'-o','check'],check=True)
 with open('stream') as f:u=subprocess.run(['./check'],stdin=f,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,check=True)
 data=u.stderr.decode().splitlines();print('\n'.join(data[-4:]))
 assert data[-3:] == ['type 0 256 0 0 0 0 0 256 256 0','type 1 576 0 0 0 0 0 3712 576 0','type 2 324 0 0 8144 1748 3564 0 0 0']
 assert data[-4]=='Leaves 30826 tuples 491788 wired 29752'
 print('PASS: no adjacent-opposition b22/b22 double; Q0-containing cases not excluded here.')
with tempfile.TemporaryDirectory() as tmp:
 os.chdir(tmp);run()
