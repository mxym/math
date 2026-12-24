from itertools import product,combinations
import sys,os,json,zlib,base64,collections,math
def bits(m):
 while m:
  x=m&-m;yield x.bit_length()-1;m-=x
def mask(a):return sum(1<<i for i in a)
def derive(board):
 A,ds,al,dd,ww,typ,W=board;N=len(W);n0=len(typ);rt=list(range(n0,N));assert len(rt)==3
 fs=[[i for i,t in enumerate(typ)if t==s]for s in (1,-1)];ext=[i for i,t in enumerate(typ)if not t];pt=[mask(v)for v in fs]
 oo=list(range(N));rb=mask(rt)
 Y=(1<<N)-1;F=pt[0]|pt[1];rs=[];Mw=[];cw=[]
 Ps=[];Ns=[];hs=[];px=[];holds=[]
 # Binary primary memberships of all core sites; all five positives in core.
 for a in range(3):
  active=[i for i in range(3)if i!=a]
  for s in range(2):
   P=mask([rt[i]for i in active]+dd[a][s]);T=mask([rt[a]]+dd[a][1-s]+[ww[i][1-s]for i in active if ww[i]])
   h=tuple(((P>>i)&1)-((T>>i)&1)for i in oo);xp=tuple((P&w).bit_count()for w in W)
   hit=mask(i for i in oo if not(T>>i&1) and xp[i])
   hold=mask(i for i in oo if h[i]==0 and xp[i]==2)
   Ps.append(P);Ns.append(T);hs.append(h);px.append(xp);holds.append((hit,hold))
 # Exterior vertex real type: unmarked tip on one of the three wings (2 opposite source signs) or genuinely outside all three wings.
 for r,sg in [(-1,0)]+list(product(range(3),range(2))):
  nr=0 if r<0 else 1<<rt[r];nbits=0
  if r>=0:
   a,b=(r+1)%3,(r+2)%3
   # Positive W on wing contributes zero to c+, negative W contributes −1.
   # Both active sources opposite at an unmarked tip.
   nbits=(1<<(2*a+(1-sg)))|(1<<(2*b+sg))
  for ep in [-1]+list(product(fs[0],fs[1])):
   ef=0 if ep==-1 else mask(ep)
   base=nr|ef
   for dsb in range(1<<len(ext)):
    w=base|mask(x for j,x in enumerate(ext)if dsb>>j&1)
    if any((z&w).bit_count()>2-((w>>i)&1) for i,z in enumerate(W)):continue
    if r>=0 and any((w&mask(dd[a][1 if sg==0 else 0])).bit_count()!=1 for a in [(r+1)%3]):continue
    if r>=0 and (w&mask(dd[(r+2)%3][sg])).bit_count()!=1:continue
    if r>=0 and any(w&mask(dd[a][s])for a,s in [((r+1)%3,sg),((r+2)%3,1-sg)]):continue
    acceptable=True
    for k,(P,T)in enumerate(zip(Ps,Ns)):
     ng=(nbits>>k)&1;x=(w&P).bit_count();t=(w&T).bit_count();hit,hld=holds[k]
     if ng and (x!=2 or t) or not ng and(x>2 or t>x+2):acceptable=False;break
     if not ng and ((x and w&hld)or(x==2 and w&hit)):acceptable=False;break
    if not acceptable:continue
    Mw.append(w);cw.append(nbits)
 cols=len(Mw);rhs=[];rows=[]
 def add(x,v):
  rows.append(x);rhs.append(v)
 add([1]*cols,99-N)
 for i in oo:
  add([w>>i&1 for w in Mw],14-W[i].bit_count())
 for i,j in combinations(oo,2):
  add([((w>>i)&(w>>j)&1) for w in Mw],2-(W[i]>>j&1)-(W[i]&W[j]).bit_count())
 for k,(P,T,h,xp)in enumerate(zip(Ps,Ns,hs,px)):
  add([t>>k&1 for t in cw],16-T.bit_count())
  for i in oo:
   add([((w>>i)&(t>>k)&1)for w,t in zip(Mw,cw)],xp[i]+4*h[i]+2-(W[i]&T).bit_count())
 return rows,rhs

def check(lines):
 count=collections.Counter();rowsum=0;strats=collections.Counter();from hashlib import sha256
 h=sha256()
 for line in lines:
  h.update(line.strip()+b'\n');b=json.loads(line);M,r=derive(b);m=len(M[0]);assert all(len(v)==m for v in M)
  count[(tuple(b[0]),tuple(b[1]))]+=1;rowsum+=m
  if min(r)<0:strats['negative_rhs']+=1;continue
  zeros=[i for i,k in enumerate(r)if k==0]
  possible=[j for j in range(m) if not any(M[i][j] for i in zeros)]
  missing=[i for i,row in enumerate(M)if r[i]>0 and not any(row[j]for j in possible)]
  if missing:strats['lost_positive_row']+=1;continue
  print('unresolved ',sum(count.values())-1,flush=True);strats['unresolved']+=1
 print("counts",count,"strats",strats,"ext_masks",rowsum,"sha256",h.hexdigest(),flush=True)
 assert count=={((3,3,5),(1,1,0)):64,((3,3,5),(1,1,1)):160,((3,4,4),(0,1,1)):32,((3,4,4),(1,1,1)):8}
 assert strats=={'lost_positive_row':264}
 assert h.hexdigest()=='fd2d38eceedf7e8bbcdda256997f0b3bc42353b920c5aaaeb21e425f6fbea33a'
 print('PASS all 264 genuine Fano-root diagrams; every candidate has unfundable positive incidence')
 return count,strats
if __name__=='__main__':check(sys.stdin.buffer)
