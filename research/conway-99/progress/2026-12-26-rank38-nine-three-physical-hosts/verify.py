"""Exact nine ordinary Fano lines, square-star test. Standard library."""
from itertools import product
import itertools,base64,zlib,json
from fractions import Fraction as F
from math import lcm
W=["aaaaaaaaaaaaaccaacacaaaccaaaccaaaaaa","aaaaaaaaaaaaaccaacacaaaccaaaccaaaccc","aaaaaaaaaaaaaccaacacaacacaacaccaacaa","aaaaaaaaaaaaaccaacacaacacaaccacaacac","aaaaaaaaaaaaaccaacacaccaaaaaccccaaac","aaaaaaaaaaaacacacaacacaacaccaaaccaaa","aaaaaaaaaaaacacacacaccccccaaaaaccaaa","aaaaaaaaacaaaacaaccaaacaaaccaacaacaa","aaaaaaaaacaacaaaaaaccccccaaaacaaaaca","aaaaaaaaacaacaaaaaaccccccaacacaaaaca","aaaaaaaaacaacaaacaaaaaaaaccccaaaaaac","aaaaaaaaacaacaaacaaccacccaaacaaaaacc","aaaaaaaaacaacaaacaaccacccaaacaaaccac","aaaaaaaaacaaccaaccacaccaaccacaacaaca","aaaaaaaaacacacaaccacacacaccaaaccaaaa","aaaaaaacacaccaacaacaccacacaaaaccaaaa","baaaaaaaaaaaaaaccaaacccaacaaccacaaaa","baaaaaaaaaccaaaccaacaccacaaacccaaaaa"]
ff=[{(i+j)%7 for j in (0,1,2,4)}for i in range(7)]
Sq=[(tuple(p),tuple(sorted(ff[p[0]]&ff[p[1]])))for p in itertools.combinations(range(7),2)]
sqm=[tuple(sum(1<<i for i in s)for s in q)for q in Sq];edge=[(1<<i,1<<j)for i in range(7)for j in ff[i]]
def chart(h,i):
 n=len(h);heavy=[j for j in range(n)if abs(h[i][j])==2];outputs=set()
 def rec(squares):
  k=len(squares)
  if k==len(heavy):
   def side(sh):
    return tuple(sorted(sum(1<<j for j,sq in enumerate(squares)if sq[sh]>>x&1)for x in range(7)))
   outputs.add((side(0),side(1)));return
  y=heavy[k]
  for sq in (sqm if k else sqm[:1]):
   if sq in squares:continue
   good=True
   for j,old in zip(heavy,squares):
    overlap=[sq[0]&old[0],sq[1]&old[1]]
    if h[i][j]*h[i][y]*h[j][y]<0 and any(overlap):good=False;break
    if h[i][j]*h[i][y]*h[j][y]>0 and abs(h[j][y])==1 and not all(overlap):good=False;break
   if good:rec(squares+[sq])
 rec([])
 # classify the anti-triple at one common ACTUAL edge: deduce from shore profiles that
 # common-membership of 3 mutual-light heavy neighbors on each side realizes their one common edge in all. 
 outputs={v for v in outputs if not any(all(abs(h[p][q])==1 for p,q in itertools.combinations((heavy[a],heavy[b],heavy[c]),2)) and all(any(x&mask==mask for x in v[s])for s in [0,1]) for a,b,c in itertools.combinations(range(len(heavy)),3)for mask in [(1<<a)|(1<<b)|(1<<c)])}
 return heavy,sorted(outputs)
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


