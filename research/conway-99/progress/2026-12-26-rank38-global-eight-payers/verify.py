"""Conway-99: exact signed marking inventory, Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import lcm
import base64,zlib,json
WORDS=["aaaaaaaaaaaaaccaacacaaaccaaaccaaaaaa","aaaaaaaaaaaaaccaacacaaaccaaaccaaaccc","aaaaaaaaaaaaaccaacacaacacaacaccaacaa","aaaaaaaaaaaaaccaacacaacacaaccacaacac","aaaaaaaaaaaaaccaacacaccaaaaaccccaaac","aaaaaaaaaaaacacacaacacaacaccaaaccaaa","aaaaaaaaaaaacacacacaccccccaaaaaccaaa","aaaaaaaaacaaaacaaccaaacaaaccaacaacaa","aaaaaaaaacaacaaaaaaccccccaaaacaaaaca","aaaaaaaaacaacaaaaaaccccccaacacaaaaca","aaaaaaaaacaacaaacaaaaaaaaccccaaaaaac","aaaaaaaaacaacaaacaaccacccaaacaaaaacc","aaaaaaaaacaacaaacaaccacccaaacaaaccac","aaaaaaaaacaaccaaccacaccaaccacaacaaca","aaaaaaaaacacacaaccacacacaccaaaccaaaa","aaaaaaacacaccaacaacaccacacaaaaccaaaa","baaaaaaaaaaaaaaccaaacccaacaaccacaaaa","baaaaaaaaaccaaaccaacaccacaaacccaaaaa","bbabaadaaadaacadacaaadcaaaaacccccaaa"]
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
 n=9; idx=range(n);E=[(i,j)for i in idx for j in range(i)]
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

  for T in product([-13,5],repeat=9):
   ry=196*d//9-49*dot(v,Bv)-49*dot(T,mv(C,T))
   if ry<0:continue
   counters[1]+=1
   if any(T>tuple(T[i]for i in g) for g in au):continue
   key=(wi,*T);kind,price=prices[key];visited.add(key);counters[2]+=1
   a=[(T[i]+49)//18 for i in pay];sc=[(t-14)//9 for t in T];zc=[3+3*c for c in sc]
   alltar=targets+[6,17]+[7*q for q in v]+sc+zc+[7]*n+[abs(h[i][j])for i,j in E]+sum(([int(abs(h[i][j])==1)]*2 for i,j in E),[])
   if kind=='p':
    tar=[6]+a+[h[i][j]for i,j in E];pr=[0]*len(tar)
    for j,w in price:pr[j]=w
    assert dot(tar,pr)<0 and min(pr[10:])>=0
    seen=set()
    for s,su,sw,ct,rx,sb,raw,bm in rows:
     if bm in seen or any(a[j]==2 for j in sw):continue
     yf=7*dot(T,ct)
     if (10*d//9-sb-yf)**2>ry*rx:continue
     seen.add(bm);counters[5]+=1
     val=pr[0]+sum(pr[1+j] for j in su)+sum(pr[10+u] for u,(i,j)in enumerate(E) if i in su and j in su)
     assert val>=0
    counters[3]+=1;continue
   if kind=='live':
    assert key==(5,-13,5,5,5,-13,5,5,5,5);counters[0]+=1
   else:assert kind=='g';counters[4]+=1
   for e in ([0,1]if kind=='live' else [-1]):
    if e>=0:
     K=[(1,0,6)] if e==0 else [(1,0,4),(1,1,2)]
     K += [(-1,2,15-2*e),(-1,3,2+2*e),(0,0,37-e),(0,1,30+6*e),(0,2,9-5*e)]
     target=alltar+[nu for yy,kk,nu in K[1:]]+[0]*n+[12]*n+[18]*n;cert=EXTRA[e]
    else:
     K=[(y,0,0)for y in (1,-1,0)];target=alltar;cert=price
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
    if e>=0:
     print('final degree ledger',e,'columns',tested,'required price',margin)
     assert tested==[7750,8656][e] and margin==[-360,-2348046][e]
 assert set(k for k in prices if k[0]==wi)==visited
 return counters
EXTRA=[[[0,420],[1,60],[2,200],[3,200],[4,200],[6,200],[7,200],[9,200],[10,-80],[11,-80],[12,-80],[13,-80],[14,-80],[15,-80],[16,-80],[17,-80],[18,-80],[19,140],[20,-20],[21,140],[22,40],[23,140],[24,-20],[25,140],[26,40],[27,140],[28,-20],[29,-20],[30,40],[31,140],[32,-20],[33,140],[34,40],[35,140],[36,-20],[37,-20],[38,40],[39,140],[40,-20],[41,-20],[42,40],[43,240],[44,260],[45,260],[46,280],[47,120],[48,140],[50,40],[51,120],[52,140],[54,40],[55,120],[56,140],[58,40],[59,140],[60,-20],[61,140],[62,40],[63,140],[64,-20],[65,-20],[66,40],[67,140],[68,420],[69,420],[70,420],[71,140],[72,-20],[73,-20],[74,40],[75,120],[76,420],[77,420],[78,420],[79,140],[80,-20],[81,140],[82,40],[83,140],[84,420],[85,420],[86,420],[87,140],[88,-20],[89,-20],[90,40],[91,140],[92,-20],[93,-20],[94,40],[95,120],[96,420],[97,420],[98,420],[99,140],[100,-20],[101,-20],[102,40],[103,20],[104,420],[105,420],[106,420],[107,20],[108,-20],[109,20],[110,40],[111,20],[112,-20],[113,20],[114,40],[115,20],[116,420],[117,420],[118,420],[119,20],[121,40],[122,40],[123,20],[124,420],[125,420],[126,420],[127,20],[128,420],[129,420],[130,420],[131,140],[132,-20],[133,140],[134,40],[135,140],[136,-20],[137,-20],[138,40],[139,140],[140,-20],[141,-20],[142,40],[143,140],[144,420],[145,420],[146,420],[147,120],[148,420],[149,420],[150,420],[151,140],[152,-20],[153,-20],[154,40],[155,140],[156,-20],[157,-20],[158,40],[159,20],[160,20],[161,-20],[162,40],[163,-180],[164,420],[165,-300],[166,-420],[167,-420],[168,-420],[169,-250],[170,-420],[171,-420],[172,-140],[173,-420],[174,120],[175,-260],[176,-260],[177,-260],[178,130],[179,-260],[180,-260],[181,-120],[182,-260],[183,420],[184,-40],[185,-40],[186,-40],[187,420],[188,-40],[189,-40],[190,-40],[191,-40],[192,-60],[193,-280],[194,-280],[195,-280],[197,-280],[198,-280],[199,-80],[200,-280],[201,-140],[202,-140],[203,-100],[204,-140],[205,-100],[206,-100],[207,-240],[208,-120],[209,-120],[210,-120],[211,-140],[212,-100],[213,-100],[214,-100],[215,-120],[216,-140],[217,-100],[218,-100],[219,-100],[220,-120],[221,-100],[222,-20],[223,20],[224,20],[225,20],[226,-20],[227,20],[228,20],[229,-140],[230,-100],[231,-100],[232,-100],[233,-120],[234,-100],[235,-100],[236,20],[237,20],[238,-100],[239,20],[240,-100],[241,60],[242,60],[243,20],[244,-100],[245,60],[246,60],[247,60],[248,60],[249,-260],[250,-260],[251,-100],[253,-100],[255,-100],[257,20],[258,-100],[259,60],[260,60],[261,420],[262,420],[263,60],[264,60],[265,420],[266,420],[267,20],[268,-100],[269,420],[270,420],[271,60],[272,60],[273,60],[274,60],[275,420],[276,420],[277,60],[278,60],[279,420],[280,420],[281,60],[282,20],[283,60],[284,20],[285,420],[286,420],[289,420],[290,420],[291,420],[292,420],[293,20],[294,-100],[295,60],[296,60],[297,60],[298,60],[299,420],[300,420],[301,420],[302,420],[303,60],[304,60],[305,60],[306,60],[307,20],[308,60],[309,-280],[310,80],[311,-300],[312,-380],[313,-280],[314,10],[315,100],[316,100],[317,100],[319,100],[320,100],[321,30],[322,100],[323,-10],[324,-60],[325,-60],[326,-60],[328,-60],[329,-60],[330,10],[331,-60],[332,40],[333,40],[334,40],[335,40],[336,40],[337,40],[338,40],[339,40],[340,40]],[[0,1000008],[2,510417],[3,510417],[4,510417],[5,-145833],[6,510417],[7,510417],[8,510417],[9,510417],[10,-145833],[11,-145833],[12,-145833],[13,-145833],[14,-145833],[15,-145833],[16,-145833],[17,-145833],[18,-145833],[19,223958],[21,223958],[22,72917],[23,223958],[25,223958],[26,72917],[27,255208],[30,72917],[31,223958],[33,223958],[34,72917],[35,255208],[38,72917],[39,255208],[42,72917],[43,671875],[44,671875],[45,744792],[46,744792],[47,223958],[48,255208],[49,72917],[50,72917],[51,223958],[52,255208],[53,72917],[54,72917],[55,223958],[56,255208],[57,72917],[58,72917],[59,223958],[61,223958],[62,72917],[63,255208],[66,72917],[67,255208],[68,1000000],[69,1000000],[70,1000000],[71,255208],[74,72917],[75,223958],[76,1000000],[77,1000000],[78,1000000],[79,223958],[81,223958],[82,72917],[83,255208],[84,1000000],[85,1000000],[86,1000000],[87,255208],[90,72917],[91,255208],[94,72917],[95,223958],[96,1000000],[97,1000000],[98,1000000],[99,255208],[102,72917],[103,223958],[104,1000000],[105,1000000],[106,1000000],[107,255208],[110,72917],[111,255208],[114,72917],[115,255208],[116,1000000],[117,1000000],[118,1000000],[119,223958],[120,72917],[121,255208],[122,72917],[123,255208],[124,1000000],[125,1000000],[126,1000000],[127,255208],[128,1000000],[129,1000000],[130,1000000],[131,223958],[133,223958],[134,72917],[135,255208],[138,72917],[139,255208],[142,72917],[143,255208],[144,1000000],[145,1000000],[146,1000000],[147,223958],[148,1000000],[149,1000000],[150,1000000],[151,255208],[154,72917],[155,255208],[158,72917],[159,255208],[162,72917],[163,-270833],[164,427083],[165,-557292],[166,-968750],[167,-968750],[168,-968750],[169,-484375],[170,-968750],[171,-968750],[172,-968750],[173,-968750],[174,338542],[175,-1000000],[176,-1000000],[177,-1000000],[178,484375],[179,-1000000],[180,-1000000],[181,-1000000],[182,-1000000],[183,968750],[184,72917],[185,72917],[186,72917],[187,1000000],[188,72917],[189,72917],[190,72917],[191,72917],[193,-656250],[194,-656250],[195,-656250],[196,145833],[197,-656250],[198,-656250],[199,-656250],[200,-656250],[201,-223958],[202,-223958],[203,-182292],[204,-223958],[205,-182292],[206,-182292],[207,-671875],[208,-223958],[209,-223958],[210,-223958],[211,-223958],[212,-182292],[213,-182292],[214,-182292],[215,-223958],[216,-223958],[217,-182292],[218,-182292],[219,-182292],[220,-223958],[221,-182292],[222,-223958],[223,-182292],[224,-182292],[225,-182292],[226,-223958],[227,-182292],[228,-182292],[229,-223958],[230,-182292],[231,-182292],[232,-182292],[233,-223958],[234,-182292],[235,-182292],[236,-182292],[238,-151042],[240,-151042],[241,72917],[242,72917],[244,-151042],[245,72917],[246,72917],[247,72917],[248,72917],[249,-671875],[250,-744792],[251,-182292],[252,-72917],[253,-182292],[254,-72917],[255,-182292],[256,-72917],[258,-151042],[259,72917],[260,72917],[261,1000000],[262,1000000],[263,72917],[264,72917],[265,1000000],[266,1000000],[268,-151042],[269,1000000],[270,1000000],[271,72917],[272,72917],[273,72917],[274,72917],[275,1000000],[276,1000000],[277,72917],[278,72917],[279,1000000],[280,1000000],[281,72917],[282,72917],[283,72917],[284,72917],[285,1000000],[286,1000000],[287,-72917],[288,-182292],[289,1000000],[290,1000000],[291,1000000],[292,1000000],[294,-151042],[295,72917],[296,72917],[297,72917],[298,72917],[299,1000000],[300,1000000],[301,1000000],[302,1000000],[303,72917],[304,72917],[305,72917],[306,72917],[307,72917],[308,72917],[309,-291667],[310,-203125],[311,1000000],[312,-781250],[313,-927083],[314,-234375],[316,291667],[317,291667],[318,291667],[319,-36458],[320,291667],[321,291667],[322,291667],[323,291667],[325,-218750],[326,-218750],[327,-218750],[328,36458],[329,-218750],[330,-218750],[331,-218750],[332,-218750],[333,72917],[334,72917],[335,72917],[336,72917],[337,72917],[338,72917],[339,72917],[340,72917],[341,72917]]]

from pathlib import Path
P={}
for i in range(4):
 dat=Path(__file__).with_name(f'prices.b64.{i}').read_text().strip();P.update({tuple(k):v for k,v in json.loads(zlib.decompress(base64.b64decode(dat)))})
assert len(WORDS)==19 and all('b' not in w and 'd' not in w for w in WORDS[:16])
# The three remaining root-normalized words cannot all be switched positive, separately check every triangle.
for w in WORDS[16:]:
 h=[[1]*9 for _ in range(9)];pos=0
 for i in range(9):
  for j in range(i):h[i][j]=h[j][i]=1 if w[pos] in 'ac' else -1;pos+=1
 assert any(h[i][j]*h[j][k]*h[k][i]<0 for i in range(9)for j in range(i)for k in range(j))
rows=[]
for i in range(16):
 row=check(i,WORDS[i],P);rows.append(row);print('mother',i,row,flush=True)
assert list(map(sum,zip(*rows)))==[17,1319,475,269,205,88834,458222]
print('PASS Any nine co-paying ordinary Fanos impossible; universal per native 123 bound eight.')
