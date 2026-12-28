from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
import sys,json,hashlib
if len(sys.argv)!=5:raise SystemExit('python follow.py PREVIOUS_39_DIR PREVIOUS_CORE_DIR root_input.clean work_b22_ledgers.dat')
p39,core,wi,lf=map(Path,sys.argv[1:])
sys.path.insert(0,str(p39));import links
from core import group,signature,base,exterior,parse,bits,nn
def caprows(p,F,words,j):
 us,rr=base(p,words);ex=exterior(p,words);dom=links.metadata(p,ex,words);z=ex[j][0];q=len(us);n=26;g=p[5];k=p[6]
 active=[];ub=us.copy()
 for i,(h,m1,m2,t) in enumerate(ex):
  if i==j:continue
  v=(h&z).bit_count()
  if v>2:ub[i]=0;continue
  if v>1 or not t:continue
  if any(ex[j][s+1]<16 and ex[i][s+1]<16 and any(V[u]<0 for u in bits(h&z)) for s,V in enumerate(p[7:9])):continue
  active.append((q+len(active),i,h))
 U=ub+[us[i] for _,i,_ in active]*2
 def rows():
  yield from rr
  yield Counter({j:1}),1
  yield Counter({a:1 for a,i,h in active}),14-z.bit_count()
  for u in range(n):
   co=Counter({a:1 for a,i,h in active if h>>u&1})
   for a,h in dom.get(u,[]):
    t=(h&z&~k[u]).bit_count()
    if t:co[a]+=t
   yield co,2-(z>>u&1)-(g[u]&z).bit_count()
  for s,V in enumerate(list(p[7:9])+[d[1] for d in F]):
   if s<2:
    def ng(i):return ex[i][1+s]<16
   else:
    def ng(i):return (ex[i][0]>>F[s-2][0])&1
   yield Counter({a:1 for a,i,h in active if ng(i)}),(4 if s<2 else 2)-4*int(ng(j))+sum(V[t] for t in bits(z))
  for a,i,h in active:yield Counter({a:1,i:-1,a+len(active):1}),0
 return U,rows(),ex
def chk(p,rows,us):
 y=dict(p[0]);a=[0]*len(us);b=0
 for ix,(co,r) in enumerate(rows):
  z=y.pop(ix,0)
  if z:
   b+=z*r
   for i,x in co.items():a[i]+=x*z
 assert not y
 gap=sum(min(0,x)*t for x,t in zip(a,us))-b;assert gap>0 and gap==p[1];return gap
Rev=(8,10,12,15,9,11,13,14,0,4,1,5,2,6,7,3)
assert all((nn[i]>>j&1)==(nn[Rev[i]]>>Rev[j]&1) for i in range(16) for j in range(16))
def flip(p):
 q=list(p);q[4]=[tuple(v[i] for i in Rev) for v in p[4]];q[7],q[8]=q[8],q[7];return q
def run():
 src=lf.read_bytes();assert hashlib.sha256(src).hexdigest()=='8a0b456ef176220b981d39ef1dd6d5c68c72f54805cd398dd9cface4359bd1e0';lines=src.decode().splitlines()
 with wi.open() as f:f.readline();n,*words=map(int,f.readline().split())
 assert n==len(words)==113
 D=group(lines);s=json.loads((core/'prices.json').read_text());known=set(map(int,s['cert']))|{18,26,44,50};bank=json.loads(Path(__file__).with_name('cap-prices.json').read_text())
 gaps=[]
 for ii,(which,ps) in bank.items():
  i=int(ii);p,F=links.prep(parse(lines[i]));assert p is not None
  choices=[(F[0][0],F[1][0])]+[(a,b) for a in (0,1) for b in p[3][:2]];a,b=choices[which];assert (p[5][a]>>b&1) and not (p[5][a]&p[5][b])
  ex=exterior(p,words);js=[t for t,(h,*_) in enumerate(ex) if h>>a&h>>b&1]
  assert set(js)==set(map(int,ps))
  for j in js:
   u,r,e=caprows(p,F,words,j);gaps.append(chk(ps[str(j)],r,u))
  assert i not in known;known.add(i)
 # Complete re-embeddings, normalized only by checked literal permutations.
 db=defaultdict(list);back={};ct=0
 for i in sorted(D):
  p,F=links.prep(parse(lines[i]))
  if p is None:continue
  dm=links.metadata(p,[],words)
  for j,g in enumerate(links.filled(p,dm)):
   q=list(p);q[5]=g;q[6]=[(1<<26)-1]*26
   h=signature(q);db[h].append((i,j));back[h]=signature(flip(q));ct+=1
 assert ct==255 and len(db)==251
 good={h for h,v in db.items() if not any(i in known for i,j in v)}
 avail={i for h in good if back[h] in good for i,j in db[h]}
 pending=(set(D)-known)-avail
 assert pending=={405,1500,1800} and len(avail)==100 and sum(len(D[i]) for i in avail)==1811
 print('PASS 10 cap nuclei,',len(gaps),'exact prices, min gap',min(gaps),'255 complete boards / 251 strict keys; 3 further nuclei excluded by sign reversal. 100 original cores/1811 labelled ledgers not excluded by these stages.')
if __name__=='__main__':run()

