from pathlib import Path
import sys,subprocess,json,hashlib,tempfile
from itertools import combinations
if len(sys.argv)!=4:raise SystemExit('python verify.py PATH_TO_PAIRED39 root_input.clean work_b22_ledgers.dat')
old,inp,source=map(Path,sys.argv[1:]);sys.path.insert(0,str(old))
from links import parse,exterior,prep,metadata,filled,common,bits,select,pm,bip
from collections import Counter
def key(i,g):return hashlib.sha256((str(i)+':'+','.join(map(str,g))).encode()).hexdigest()
def yes(y,ds,tops):
 yy=dict(y);b=0;pr=[0]*len(tops)
 for ix,(C,r) in enumerate(ds):
  a=yy.pop(ix,0)
  if a:
   b+=a*r
   for j in C:pr[j]+=a
 assert not yy
 return sum(min(0,x) for x in pr)-b
def defined(G,Fs,fls,words):
 n=len(G);allq=range(len(words))
 for i in range(n):
  yield [a for a in allq if words[a]>>i&1],14-G[i].bit_count()
  for j in range(i):yield [a for a in allq if words[a]>>i&words[a]>>j&1],2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()
 yield allq,99-n
 for (s,V),fl in zip(Fs,fls):
  P=sum((v==1)<<i for i,v in enumerate(V));N=sum((v==-1)<<i for i,v in enumerate(V))
  for i,g in enumerate(G):yield [a for a in allq if words[a]>>i&1 and words[a]&fl],s+4*V[i]+(g&P).bit_count()-(g&N).bit_count()
def signedseed(p,F,g,ex):
 n=p[2];r,v=[z[0] for z in F];core=list(p);core[5]=g;fields=common(core,F,[],[])
 if fields is None:return None,None
 nms=[]
 for h,*_ in ex:
  if not(h>>r&1 or h>>v&1):continue
  if any((h&g[k]).bit_count()>2-(h>>k&1) for k in range(n)):continue
  if any((g[k]&g[l]).bit_count()+1>2-(g[k]>>l&1) for k,l in combinations(bits(h),2)):continue
  z=[-int(bool(h&3)),-int(bool(h&(1<<p[3][0]|1<<p[3][1]))),-(h>>r&1),-(h>>v&1)]
  ok=True
  for (shift,val),y in zip(fields[1],z):
   pp=sum((v>0)<<j for j,v in enumerate(val));ng=sum((v<0)<<j for j,v in enumerate(val));cn=h&ng
   if cn.bit_count()>shift+4*y+(h&pp).bit_count() or (y<0 and shift==4 and any(g[k]&cn for k in bits(cn))):ok=False;break
  if ok:nms.append(h)
 return core,nms
def build(p,F,g,ex,side):
 n=26;r,v=[z[0] for z in F];r,v=(v,r) if side else (r,v);core,masks=signedseed(p,F,g,ex)
 if core is None:return
 for z in masks:
  if not(z>>r&z>>v&1):continue
  for xs in select(r,v,g,z,masks):
   hs=[z,*xs];il=list(range(1,7));L=g[r]&~(1<<v);free=tuple(k for k in il if not hs[k]&L)
   for matches in pm(free,lambda a,b:(hs[a]&hs[b]).bit_count()<=1):
    E=[0]*7
    for a,b in matches:E[a]|=1<<b;E[b]|=1<<a
    Z=common(core,F,hs,E)
    if Z is None:continue
    G,fs=Z;shift,V=fs[2+side]
    if any(sum(V[j] for j in bits(G[t]))!=-shift-4*V[t] for t in range(33)):continue
    assert G[r].bit_count()==14
    yield tuple(hs),tuple(E),G,fs