ARCH=[[-82,"eNpNVtkRXDEIa+jtjDl81ZJJ/20EMKB8WYv9sGAR5s+f8RHT3+8Pfbps4e+n11b5fsTDgH4/sWXab7ev73fZ1l37p8D91A/SsBP+m6gAF5ACWmAWWAV2gVPgfuIrj1wpV/5WrPKtYK5pn7mu3N/fI8gnN9KhjHdAqEIQzh3JVfOE0VzHwcqNnevJA/fbnh1NjpocNTkq0pksNVlqstRiqZ1QvYXmaER5bCbVmVRnUp2zDqz+pv+r2b5n+15JeSXllZSXpKOlfXQ2auereK/2vdr3bt47ve+kvZP2Ttq7Xe9M8c4U70zxvnnRaaen/7jDjYz2CJCJPpnok4k+lg0NkOVwshxulsOtFN92evvvu52MW4m+Sfgm4ZuEbxE2PvURDQJkQOmjCuMEXIDJmkbSJkre5IKjh+CaBBC+adXHu8ApL02bQZtBm+Gbm3Zpj0p8VOoj3jhf3EuBVBIkobJwASmgdaZ8lwqpZEilQ5Jmr2CvYK9gr81ekRhF0hVJV8SgFYNWDLNimLim1EklTyp90vSWdwJVGLPCmBWGy/OZSp5U+qQSKC38tdAomUhzG/wX+JtMC9kdOqPljrJthOCKvCuQK3vEGwHF0cGVB+4vsm6ikfgImqGL9F7Qa6UwlMJQCkMpPGYfXTBuwOhCgboLMcErwSvkwKYCiteN6cAIB1ACd82zVXgh3M/4nvG9FfXvBCsRGHG/dFSCqARerbzj0WWv5GdCITMeF0Ylcz8ojBeF8aQw3hSecLDgdv1nhdt4A8YOCK4oMMY7wKgmtj5fyPuvxHPsDF7ara5IA7C172ey6yWCPv3ticvjsT9++UPmcL6Dpw/edm0VmR6tscekw2jsjM7OUaZvf5ZHFClfhHg7REGVCqpUrJ//tgQq7oJ2Lla61vID7ZwfrG5zz8aoN5T0/yMoWvHOnvvOnB5U7PstkRexHr/ikqjuGagSJFbcNza5tC9MjXxg00AdiHX439yBZo2IpoAfP9vGCIXkQAEiiOa/cUuQMhNGTFBisohBVFwU9EylNJHdCNdYz59vWsMlLhSlQHbHjmBCJ+MZkTHv+PsZF4yIB+qRUM9LrqvnxERoXf9EhiaCgaBkdgH4ZPb+9dnxzBKDWOuPahdr/fZox6w5cuaWhZR5949zLs809RUY0CTEmV9b0kb8/9CmePefEQqGNHHBphHBbARjKn59THa+MrKRNFd2GnGPjW1pxNwmeEYEk5scXOSPS36FkE6nLR6ciOjgpoNqu13Upvk4d7kGdbvk1dfttLneb5SA6f2tdgFH0ZjWX3Hddq+jG5ea/mkH4Jrfe5jTFr+G+OPP13i3HvJLAmQQf/8B0pkMDA=="],[-32,"eNpFlWty7TAIgzfUO2OQ8WMtZ7r/bdw26Ev/HCUpCCyE+/mMr/j++sTzm8+vvv79QjWs59vul9NwG2IYw+jMmMZldHY4PZyfzk/np+vPBjeg87xOk89uaJqzuv/qoLoPLMduFzoudFzopNFxxw0flzxu/Oqhu93Q3Q1d6r4ioMJAhpE8IMhAkVE8oM1AnIE6A+Y/fbtyxDH2MQMBAwUjKZ3QpnPSOfLA9Q6NFNGt6JYRhOhW0Ipu5zt0siZZk6zp2h5WFBG1/MEH9BijkGA5Y4UxjTJOYxlNuEy4aHPBuDnupvFN49gj8ENcBLYTktEmg0xMna+r/+xMMMomyibKJsomyibKpiCc7Ammz0nMJKYoURAWwUUwquaCcNHqop9F+iIdeXLzhXXK09PIY3XQLU/5A2znzaWZ25PN66vnIhZSX8guvV3YLmy3jaUxjD6Phq8SNlBsoBicxnbIMVodhcm41hTJA2w/N9x+cDl084fDgzv78YAeLL/7DGJB5cWUrKrYTLGZkhzCId67EftIPg3ukUyLeTRhY2PFxmq6ORZW02z4TPhMRXMFHc5TcW+bDScKJwoDCgMKA8qLLS+2vNjCmMKYYqXFSmvDtttL2ibbJsPC2pDgZW3YtvU65uj/Ed//AaQxogE="]]
def run(wi):
 n=9;ii=range(n);E=[(i,j)for i in ii for j in range(i)];word=W[wi]
 h=[[7 if i==j else 0 for j in ii]for i in ii]
 for (i,j),v in zip(E,word):h[i][j]=h[j][i]={'a':1,'b':-1,'c':2,'d':-2}[v]
 cc=[chart(h,i)for i in ii]
 if any(not P for _,P in cc):return 'empty star'
 if wi not in (15,16):return 'unresolved'
 B=inv([[2*x for x in r]for r in h]);C=inv([[35 if i==j else -1 if abs(h[i][j])==1 else -10 for j in ii]for i in ii])
 d=lcm(9,*(x.denominator for z in B for x in z),*(126*x.denominator for z in C for x in z))
 B=[[int(x*d)for x in z]for z in B];C=[[int(x*d/126)for x in z]for z in C]
 rc=[(i,j,k)for i,j in E if abs(h[i][j])==1 for k in ii if abs(h[i][k])==abs(h[j][k])==2 and h[i][k]*h[j][k]*h[i][j]>0]
 rootrhs=[99]+[14]*n+[15]*n+sum(([2*abs(h[i][j])]+[2 if abs(h[i][j])==1 else 0]*3 for i,j in E),[])+[7]*n+sum(([abs(h[i][j]),int(abs(h[i][j])==1),int(abs(h[i][j])==1)]for i,j in E),[])
 target=rootrhs[:];offsets=[]
 for ns,P in cc:
  offsets.append(len(target));target.extend([1]+[0]*(2*(1<<len(ns))))
 expected,Z=ARCH[wi-15];pr=[0]*len(target)
 for j,v in json.loads(zlib.decompress(base64.b64decode(Z))):pr[j]=v
 assert dot(pr,target)==expected<0
 fees=[]
 for u in itertools.product(range(3),repeat=n):
  su=[i for i in ii if u[i]==1];sw=[i for i in ii if u[i]==2]
  if any(abs(h[i][j])==2 and ((u[i]==2 and u[j]) or (u[j]==2 and u[i])) for i,j in E):continue
  if any(u[i]==u[j]==1 and u[k]!=1 for i,j,k in rc):continue
  v=[(1 if h[su[0]][i]>0 else -1)if i in su else 0 for i in ii];b=[int(i in sw)for i in ii]
  if any(v[i]*v[j]*h[i][j]<0 for i,j in E):continue
  f=[abs(y)for y in v];t=[-4+9*x+18*y for x,y in zip(f,b)]
  if dot(v,mv(B,v))+dot(t,mv(C,t))>4*d//9:continue
  base=[1]+f+b+sum(([f[i]*f[j],b[i]*f[j],f[i]*b[j],b[i]*b[j]]for i,j in E),[])
  for sig in ((1,-1) if su else (1,)):
   p=[int(sig*x>0)for x in v]
   row=base+p+sum(([p[i]*f[j],b[i]*p[j],p[i]*b[j]]for i,j in E),[]);price=dot(pr,row)
   for k in su:
    ns,_=cc[k];bm=sum(1<<a for a,q in enumerate(ns)if f[q])
    price+=pr[offsets[k]+1+(0 if p[k]else(1<<len(ns)))+bm]
   assert price>=0;fees.append(price)
 nprice=0
 for i,(ns,P) in enumerate(cc):
  for qs in P:
   cs=pr[offsets[i]]-sum(pr[offsets[i]+1+sh*(1<<len(ns))+bm]for sh in range(2) for bm in qs[sh])
   assert cs>=0;nprice+=1
 print('strict host',wi,'actual station and profile columns',len(fees),nprice,'margin',expected);return 'price'
res=[run(i)for i in range(len(W))]
assert res.count('empty star')==13 and res.count('price')==2 and [i for i,q in enumerate(res)if q=='unresolved']==[0,2,7]
print('PASS 18 -> 3 necessary host graphs (not a realization).')
