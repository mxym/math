from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from gen import graph,ids
def model(a,p,q,root,c=2):
 if c==2:A=graph(a,p,q,root)
 else:
  assert c==0 and not a and not p and not q
  A=[2,1,8,4]+[0]*6
 K=len(A); total=K+5;HO,A1,A2,DD,O=range(K,K+5);sz=[1]*K+[10,8-c,8-c,16+c,47]
 signs=[(1,1)]*4+[(1,0)]*3+[(0,1)]*3+[(-1,-1)]*c+[(-1,-1),(-1,0),(0,-1),(0,0),(0,0)]
 swan=[s-t for s,t in signs]
 W=[0]*4+[-1]*6+[1]*c+[0,0,0,-1,0]
 cm=((1<<K)-1)^1023
 xl=(1<<4)-1;pm=112;nm=896
 kv=list(combinations(range(K),2))
 if any((A[u]&A[v]).bit_count()>2-int(A[u]>>v&1)for u,v in kv):return
 hand=list(combinations(range(total),2))
 pair=[(j,k)for j,k in combinations_with_replacement(range(total),2)if j!=k or j>=K]
 # count local type, edge handshakes, then SRG moment for each pair, and 2 marked centers per source
 rhs=sz+[0]*len(hand)+[2*sz[j]*(sz[k]-(j==k))for j,k in pair]+[2,2]
 if c==2:rhs+=[18] # sum choose(f-height,2) outside 018 support
 # Extra signatures for missing zero-cap negative-edge compatibility added later
 cols=[]; raw=[]
 def add(t,mask):
  x=mask&15;h=x.bit_count(); pp=(mask&pm).bit_count(); nn=(mask&nm).bit_count();cc=(mask&cm).bit_count()
  if t>=K:
   if any((A[u]&mask).bit_count()>2-int(mask>>u&1)for u in range(K)):return
   js=list(ids(mask))
   if any((A[j]&A[k]).bit_count()>=2-int(A[j]>>k&1) for j,k in combinations(js,2)):return
   if any((A[j]>>k&1) and any(sorted((signs[t][k0],signs[j][k0],signs[k][k0]))==[-1,-1,1] for k0 in (0,1)) for j,k in combinations(js,2)):return
  aa,bb=signs[t];p0=h+pp;p1=h+nn
  zc=[]
  for s,dg in ((aa,p0),(bb,p1)):
   if s==1 and dg!=int(t<4):return
   if s==0 and dg>2:return
   if s==-1 and not 2<=dg<=4:return
   zc.append(int((s==0 and dg==2)or(s==-1 and dg==4)))
  for b in ([5] if t<4 else range(5)):
   # neighbors in A1,A2 (negative in field1/2 only).
   l1=p0+4*aa+2-cc-b;l2=p1+4*bb+2-cc-b
   if min(l1,l2)<0:continue
   tot1=8 if t<4 else 8-2*h-2*b
   d=tot1-l1-l2-cc
   o=14-mask.bit_count()-b-l1-l2-d
   ext=[b,l1,l2,d,o]
   if min(ext)<0 or any(z>sz[K+j]-(t==K+j) for j,z in enumerate(ext)):continue
   if W[t] in(0,-1,1) and (pp+nn+d)!=(cc+4*W[t]+4):continue
   # opposite-orientation ordinary 018 outer degree can only be 0..3. Independence at supported sites.
   hf=pp+l2;hn=nn+l1;f=swan[t]
   if c==2:
    if f!=0 and (hf,hn)!=((0,4) if f==1 else(4,0)):continue
    if f==0 and (hf!=hn or hf>3):continue
   if t<4 and (h!=1 or l1!=2-cc or l2!=2-cc or d!=4+cc):continue
   if t==HO and (x not in (3,12)) and d<2:continue
   if (t==A1 and not l2)or(t==A2 and not l1):continue
   if t==DD:
    # If its mate at its unique X is not one of the named common negatives then the mate is in B2.
    has=any((mask>>k&1) and (A[k]&x)for k in range(10,K))
    if not has and b==0:continue
   if 10<=t<K and d==0:continue # its own mate is a D
   row=[(mask>>j)&1 for j in range(K)]+ext
   out=[(t,1)]; ix=total
   for j,k in hand:
    g=(row[k] if j==t else 0)-(row[j] if k==t else 0)
    if g:out.append((ix,g))
    ix+=1
   for j,k in pair:
    g=row[j]*(row[k]-(j==k))+(row[k] if t==j else 0)
    if g:out.append((ix,g))
    ix+=1
   for j,u in enumerate(zc):
    if u:out.append((ix+j,u))
   if c==2 and f==0 and hf>1:out.append((ix+2,hf*(hf-1)//2))
   raw.append((t,mask,row));cols.append(out)
 for i in range(K):
  add(i,A[i])
  if not raw or raw[-1][0]!=i:return
 # Include all ext station masks, no positive ambient station omitted.
 for t in range(K,total):
  h=2 if t==HO else 0 if t==O else 1
  for xs in combinations(range(4),h):
   m0=sum(1<<j for j in xs)
   for v in range(1<<(K-4)):add(t,m0|(v<<4))
 return cols,rhs,raw,sz
