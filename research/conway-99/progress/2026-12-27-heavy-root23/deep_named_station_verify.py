import sys,json,gzip
from pathlib import Path
srcfile=Path(sys.argv[1]) if __name__=='__main__' else Path(__file__).with_name('b4same_complete_verify.py')
src=srcfile.read_text().split("if __name__==")[0];exec(src)
def starG(G,sp):
 n=len(G);W,E=sp
 g=[G[i]|sum(bit(w,i)<<(n+j)for j,w in enumerate(W))for i in range(n)]+list(W)
 for a,b in E:g[n+a]|=1<<(n+b);g[n+b]|=1<<(n+a)
 return g
def prep35(G0,g,mp,mq,fd,gd,cs,Fm,Gm,p,needLP=False):
 o=len(G0);n=len(g);old=(1<<o)-1;ky=lambda w,m:sum(bit(w,i)<<j for j,i in enumerate(m))
 f=Counter(fd);h=Counter(gd)
 for i in range(o,n):f[ky(g[i]&old,mp)]-=1;h[ky(g[i]&old,mq)]-=1
 if min(f.values())<0 or min(h.values())<0:return "negative",0
 pe=g[p]&~old; P=[i for i in range(o,n)if bit(pe,i)]
 X=[[sum(1<<i for i in v)for v in combinations(P,k)]for k in range(3)]
 need=[];forbid=[0]*n
 for i,gi in enumerate(g):
  for j in range(i):
   r=2-bit(gi,j)-(gi&g[j]).bit_count()
   if r<0:return "over",0
   if r==0:forbid[i]|=1<<j;forbid[j]|=1<<i
   else:need.append((i,j))
 F2=sum(1<<i for i in range(n) if not bit(Fm,i)and(g[i]&Fm).bit_count()==4)
 G2=sum(1<<i for i in range(n) if not bit(Gm,i)and(g[i]&Gm).bit_count()==4)
 can=[]
 for w in cs:
  if bit(w,p)or f[ky(w,mp)]==0 or h[ky(w,mq)]==0:continue
  k=2-(g[p]&w).bit_count()
  if not 0<=k<=2:continue
  for t in X[k]:
   v=w|t
   if (w&Fm).bit_count()==4 and v&F2 or (w&Gm).bit_count()==4 and v&G2:continue
   q=v
   while q:
    b=q&-q;q-=b;i=b.bit_length()-1
    if q&forbid[i]:break
   else:
    if all((b&v).bit_count()<=2-bit(v,i)for i,b in enumerate(g)):can.append(v)
 def allcovered(cs):
  row=[0]*n
  for v in cs:
   q=v
   while q:
    b=q&-q;q-=b;row[b.bit_length()-1]|=v
  return all(bit(row[i],j)for i,j in need)
 if not allcovered(can):return 'noRow',0
 can=gram_screen(g,can)
 if not allcovered(can):return 'noGramRow',len(can)
 return 'rowsOK',can

def statid(w,mp):
 return sum(bit(w,i)<<j for j,i in enumerate(mp))
def slotqty(g,f0,h0,mp,mq,o):
 f=Counter(f0);h=Counter(h0)
 for i in range(o,len(g)):
  f[statid(g[i],mp)]-=1;h[statid(g[i],mq)]-=1
 return f,h
def linechoice(g,cs,f,h,mp,mq):
 n=len(g);p0=[0]*n;pp=[0]*n
 for j,w in enumerate(cs):
  s=w
  while s:
   b=s&-s;s-=b;p0[b.bit_length()-1]|=1<<j
 rows=[]
 for i,v in enumerate(g):
  if 14-v.bit_count()>0:rows.append((p0[i],('d',i)))
  for j in range(i):
   r=2-bit(v,j)-(v&g[j]).bit_count()
   if r>0:rows.append((p0[i]&p0[j],('p',i,j)))
 for flag,m,d in ((0,mp,f),(1,mq,h)):
  b={}
  for j,w in enumerate(cs):
   k=statid(w,m);b[k]=b.get(k,0)|(1<<j)
  rows += [(b.get(k,0),('f',flag,k))for k,z in d.items()if z>0]
 inc,key=min(rows,key=lambda z:(z[0].bit_count(),z[1]))
 return key,[w for i,w in enumerate(cs)if bit(inc,i)]
