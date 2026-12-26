from pathlib import Path
from itertools import combinations as C
import sys,time,math,base64,gzip,json,hashlib
p=Path(__file__).resolve().parent;ns={};exec((p/"shapes.py").read_text(),ns);sh=list(ns["ixsh"]());bits=lambda x:[j for j in range(28)if x>>j&1];mm=lambda a:sum(1<<i for i in a)
def test(si,line,receipt):
 A=list(map(int,line.split()));assert len(A)==28
 sh0=sh[si];F=[];P=[];words=[]
 for s in range(2):
  z={v:i for i,v in enumerate(sh0[4*s:4*s+4])};tt=16 if s else 4
  for i in range(16):
   if i not in z:z[i]=tt;tt+=1
  f=mm(z.values());q=mm(z[i]for i in range(8));F.append(f);P.append(q);p1=bits(q);n1=bits(f^q)
  wr=[0]+[mm(pos+neg)for k in [1,2]for pos in C(p1,k)for neg in C(n1,k)if k<2 or (A[pos[0]]&A[pos[1]]&f).bit_count()<=1 and (A[neg[0]]&A[neg[1]]&f).bit_count()<=1]
  words.append([s for s in wr if all((A[j]&f&s).bit_count()<=2-(s>>j&1)for j in bits(f))])
 hP=(P[0]&~F[1])|((F[1]^P[1])&~F[0]); hs=F[0]^F[1];hp=[(a&hP).bit_count()-4*bool((hs^hP)>>i&1)for i,a in enumerate(A)];ep=sum(hp[i] for i in bits(hP))//2
 d=[[14-a.bit_count() if i==j else 2-(a>>j&1)-(a&b).bit_count() for j,b in enumerate(A)] for i,a in enumerate(A)]
 sat=[mm(j for j in range(28)if i!=j and dd[j]==0)for i,dd in enumerate(d)];hh=[[0 if f>>i&1 else (a&q).bit_count() for i,a in enumerate(A)]for f,q in zip(F,P)]
 wx=[(a|b) for a in words[0]for b in words[1] if not((a^b)&15)];ww=[]
 for w in wx:
  if any(sat[v]&w for v in bits(w))or any((w&a).bit_count()>2-(w>>i&1)for i,a in enumerate(A)):continue
  if any((q&w).bit_count()==2 and any(hh[s][v]==2 and not(f>>v&1)for v in bits(w))for s,(f,q)in enumerate(zip(F,P))):continue
  y=(w&hP).bit_count();assert y<=4
  if (y-1)*(y-2)//2>15-5*ep:continue
  ww.append(w)
 rr=[];cc=[];dd=[];rhs=[]
 def row(b,k,coeff=None):
  j=len(rhs);rhs.append(b)
  for i,fp in enumerate(ww):
   if fp&k!=k:continue
   xx=1 if coeff is None else coeff(i)
   if xx:rr.append(j);cc.append(i);dd.append(xx)
 row(71,0)
 for i,da in enumerate(d):
  for j in range(i,28):
   if da[j]:row(da[j],1<<i|1<<j)
 for sn,(f,q) in enumerate(zip(F,P)):
  a=[(w&q).bit_count()for w in ww];h0=[-1 if f>>i&1 else hh[sn][i]for i in range(28)]
  for k,n in [(0,11),(2,8)]:row(n-h0.count(k),0,lambda i:a[i]==k)
  for j in range(28):row(3*max(0,h0[j])-2-sum(int(h0[v]==0)-int(h0[v]==2)for v in bits(A[j])),1<<j,lambda i:1-a[i])
 hy=[(w&hP).bit_count()for w in ww];row(120-4*ep-sum(hp[j]for j in range(4)),0,lambda i:hy[i]);row(60-9*ep-sum(hp[j]*(hp[j]-1)//2 for j in range(4)),0,lambda i:hy[i]*(hy[i]-1)//2)
 for j in range(28):row(3*hp[j]-10-sum(int(not(hs>>v&1))-hp[v]for v in bits(A[j])),1<<j,lambda i:1-hy[i])

 # All 71 unseen sites have a genuine footprint on these 28 vertices; its integer multiplicity
 # is nonnegative. Verify a strict separating price on EVERY admissible original column.
 Y=[0]*len(rhs)
 assert len({i for i,v in receipt})==len(receipt)
 for i,v in receipt:assert type(i)==type(v)==int and 0<=i<len(Y) and v;Y[i]=v
 col=[0]*len(ww)
 for r,c,d in zip(rr,cc,dd):col[c]+=Y[r]*d
 val=sum(y*r for y,r in zip(Y,rhs));gap=71*min(col)-val
 assert gap>0
 return len(ww),gap
from itertools import permutations,product
def enum0(shape):
 key=sh[shape];maps=[]
 for sn in range(2):
  z={v:i for i,v in enumerate(key[4*sn:4+4*sn])};j=16 if sn else 4
  for v in range(16):
   if v not in z:z[v]=j;j+=1
  maps.append(z)
 A0=[0]*28;lists=[]
 for sn,z in enumerate(maps):
  for i in range(16):A0[z[i]]|=mm(z[j]for j in range(16) if ns['A'][i]>>j&1)
  lists.append([[z[v]for v in range(8*t,8*t+8)if z[v]>=4 and (ns['A'][v]&mm(key[4*sn:4*sn+4])).bit_count()==1]for t in (0,1)])
 assert all(len(d)==4 for s in lists for d in s)
 group=ns['autom'](key);C=set()
 def trans(a,perm):
  B=[0]*28
  for i,b in enumerate(a):B[perm[i]]=mm(perm[j]for j in bits(b))
  return tuple(B)
 for a,b in product(permutations(lists[1][0]),permutations(lists[1][1])):
  A=A0[:]
  for i,j in zip(lists[0][0]+lists[0][1],a+b):A[i]|=1<<j;A[j]|=1<<i
  assert all((A[i]&A[j]).bit_count()<=2-(A[i]>>j&1)for i,j in C2)
  C.add(min(trans(A,g)for g in group))
 return sorted(C)
C2=list(C(range(28),2))

def dual4():
 sol={}
 for name in ['duals-a.b64','duals-b.b64']:
  blob=base64.b64decode((p/name).read_bytes());d=json.loads(gzip.decompress(blob))
  assert not sol.keys()&d.keys();sol.update(d)
 A=enum0(3);assert len(A)==len(sol)==181;cols=[];gaps=[]
 for v in A:
  line=' '.join(map(str,v));id=hashlib.sha256(line.encode()).hexdigest();cc,gap=test(3,line,sol.pop(id));cols.append(cc);gaps.append(gap)
 assert not sol;print('PASS shape 4/18 e=0: 181/181 exact witnesses; columns',sum(cols),'minimum per-column stock margin',min(gaps))
if __name__=='__main__':dual4()
