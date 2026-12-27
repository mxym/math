"""Integer-only replay: fixed eight-site signed-square caps."""
import base64,itertools,json,zlib
from itertools import product,combinations
CUT=json.loads(zlib.decompress(base64.b64decode('eNrF0MENgCAQRNGG1kSWAbUWYv9tyMo/Gj2YKAl5F4YdaK0liz3V3ZoPkrDgitsw9+MeOmYUFqy4WAq4JnONiIu4iOuM92W35X4r46OMvxsuhoeaGfZQwi7+46v37wc5VYL/')))
FORM=[[( -160,53,(13,13,13,13))],[(-146,53,(15,13,13,15))],[(-52,37,(15,13,15,13)),(-132,53,(15,15,15,15))]]
QB=[(7864,840,455,460),(5532,840,455,330),(640,168,91,40)]
LOW=[[0,1,2,4],[0,2,3,5],[1,3,4,5]]
dot=lambda a,b:sum(x*y for x,y in zip(a,b,strict=True))
def form(e):
 A=[[0]*8 for _ in range(8)]
 def edge(i,j):A[i][j]=A[j][i]=1
 for i,j in product(range(2),repeat=2):
  c=4+2*i+j
  for x,y in [(i,2+j),(i,c),(2+j,c)]:edge(x,y)
 for x,y in [(4,7),(5,6)][:e]:edge(x,y)
 pp=list(combinations(range(8),2));rem=[2-A[i][j]-dot(A[i],A[j])for i,j in pp];assert min(rem)>=0
 b0=[91,*[14-sum(a)for a in A],*rem];rs=[]
 for r in product(range(2),repeat=8):
  if any(dot(r,a)>2-v for a,v in zip(A,r)):continue
  if any(r[i]*r[j]>m for (i,j),m in zip(pp,rem)):continue
  rs.append((r,[1,*r,*[r[i]*r[j]for i,j in pp]]))
 def b(n,s):
  y=(n,n,-n,-n,*s)
  return b0+[-11*n-sum(y),*[-4*v-2*n-dot(row,y)for v,row in zip(y,A)]]
 return rs,b
def check(e):
 rs,b=form(e)
 for (den,sp),(f,a,u)in zip(CUT[e],FORM[e],strict=True):
  assert den==1
  w=[0]*46
  for i,v in sp:w[i]=v
  # Every integer is covered: z^2 - h1*z - h0 is convex, with
  # minimizer at floor(h1/2) or the next integer.
  for r,row in rs:
   h0=dot(row,w[:37]);h1=w[37]+dot(r,w[38:])
   assert min(z*z-h1*z-h0 for z in [h1//2,h1//2+1])>=0
  assert dot(w,b(0,(0,)*4))==f and dot(w,b(1,(0,)*4))==f+a
  for j in range(4):
   assert dot(w,b(0,tuple(int(i==j)for i in range(4))))==f+u[j]
 print('exterior',e,'masks',len(rs),'all integer z; exact cuts',FORM[e])
 baseRows=0;passed=[0]*3
 for n in (5,6,7,8):
  t=LOW[e][n-5]; best7=-100;best8r5=-100
  for s in product(range(-n,n+1),repeat=4):
   r=sum(max(-v,0)for v in s)
   if r>t:continue
   if n==8 and (max(s)>0 or sum(v<0 for v in s)<3):continue
   cap=sum(x*x for x in s);sigma=sum(s);A,B,C,D=QB[e]
   L=min((A*n*n-B*n*sigma-C*sigma*sigma)//D,*[21*n*n-cap-f-a*n-dot(s,u)for f,a,u in FORM[e]])
   base=20*n*(n-1);L-=L%2
   if r<t:baseRows+=1;assert L<base,(e,n,s,L)
   if n==7 and r==t:best7=max(best7,L);assert L<=base+2+2*e,(e,n,s,L)
   if e==2 and n==8 and max(s)<0 and r==5:best8r5=max(best8r5,L);assert L<base+4,(e,s,L)
  if n==7: print('minimum-mass seven, rounded upper',e,best7);assert best7==840+2+2*e
  if n==8 and e==2:print('rank38 residual e2 mass5',best8r5);assert best8r5<=1122
 print('thresholds',e,LOW[e],'labelled subthreshold tests',baseRows)
if __name__=='__main__':
 for e in range(3):check(e)
 # Check the rank-38 end-point Gram statements and the derived ledger.
 def rank(a):
  a=[list(row)for row in a];h=0
  for j in range(len(a[0])):
   i=next((i for i in range(h,len(a))if a[i][j]%7),None)
   if i is None:continue
   a[h],a[i]=a[i],a[h];v=pow(a[h][j]%7,-1,7);a[h]=[x*v%7 for x in a[h]]
   for i in range(len(a)):
    if i!=h:
     c=a[i][j]%7;a[i]=[(x-c*y)%7 for x,y in zip(a[i],a[h])]
   h+=1
  return h
 G=lambda n:[[2 if i==j else 3 for j in range(n)]for i in range(n)]
 assert rank(G(7))==7 and rank(G(6))==6
 a=G(7);a[0][1]=a[1][0]=2;assert a[0]==a[1] and rank(a)==6
 for e in range(3):
  a=LOW[e][:];a[3]+=(e==2)
  for rho,kappa in product(range(33),range(5)):
   if kappa>rho:continue
   K=4+sum(rho>=r for r in a[:3])+int(rho>=a[3] and kappa==4)
   assert K<=5+rho
 assert 30058-7*4158==952 and 30058-5*4158==9268
 print('PASS')