"""Conway-99: exact signed marking inventory, Python standard library."""
from fractions import Fraction as F
from itertools import product,combinations
from math import lcm
import base64,zlib,json
from pathlib import Path
WORDS=["aaaaaaaaaaaaaabaaacccaacaccaacaaccaacaaaccaaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaaacaaca","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaacaacac","aaaaaaaaaaaaaccaacacaacaacaacaaacaaaccccaaaaa"]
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
 n=10; idx=range(n);E=[(i,j)for i in idx for j in range(i)]
 h0=[[7*(i==j) for j in idx]for i in idx]
 for k,(i,j)in enumerate(E):h0[i][j]=h0[j][i]={'a':1,'b':-1,'c':2,'d':-2}[word[k]]
 au0=auts(h0,[0]*n); counters=[0,0,0,0,0,0,0];visited=set()
 for missing in combinations(idx,2):
  if missing!=min(tuple(sorted(g[k]for k in missing))for g in au0):continue
  pay=[i for i in idx if i not in missing];npay=len(pay);sig=[1 if x>0 else -1 for x in h0[pay[0]]]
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
   raw=[0]+[1+i for i in su]+[11+i for i in sw]
   for b,(i,j) in enumerate(E):
    raw.extend(21+4*b+c for c,cond in enumerate((abs(s[i]*s[j]),z[i]*abs(s[j]),abs(s[i])*z[j],z[i]*z[j])) if cond)
   bmi=sum(1<<i for i,j in enumerate(pay)if s[j]);rows.append((s,su,sw,ct,rx,7*dot(s,Bv),raw,bmi))
  for ps in product([-13,5],repeat=8):
   for uts in product([-22,-4,14],repeat=2):
    D=dict(zip(pay,ps));D.update(zip(missing,uts));T=tuple(D[i]for i in idx)
    ry=196*d//9-49*dot(v,Bv)-49*dot(T,mv(C,T))
    if ry<0:continue
    counters[1]+=1
    if any(T>tuple(T[i]for i in g) for g in au):continue
    key=(wi,*missing,*T);kind,pr=prices[key];visited.add(key);counters[2]+=1
    if kind=="live":
     assert key==(4,0,8,-4,-13,5,5,5,-13,5,5,-4,5);continue
    a=[(T[i]+49)//18 for i in pay];sc=[(t-14)//9 for t in T];zc=[3+3*c for c in sc]
    tar=([6]+a+[h[pay[i]][pay[j]]for i,j in eper]) if kind=='p' else targets+[6,17]+[7*q for q in v]+sc+zc+[7]*n+[abs(h[i][j])for i,j in E]+sum(([int(abs(h[i][j])==1)]*2 for i,j in E),[])
    pc=[0]*len(tar)
    for j,ww in pr:pc[j]=ww
    assert dot(tar,pc)<0
    if kind=='p':assert min(pc[9:])>=0
    counters[3+(kind=='g')]+=1
    seen=set()
    for s,su,sw,ct,rx,sb,raw,bm in rows:
     yproj=7*dot(T,ct);az=any(j in sw and a[i]==2 for i,j in enumerate(pay))
     if kind=='p':
      if az or bm in seen:continue
      if not any(all(sign*s[i]>=0 for i in pay) and (10*d//9-sign*sb-yproj)**2<=ry*rx for sign in (1,-1)):continue
      seen.add(bm);counters[5]+=1
      vv=pc[0]+sum(pc[1+i]for i in range(8)if bm>>i&1)+sum(pc[9+t]for t,(i,j)in enumerate(eper)if (bm>>i&1)and(bm>>j&1))
      assert vv>=0,(key,bm,vv);continue
     rawval=sum(pc[j]for j in raw)
     for y in (1,-1,0):
      if y==1 and az:continue
      for sign in (1,-1):
       if (sign<0 and not su)or any(y*sign*s[i]<0 for i in pay):continue
       if ((9*y+1)*d//9-yproj-sign*sb)**2>ry*rx:continue
       counters[6]+=1;val=rawval+int(y==1)*pc[rb]+int(y==-1)*pc[rb+1]
       val+=sum(y*sign*s[i]*pc[rb+2+i]+y*pc[rb+12+i]+int(sign*s[i]>0)*pc[rb+32+i] for i in su)
       val+=sum(y*pc[rb+22+i] for i in sw)
       for t,(i,j)in enumerate(E):
        if sign*s[i]>0 and s[j]:val+=pc[rb+42+t]
        if i in sw and sign*s[j]>0:val+=pc[rb+87+2*t]
        if sign*s[i]>0 and j in sw:val+=pc[rb+88+2*t]
       assert val>=0,(key,s,y,sign,val)
 assert {key for key in prices if key[0]==wi}==visited
 return counters

P={tuple(k):p for k,p in json.loads(zlib.decompress(base64.b64decode(''.join(Path(__file__).with_name(f'prices.b64.{j}').read_text().strip()for j in range(3)))))}
for wi in (0,1,2,4):print(wi,check(wi,WORDS[wi],P),flush=True)
assert sum(p[0]=='live' for p in P.values())==1
print('PASS: eight marked roots among ten leave at most one spectrum orbit')