def paired_seed(p,F,g,X,Y):
 kl,L,el=X;kr,R,er=Y
 if L[0]!=R[0] or any((a&b).bit_count()>2 for a in L[1:] for b in R[1:]):return
 H=[*L,*R[1:]];E=[*el]+[e<<6 for e in er[1:]];n=26;s=list(p);s[5]=g;Z=common(s,F,H,E)
 if Z is None:return
 G,fs=Z;r,v=[a[0] for a in F];L0=g[r]&~(1<<v);R0=g[v]&~(1<<r);aa=[t for t in range(27,33) if not G[t]&R0];bb=[t for t in range(33,39) if not G[t]&L0];edges=[]
 for a in aa:
  for b in bb:
   e=E.copy();e[a-n]|=1<<(b-n);e[b-n]|=1<<(a-n)
   if common(s,F,H,e) is not None:edges.append((a,b))
 possible=False
 for match in bip(tuple(aa),tuple(bb),lambda a,b:(a,b) in edges):
  e=E.copy()
  for a,b in match:e[a-n]|=1<<(b-n);e[b-n]|=1<<(a-n)
  if common(s,F,H,e) is not None:possible=True;break
 if possible:return G,fs,edges
def outside39(G,fs,r,v,basis):
 qs=[[],[],[]]
 for k in range(64):
  if k.bit_count()<=2:qs[k.bit_count()].append(k)
 ban=[sum((int((i==j and h.bit_count()==14) or (i!=j and (h&G[j]).bit_count()==2-(h>>j&1)))<<j) for j in range(39)) for i,h in enumerate(G)]
 signed=[(sum((z==1)<<j for j,z in enumerate(V)),sum((z==-1)<<j for j,z in enumerate(V))) for ss,V in fs[2:]];out=[]
 for h in basis:
  if any(ban[j]&h for j in bits(h)):continue
  a=2-(h&G[r]).bit_count();b=2-(h&G[v]).bit_count()
  for z in (0,1):
   if not(0<=a-z<=2 and 0<=b-z<=2):continue
   for x in qs[a-z]:
    for y in qs[b-z]:
     w=h|(z<<26)|(x<<27)|(y<<33)
     if any(ban[j]&w for j in bits(w)):continue
     if any((w&N).bit_count()!=2+(w&P).bit_count() for P,N in signed):continue
     if any((w&t).bit_count()>2-(w>>j&1) for j,t in enumerate(G)):continue
     out.append(w)
 assert len(out)==len(set(out));return out
def group_price(G,fs,fls,ws,edges,yp):
 n=len(G);Y=dict(yp);p=Counter();cost=0;row=0
 def rowprice(t):
  nonlocal row,cost
  a=Y.pop(row,0);row+=1;cost+=a*t;return a
 for i,g in enumerate(G):
  p[i,i]=rowprice(14-g.bit_count())
  for j in range(i):p[j,i]=rowprice(2-(g>>j&1)-(g&G[j]).bit_count())
 sf=[]
 for (ss,V),fl in zip(fs,fls):
  P=sum((v>0)<<j for j,v in enumerate(V));N=sum((v<0)<<j for j,v in enumerate(V))
  sf.append([rowprice(ss+4*V[i]+(h&P).bit_count()-(h&N).bit_count()) for i,h in enumerate(G)])
 o=rowprice(60);sites=sorted({t for e in edges for t in e});ew={t:rowprice(1) for t in sites}
 assert not Y
 val=0
 for w in ws:
  s=list(bits(w));z=o+sum(p[a,a] for a in s)+sum(p[a,b] for a,b in combinations(s,2))
  for fl,hh in zip(fls,sf):
   if fl&w:z+=sum(hh[t] for t in s)
  val+=min(0,z)
 for a,b in edges:
  z=p[a,a]+p[b,b]+p[a,b]+ew[a]+ew[b]
  for t in bits(G[a]):z+=p[min(t,b),max(t,b)]
  for t in bits(G[b]):z+=p[min(t,a),max(t,a)]
  for (ss,V),h in zip(fs,sf):z-=V[b]*h[a]+V[a]*h[b]
  val+=min(0,z)
 return val-cost

def left(w):return w&((1<<33)-1)
def right(w):return (w&((1<<27)-1))|((w>>33)<<27)
def twoscreen(G,ws,edges,ld,rd):
 aa=sorted(set(a for a,b in edges));bb=sorted(set(b for a,b in edges))
 if any(left(G[b]) not in ld for b in range(33,39) if b not in bb):return None
 if any(right(G[a]) not in rd for a in range(27,33) if a not in aa):return None
 es=[(a,b) for a,b in edges if left(G[b]|1<<a) in ld and right(G[a]|1<<b) in rd]
 if len(aa)!=len(bb) or not any(True for t in bip(tuple(aa),tuple(bb),lambda a,b:(a,b) in es)):return None
 w=[h for h in ws if left(h) in ld and right(h) in rd];return w,es
