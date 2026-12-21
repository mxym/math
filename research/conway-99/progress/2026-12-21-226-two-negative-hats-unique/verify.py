import itertools as I, base64, zlib, json
from collections import Counter
def charts(a,d,ret=False):
 # groups (P,H,M,B, A00 A01 A10 A11, D00 D01 D10 D11)
 S=[2,2,4,20]+[12-a,a,a,8-a]+[41-d,d,d,10-d]
 def comp(n,bounds):
  if n<0:return
  if len(bounds)==1:
   if n<=bounds[0]:yield (n,)
  else:
   for i in range(min(n,bounds[0])+1):
    for xx in comp(n-i,bounds[1:]):yield(i,)+xx
 profiles=[];G=12
 for g,s in enumerate(S):
  if not s:continue
  if g==0:
   for am in comp(10,S[4:8]):
    if am[1]+am[3]==4 and am[2]+am[3]==4:profiles.append((g,(0,2,2,0)+am+(0,0,0,0)))
   continue
  if g==1:profiles.append((g,(2,0,2,10,0,0,0,0,0,0,0,0)));continue
  if g==2:profiles.append((g,(1,1,0,1,1,0,0,0,10,0,0,0)));continue
  if g>=4 and g!=4 and g!=8:ks=[0]
  else:ks=range(3 if g<8 else 5)
  for k in ks:
   if g==3:npq,nh,bb,aa,dd=0,1,3-k,2-k,8+k
   elif g<8:npq,nh,bb,aa,dd=1,0,2-k,3-k,8+k
   else:npq,nh,bb,aa,dd=0,0,4-k,4-k,6+k
   if g==8 and d==9 and not k:continue
   if g>=8 and d==9 and k>2:continue
   for am in comp(aa,[v-int(g==4+i)for i,v in enumerate(S[4:8])]):
    def li(q):
     ia=g>=4 and g<8 and ((g-4)&q)
     iz=g>=8 and ((g-8)&q)
     ax=am[q]+am[3]
     if ia:return 0 if ax==1 else -1
     if iz:return 0 if ax==0 else -1
     return (5 if g in range(4,8)else 3 if g==3 else 4)-k-ax
    l1,l2=li(1),li(2)
    if min(l1,l2)<0:continue
    for common in range(min(l1,l2,S[11]-int(g==11))+1):
     lm=(dd-l1-l2+common,l1-common,l2-common,common)
     if min(lm)<0 or any(lm[i]>S[8+i]-int(g==8+i)for i in range(4)):continue
     profiles.append((g,(npq,nh,k,bb)+am+lm))
 # class-row counts, reciprocal degrees, second moments
 rows={};rhs=[]
 def reg(k,v):rows[k]=len(rhs);rhs.append(v)
 for i in range(G):reg(('n',i),S[i])
 for i,j in I.combinations(range(G),2):reg(('e',i,j),0)
 for i,j in I.combinations_with_replacement(range(G),2):
  reg(('s',i,j),2*S[i]*S[j]+12*S[i]*(i==j))
 return profiles,rows,rhs
CERT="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"
duals=json.loads(zlib.decompress(base64.b64decode(CERT)))
assert set(duals)=={f'{a},{d}' for a in range(9)for d in range(10)if a+d>=11 and (a,d)!=(6,7)}
ncolumns=0
for tag, pairs in duals.items():
 a,d=map(int,tag.split(','))
 profiles,row,rhs=charts(a,d)
 inv={i:k for k,i in row.items()};q={inv[i]:v for i,v in pairs}
 target=sum(rhs[row[k]]*v for k,v in q.items())
 assert target>0
 for g,p in profiles:
  z=q.get(('n',g),0)
  for k,v in q.items():
   if k[0]=='n':continue
   mode,i,j=k
   z+=v*((g==i)*p[j]-(g==j)*p[i] if mode=='e' else p[i]*p[j]+(g==i)*p[j])
  assert z<=0,(tag,g,p,z)
 ncolumns+=len(profiles)
print('PASS:',len(duals),'exact exclusions,',ncolumns,'integer colored stars; only exchange (6,7) not excluded.')
