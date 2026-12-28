"""Exact replay, Python 3.10+ and Node 18+. No optimization library or network."""
import base64,gzip,hashlib,itertools,json,subprocess,sys
from collections import Counter
from pathlib import Path
from math import comb
HOME=Path(__file__).resolve().parent
def bits(w):
 while w:
  z=w&-w;yield z.bit_length()-1;w^=z
def panels(R,a,b):
 P,N,C,D=255,255<<8,31<<16,31<<21;b<<=8
 for sw in (False,True):
  S,T=(C,D) if not sw else (D,C)
  h=lambda j:(R[j]&P).bit_count()
  hs=sorted(h(j) for j in bits(S));ot=sorted(h(j) for j in bits(T))
  if not (0 in hs and 0 not in ot):continue
  # The e=11 catalog asserts any oriented side in question has this height pattern.
  assert hs==[0,1,1,1,2] and ot==[1]*5
  z=next(j for j in bits(S) if h(j)==2);Z=1<<z
  if not sw:A=(C^Z,b,P^a);B=(D,a|Z,(N^b)|Z)
  else:A=(D^Z,a,N^b);B=(C,b|Z,(P^a)|Z)
  ell=[]
  for j in range(26):
   m=1<<j;v={2+4*(int(bool(x&m))-int(bool(y&m)))+(R[j]&x).bit_count()-(R[j]&y).bit_count() for x,y in zip(A,B)}
   assert len(v)==1;ell.append(v.pop())
  assert min(ell)>=0 and sum(ell)==42 and ell[z]==0
  assert all(sorted(ell[j]for j in bits(b))==[0,0,1,1,1] for b in B)
  assert all(sum(ell[j]for j in bits(a))==11 for a in A)
  yield A,B,ell
def deck_catalog():
 cc=(53,77,83,106,154,166,169,212);rr=tuple(sum((m>>i&1)<<j for j,m in enumerate(cc))for i in range(8))
 def pairs(P):return [(1<<a)|(1<<b)for a,b in itertools.combinations(range(8),2)if (P[a]&P[b]).bit_count()==1]
 cp,cn=pairs(rr),pairs(cc);assert len(cp)==len(cn)==8
 out=[]
 for ns in itertools.permutations(cn):
  if any((p>>i&1) and (n&r).bit_count()>1 for p,n in zip(cp,ns)for i,r in enumerate(rr)):continue
  if any((n>>j&1) and (p&r).bit_count()>1 for p,n in zip(cp,ns)for j,r in enumerate(cc)):continue
  hs=[p|(n<<8)for p,n in zip(cp,ns)];d={0:11,**dict.fromkeys(hs,1)}
  for i,j in itertools.product(range(8),repeat=2):
   m=(1<<i)|(1<<(8+j));d[m]=2-(rr[i]>>j&1)-sum(h&m==m for h in hs)
  if min(d.values())>=0:out.append(d)
 assert len(out)==1820;return out
def data(o,A,B,ell,R,heights):
 k=o['l'];v=o['d'];Q=87
 extra=[3,13,57,18,24,6,122,156-sum(comb(e,2)for e in ell),60,*ell,*([6]*26),*(26-ell[j]-sum(ell[i] for i in bits(R[j]))for j in range(26))]
 assert len(extra)==Q
 E=v[:k]+extra;U=v[k:];types=[];cols=[]
 for w,js in zip(o['masks'],o['cols']):
  jj=tuple(bits(w));ac=[(a&w).bit_count()for a in A];bc=[(b&w).bit_count()for b in B];t=ac[0]-bc[0];assert all(x-y==t for x,y in zip(ac,bc))
  opts=[]
  if w==0:opts.append((0,0,6))
  if 0<=2-t<=3 and all(ell[j]for j in jj):opts.append((1,2-t,0))
  for r in range(4):
   h=2+t+r
   if 0<=h<=13 and len(jj)+r+h<=14:opts.append((2,r,h))
  for c,r,h in opts:
   if heights and (any(r+x>(1,4,3)[c] for x in ac) or (c==1 and max(bc)>2)):continue
   a=[(pos if pos<k else pos+Q,1) for pos in js]
   vals=[int(c==j)for j in range(3)]+[int(c==1)*r,int(c==2)*r,comb(r,2),int(c==2)*h,comb(h,2),r*h]
   a.extend((k+j,q)for j,q in enumerate(vals)if q)
   if c==1:a.extend((k+9+j,1)for j in jj)
   if r:a.extend((k+35+j,r)for j in jj)
   if h:a.extend((k+61+j,h)for j in jj)
   cols.append(a);types.append((w,c,r,h))
 return E,U,cols,types