def refine(g,ca,w,f,h,mp,mq,Fm,Gm):
 n=len(g);ng=[z+(bit(w,i)<<n)for i,z in enumerate(g)]+[w];yes=[]
 # All pairs of named sites whose remaining codegree has now reached 0. No outside vertex can touch both.
 forbidden=[0]*(n+1)
 for i,z in enumerate(ng):
  for j in range(i):
   q=2-bit(z,j)-(z&ng[j]).bit_count()
   if q<0:return ng,[]
   if not q:forbidden[i]|=1<<j;forbidden[j]|=1<<i
 sat=sum(1<<i for i,z in enumerate(ng)if z.bit_count()==14)
 fkey=statid(w,mp);hkey=statid(w,mq)
 bF=fd2=(w&Fm).bit_count()==4;bG=(w&Gm).bit_count()==4
 for c in ca:
  if f[statid(c,mp)]==int(statid(c,mp)==fkey)or h[statid(c,mq)]==int(statid(c,mq)==hkey):continue
  for a in (0,1):
   v=c+(a<<n)
   if sat&v or (a and ((bF and (c&Fm).bit_count()==4) or(bG and(c&Gm).bit_count()==4))):continue
   if any((z&v).bit_count()>2-bit(v,i)for i,z in enumerate(ng)):continue
   t=v
   while t:
    b=t&-t;t-=b
    if t&forbidden[b.bit_length()-1]:break
   else:yes.append(v)
 return ng,yes
def check_price(g,ca,mp,mq,f,h,v):
 n=len(g);pairs=list(combinations(range(n),2));rhs=[99-n]+[14-z.bit_count()for z in g]+[2-bit(g[i],j)-(g[i]&g[j]).bit_count()for i,j in pairs]+list(f.values())+list(h.values());qq=dict(v)
 assert v and len(v)==len(qq)and all(type(i)is int and 0<=i<len(rhs) and type(c)is int and c for i,c in qq.items())
 assert sum(rhs[i]*c for i,c in qq.items())<0
 off=1+n+len(pairs);cf={k:qq.get(off+i,0)for i,k in enumerate(f)};ch={k:qq.get(off+len(f)+i,0)for i,k in enumerate(h)};cp={uv:qq.get(1+n+i,0)for i,uv in enumerate(pairs)}
 for w in ca:
  a=statid(w,mp);b=statid(w,mq)
  if not f.get(a,0)or not h.get(b,0):continue
  ss=[i for i in range(n)if bit(w,i)];assert qq.get(0,0)+sum(qq.get(1+i,0)for i in ss)+sum(cp[p]for p in combinations(ss,2))+cf[a]+ch[b]>=0
def verify_extra(g,ca,mp,mq,f0,h0,Fm,Gm,o,tree,summary):
 f,h=slotqty(g,f0,h0,mp,mq,o);assert tree
 if any(q<0 for q in [*f.values(),*h.values()]):assert tree==['negative'];return
 if any(w.bit_count()>14 for w in g):assert tree==['over'];return
 ca=gram_screen(g,ca);key,poss=linechoice(g,ca,f,h,mp,mq);summary[tree[0]]+=1
 if not poss:assert tree==['empty',list(key)];return
 if tree[0]=='price':assert len(tree)==2;check_price(g,ca,mp,mq,f,h,tree[1]);return
 assert tree[0]=='split'and tuple(tree[1])==key and tree[2]==sorted(poss) and len(set(poss))==len(poss)==len(tree[3])
 for w,t in zip(sorted(poss),tree[3]):
  ng,cand=refine(g,ca,w,f,h,mp,mq,Fm,Gm);verify_extra(ng,cand,mp,mq,f0,h0,Fm,Gm,o,t,summary)
def verify_deep(x,y,s,ij,p,branch,trees):
 x,y,s=tuple(x),tuple(y),tuple(s);G,Fm,Gm,ca=next(shell(x,y,[s]));mp,mq=maps(x,y,branch);f=deckres(G,Fm,mp,ca)[ij[0]];h=deckres(G,Gm,mq,ca)[ij[1]]
 assert p in x;ss,_=socket(G,ca,Fm,Gm,mp,mq,f,h,p,x[x.index(p)^1])
 assert len(ss)==len(trees);ct=Counter()
 for star,t in zip(ss,trees):
  g=starG(G,star);z,a=prep35(G,g,mp,mq,f,h,ca,Fm,Gm,p)
  if z!='rowsOK':assert t==z;ct[z]+=1
  else:verify_extra(g,a,mp,mq,f,h,Fm,Gm,len(G),t,ct)
 return len(ss),dict(ct)

if __name__=='__main__':
 a=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()));print('PASS full real extra-station branch:',verify_deep(*a))