def run():
 here=Path(__file__).resolve().parent;raw=source.read_bytes();assert hashlib.sha256(raw).hexdigest()=='8a0b456ef176220b981d39ef1dd6d5c68c72f54805cd398dd9cface4359bd1e0';lines=raw.decode().splitlines()
 with inp.open() as fi:fi.readline();n,*word=map(int,fi.readline().split())
 assert n==len(word)==113
 bank=json.loads((here/'prices.json').read_text());tot=Counter();gaps=[]
 with tempfile.TemporaryDirectory() as tmp:
  exe=Path(tmp)/'screen';subprocess.run(['c++','-O3','-std=c++17',str(here/'screen.cpp'),'-o',str(exe)],check=True)
  child=subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
  for ix,entry in bank.items():
   i=int(ix);p,F=prep(parse(lines[i]));ex=exterior(p,word);dm=metadata(p,ex,word);r0,v0=[z[0] for z in F];stats=Counter();todo=dict(entry)
   for g in filled(p,dm):
    stats['G26']+=1;id0=key(i,g);meta=todo.pop(id0);O={};S33={}
    for sd,prices in meta['sides'].items():
     side=int(sd);prices=prices.copy();r,v=(v0,r0) if side else (r0,v0);basis=[h for h,*_ in ex if not h>>r&1];child.stdin.write('m '+str(len(basis))+' '+' '.join(map(str,basis))+'\n');child.stdin.flush();O[side]=[]
     for hs,E,G,fs in build(p,F,g,ex,side):
      k=key(i,G);typ,pr=prices.pop(k);stats['G33']+=1
      
      fls=[3,1<<p[3][0]|1<<p[3][1]]+[0 if rr==r else 1<<rr for rr,_,_,_ in F];defs=[]
      for (_,V),fl in zip(fs,fls):defs.extend([sum((y==sg)<<t for t,y in enumerate(V)) for sg in (1,-1)]+[fl])
      child.stdin.write('g '+' '.join(map(str,[r,v]+defs+G))+'\n');child.stdin.flush();d=list(map(int,child.stdout.readline().split()));cnt=d.pop(0);assert cnt==len(d)==len(set(d))
      if typ=='keep':O[side].append((k,hs,E));S33[k]=set(d);continue
      if typ=='screen':assert cnt==0;stats['screen']+=1
      else:
       assert typ=='cert' and cnt>0;gap,yy=pr;actual=yes(yy,defined(G,fs,fls,d),d);assert actual==gap and gap>0;gaps.append(gap);stats['single-price']+=1
     assert not prices
    if len(O)==1:assert not list(O.values())[0]
    else:
     edges=meta['join'].copy();basis=[h for h,*_ in ex if not(h>>r0&1 or h>>v0&1)]
     for x in O[0]:
      for y in O[1]:
       t=paired_seed(p,F,g,x,y)
       if t is None:continue
       G,fs,options=t;hs=outside39(G,fs,r0,v0,basis);o=edges.pop(x[0]+'/'+y[0]);typ=o[0]
       if typ=='plain':gap,yy=o[1:];stats['plain-price']+=1
       else:
        assert typ=='projected';test=twoscreen(G,hs,options,S33[x[0]],S33[y[0]])
        if o[1]=='noside':assert test is None;stats['no-projected-matching']+=1;continue
        assert o[1]=='cert' and test is not None;hs,options=test;gap,yy=o[2:];stats['projected-price']+=1
       delta=group_price(G,fs[:2],[3,1<<p[3][0]|1<<p[3][1]],hs,options,yy);assert delta==gap and gap>0;gaps.append(gap)
     assert not edges
   assert not todo;tot.update(stats);print('PASS',i,dict(stats),flush=True)
  child.stdin.close();child.wait();assert child.returncode==0
 print('PASS',len(bank),'edgeless native classes:',dict(tot),'minimum strict integer gap',min(gaps))
if __name__=='__main__':run()