def dot(y,b):return sum(v*w for v,w in zip(y,b,strict=True))
def dense(p,n):
 z=[0]*n
 for i,v in p:
  assert type(i) is int and type(v)is int and 0<=i<n and z[i]==0 and v;z[i]=v
 return z
def verify_direct(E,U,cs,rr):
 p,gap=rr;v=dense(p,len(E)+len(U));assert min(v[len(E):],default=0)>=0
 assert min(sum(v[i]*x for i,x in c)for c in cs)>=0
 actual=dot(v,E+U);assert actual==gap and gap<0;return gap
def verify_decks(E,U,cs,ty,R,cats,prices):
 gs=sorted({w&65535 for w,c,r,h in ty});ix={g:i for i,g in enumerate(gs)};used=Counter(w&65535 for w in R[16:]);ds={}
 for z,d in enumerate(cats):
  if any(v>d.get(m,0)for m,v in used.items()) or any(d[m]-used[m]>0 and m not in ix for m in d):continue
  b=[d.get(m,0)-used[m]for m in gs]
  if sum(b)==73:ds[z]=b
 nd=len(ds);m=len(E);s=len(gs);least=None
 for lev,ex,p in prices:
  assert lev==0 and ex in ds
  v=dense(p,m+s+len(U));assert min(v[m+s:],default=0)>=0
  base=v[:m]+v[m+s:];special=v[m:m+s]
  assert min(sum(base[i]*x for i,x in col)+special[ix[tt[0]&65535]]for col,tt in zip(cs,ty))>=0
  lower=dot(base,E+U)
  paid={j:lower+dot(special,b)for j,b in ds.items()};assert paid[ex]<0
  bad={j for j,x in paid.items()if x<0};gg=max(paid[j]for j in bad)
  least=gg if least is None else max(least,gg)
  for j in bad:del ds[j]
 assert not ds,(len(ds),sorted(ds)[:5]);return nd,least
def main():
 packet=gzip.decompress(base64.b64decode(b''.join((HOME/f'prices-part-{i:02d}').read_bytes() for i in range(14))));assert hashlib.sha256(packet).hexdigest()==(HOME/'prices.sha256').read_text().strip()
 cert=dict((i,(mode,pr))for i,mode,pr in json.loads(packet))
 js=str(HOME/'canonical.cjs')
 result=subprocess.run(['node',js,'--cores'],capture_output=True,text=True,check=True);cases=list(map(json.loads,result.stdout.splitlines()));assert len(cases)==7653
 Q=subprocess.Popen(['node',js],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
 cat=deck_catalog();tall=Counter();by=Counter();worst=-10**100;ndef=0
 for i,a,b,R in cases:
  hs=[sorted((R[j]&255).bit_count()for j in pp)for pp in (range(16,21),range(21,26))]
  n=sum(0 in h for h in hs);tall[n]+=1
  if n!=1:continue
  ps=list(panels(R,a,b));assert len(ps)==1
  if "--partial" in sys.argv and i not in cert:continue
  A,B,ell=ps[0];mode,p=cert.pop(i);by[mode]+=1
  Q.stdin.write(json.dumps([i,a,b,R])+'\n');Q.stdin.flush();o=json.loads(Q.stdout.readline());assert 'instant' not in o
  e,u,c,ty=data(o,A,B,ell,R,mode!='base')
  if mode in ('base','height'):g=verify_direct(e,u,c,p)
  else:
   assert mode=='deck';nn,g=verify_decks(e,u,c,ty,R,cat,p);ndef+=nn
  worst=max(worst,g)
 Q.stdin.close();assert Q.wait()==0 and not cert
 assert tall=={0:6184,1:1194,2:275}
 if sum(by.values())!=1194:
  print("INCOMPLETE",dict(by),"tested deck leaves",ndef,"weakest strict",worst);sys.exit(2)
 print('PASS e11 census',dict(tall),'all three-mother cores',dict(by),'deck leaves',ndef,'least strict gap',worst)
if __name__=='__main__':main()
