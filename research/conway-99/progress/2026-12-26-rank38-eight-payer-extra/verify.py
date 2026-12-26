"""Conway-99: exact signed marking inventory, Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import lcm
import base64,zlib,json
WORDS=["aaaaaaaaaaaaaacaaacaaaacaaaa","aaaaaaaaaaaaaccaacacaaaccaaa","aaaaaaaaaaaaaccaccaaccccccaa","aaaaaaaaaaacaaccaaacaaaccacc","aaaaaaaaaaaccacacccaacaacccc","aaaaaaaaacaaacaaacaacacaacac","aaaaaaaaacaacaaaaccaaccaaccc","aaaaaaaaacaacaaacaaaaaaaaccc","aaaaaaaaacaacaaacaaaaacccccc","aaaaaaaaacaacaaacaaaacaaaaaa","aaaaaaaaacaacaaacaaaaccccccc","aaaaaaaaacaacaaacaacccaaacca","aaaaaaaaacaacaaacaacccaccaaa","aaaaaaaaacaacaaacaacccaccaac","aaaaaaaacaacaaacaaaaaaaacccc","aaaaaaaaccaaaacacacaccacaacc","aaaaaaaaccacacaaccaaaaaaaccc","aaaaaaaaccacacaaccaaacaaaccc","aaaaaaaaccacacacacaacccaacaa","aaaaaaacaacaaacacccaccacccaa","aaaaaaacacaccaaaacacacaacacc","aaaaaaaccccaccaccacaacccaaaa","aaaaaaccaaaaacaaacaaaaaaaacc","aaaaacaaaacaaaaaacaccacaccca","aaaaacaacaaaaacaaacaaccaaacc","aaaaacaacaacaacacacaaaaacccc","aaaaacaacaacaacacacaacaacccc","aaaaacacaaaaaaaaaacccaccaaca","aaaaacacaacaaaaaaacccaaaccca","aaaaacacaacaaaaaaacccaaacccc","aaaaacacaacaaaaaaacccaacacca","aaaaacacaacaaaaaaacccaacaccc","aaaaacacaacaaaaaaacccaccaaca","aaaaacacaacaaaaaaacccaccaacc","aaaaacacaacaaaaaaaccccccaaaa","aaaaacacaacaaaaaaaccccccaaac","aaaaacacaacaaaaaaccacccaacaa","aaaaacacaccaaaccaacaaaccaacc","aaaaacacaccacacccacaacccaaaa","aaaacaaaccacaaacaaaccaaccacc","aaacaaaaccacacaaaaacccccaaac","aacacacaaccacaaaaacacaacacac","aaccaaaaaaaaaaaaaaaccaaccccc","aaccaaaaaaaaaaaaaccccccaacca","aaccaaaaaaaaaacaaccccccaacca","acaaacaaaaaaaaaaaaaccacacccc","caaaaaaaaaaaaccaacacaaaccaaa","caaaaaaaacaacaaaaaaccaaccccc","cacaaaaaaaaaaacaaacaaaaccccc","cacaaaaaaaaaaacaaacacaaccccc","cacaacaaaaaaaaaaaaaccaaacccc","caccaaaaaaaaaaaaaacccaacaccc","caccaaaaaaaaaacaaacccaacaccc","ccaaaaaaaaaaaaaaaccccacaccca","ccaaaaaaaaaaaacaaccccacaccca","ccaaacaacaacaacacacaaaaacccc","ccaaacacaaaaaaaaaaaacaaacccc","cccaaaaaaaaaaacaaacaaaaacccc"]
def inv(m):
 n=len(m); a=[[F(v) for v in row]+[F(j==i) for j in range(n)]for i,row in enumerate(m)]
 for i in range(n):
  k=next(j for j in range(i,n)if a[j][i]);a[i],a[k]=a[k],a[i]
  t=a[i][i];a[i]=[z/t for z in a[i]]
  for j in range(n):
   if i!=j and a[j][i]:
    v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
 return [r[n:] for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(M,x):return [dot(r,x)for r in M]

def auts(h,classes):
 n=len(h);at=list(range(n));order=sorted(at,key=lambda i:(classes[i],tuple(sorted(h[i]))));m={};out=[]
 def go(l):
  if l==n:out.append(tuple(m[i]for i in at));return
  i=order[l]
  for j in at:
   if classes[i]==classes[j] and j not in m.values() and sorted(h[i])==sorted(h[j]) and all(h[i][x]==h[j][y] for x,y in m.items()):
    m[i]=j;go(l+1);del m[i]
 go(0);return out

def check(wi,word,prices):
 n=8; idx=range(n);E=[(i,j)for i in idx for j in range(i)]
 h0=[[7*(i==j) for j in idx]for i in idx]
 for k,(i,j)in enumerate(E):h0[i][j]=h0[j][i]={'a':1,'b':-1,'c':2,'d':-2}[word[k]]
 au0=auts(h0,[0]*n); counters=[0,0,0,0,0,0,0];visited=set()
 for _ in [None]:
  pay=list(idx);npay=len(pay);sig=[1 if x>0 else -1 for x in h0[pay[0]]]
  h=[[h0[i][j]*sig[i]*sig[j]for j in idx]for i in idx]
  if any(h[i][j]<0 for i in pay for j in pay):continue
  counters[0]+=1
  v=[int(i in pay)for i in idx];au=auts(h,v)
  B=inv([[2*x for x in row]for row in h]);C=inv([[35 if i==j else -1 if abs(h[i][j])==1 else -10 for j in idx]for i in idx])
  d=lcm(9,*(e.denominator for row in B for e in row),*(126*e.denominator for row in C for e in row))
  B=[[int(e*d)for e in row]for row in B];C=[[int(e*d/126)for e in row]for row in C];Bv=mv(B,v)
  targets=[99]+[14]*n+[15]*n+sum(([2*abs(h[i][j])]+[2 if abs(h[i][j])==1 else 0]*3 for i,j in E),[])
  rows=[];eper=[(i,j)for i in range(npay) for j in range(i)];rb=len(targets);tr=[]
  for u in product(range(3),repeat=n):
   su=[i for i in idx if u[i]==1];sw=[i for i in idx if u[i]==2]
   if any(abs(h[i][j])==2 and ((u[i]==2 and u[j]) or (u[j]==2 and u[i])) for i,j in E):continue
   anchor=next((i for i in pay if i in su),su[0]if su else 0)
   s=[(1 if h[anchor][i]>0 else -1)if i in su else 0 for i in idx];z=[int(i in sw)for i in idx]
   if any(s[i]*s[j]*h[i][j]<0 for i,j in E):continue
   t=[-4+9*abs(q)+18*zz for q,zz in zip(s,z)];ct=mv(C,t);rx=4*d//9-dot(s,mv(B,s))-dot(t,ct)
   if rx<0:continue
   raw=[0]+[1+i for i in su]+[1+n+i for i in sw]
   for b,(i,j) in enumerate(E):
    raw.extend(1+2*n+4*b+c for c,cond in enumerate((abs(s[i]*s[j]),z[i]*abs(s[j]),abs(s[i])*z[j],z[i]*z[j])) if cond)
   bmi=sum(1<<i for i,j in enumerate(pay)if s[j]);rows.append((s,su,sw,ct,rx,7*dot(s,Bv),raw,bmi))

  for T in product([-13,5],repeat=8):
   if T.count(-13)>1:continue
   ry=196*d//9-49*dot(v,Bv)-49*dot(T,mv(C,T))
   if ry<0:continue
   counters[1]+=1
   if any(T>tuple(T[i]for i in g) for g in au):continue
   sub=sum(1<<i for i in idx if T[i]==-13); key=(wi,sub);counters[2]+=1
   a=[(T[i]+49)//18 for i in pay];sc=[(t-14)//9 for t in T];zc=[3+3*c for c in sc]
   alltar=targets+[6,17]+[7*q for q in v]+sc+zc+[7]*n+[abs(h[i][j])for i,j in E]+sum(([int(abs(h[i][j])==1)]*2 for i,j in E),[])

   # Orbit representative of 6 labelled positive sites under S6: choose for each F_i
   # its actual a_i-element subset. A light pair permits at most one common positive;
   # a heavy pair permits at most two. No requirement that the six resulting root masks differ.
   pm=set()
   for s,su,sw,ct,rx,sb,raw,bm in rows:
    if any(a[j]==2 for j in sw):continue
    yf=7*dot(T,ct)
    if (10*d//9-sb-yf)**2<=ry*rx:pm.add(bm)
   from itertools import combinations,permutations
   ix=sorted(idx,key=lambda i:(-a[i],sum(h[i][j]==2 for j in idx),i))
   val=[];pre=0
   for i in ix:
    pre|=1<<i;val.append(set(bm&pre for bm in pm))
   opts={k:[sum(1<<z for z in c)for c in combinations(range(6),k)]for k in (2,3)}
   if not hasattr(check,'rot'):
    check.rot=[[sum(1<<p[i]for i in range(6)if m>>i&1)for m in range(64)]for p in permutations(range(6))]
   def pack(step,masklist,rootm,grp):
    if step==n:return True
    i=ix[step]
    for u in opts[a[i]]:
     if any((old&u).bit_count()>h[i][ix[j]] for j,old in enumerate(masklist)):continue
     vals=[check.rot[o][u] for o in grp]
     if min(vals)<u:continue
     new=[b|(((u>>j)&1)<<i)for j,b in enumerate(rootm)]
     if any(x not in val[step]for x in new):continue
     if pack(step+1,masklist+[u],new,[o for o,p in zip(grp,vals)if p==u]):return True
    return False
   if not pack(0,[],[0]*6,list(range(720))):
    counters[3]+=1;continue
   en=[i for i in (-1,0,1) if key+(i,) in prices];assert en in [[-1],[0,1]],(key,en)
   for e in en:
    if e>=0:
     K=[(1,0,6)] if e==0 else [(1,0,4),(1,1,2)]
     K += [(-1,2,15-2*e),(-1,3,2+2*e),(0,0,37-e),(0,1,30+6*e),(0,2,9-5*e)]
     target=alltar+[nu for yy,kk,nu in K[1:]]+[0]*n+[12]*n+[18]*n;cert=prices[key+(e,)]
    else:
     K=[(y,0,0)for y in (1,-1,0)];target=alltar;cert=prices[key+(e,)]
    visited.add(key+(e,));counters[4+int(e>=0)]+=1
    pr=[0]*len(target)
    for i,w in cert:pr[i]=w
    margin=dot(pr,target);assert margin<0
    tested=0
    for s,su,sw,ct,rx,sb,raw,bm in rows:
     yf=7*dot(T,ct);az=any(a[j]==2 for j in sw);base=sum(pr[j]for j in raw)
     for ci,(y,k,num) in enumerate(K):
      if y==1 and az:continue
      for sig in (1,-1):
       if (sig<0 and not su)or (su and sig*y<0):continue
       if ((9*y+1)*d//9-yf-sig*sb)**2>ry*rx:continue
       val=base+int(y==1)*pr[rb]+int(y==-1)*pr[rb+1];off=rb+2;pos=int(y==1)
       val+=sum(y*sig*pr[off+i]+y*pr[off+n+i]+int(sig==1)*pr[off+3*n+i] for i in su)
       val+=sum(y*pr[off+2*n+i]for i in sw)
       off+=4*n
       if sig==1:
        val+=sum(pr[off+h]for h,(i,j)in enumerate(E)if i in su and j in su)
        val+=sum(pr[off+len(E)+2*h]for h,(i,j)in enumerate(E)if i in sw and j in su)
        val+=sum(pr[off+len(E)+2*h+1]for h,(i,j)in enumerate(E)if i in su and j in sw)
       if e>=0:
        off=len(alltar)
        if ci:val+=pr[off+ci-1]
        off+=len(K)-1
        val+=sum((k+4*pos)*sig*pr[off+i]+(k-2*pos)*pr[off+n+i]+3*pos*pr[off+2*n+i] for i in su)
        val+=sum(2*pos*pr[off+n+i]+(k+3*pos)*pr[off+2*n+i] for i in sw)
       assert val>=0,(key,e,bm,sw,y,k,sig,val);tested+=1
    counters[6]+=tested
 assert set(k for k in prices if k[0]==wi)==visited
 return counters
from pathlib import Path
def main():
 prices={}
 for f in sorted(Path(__file__).parent.glob('prices.b64.*')):
  for wi,sub,e,price in json.loads(zlib.decompress(base64.b64decode(f.read_text()))):
   assert type(price) is list and (wi,sub,e)not in prices
   prices[wi,sub,e]=price
 totals=[0]*7
 for wi,w in enumerate(WORDS):
  cs=check(wi,w,prices);totals=[a+b for a,b in zip(totals,cs)]
 print('eight-root inventory',totals);assert totals==[58,272,143,109,29,10,81207]
 print('PASS: any eight real payments include at least two type a=2, giving two further distinct actual 123 fields.')
if __name__=='__main__':main()
