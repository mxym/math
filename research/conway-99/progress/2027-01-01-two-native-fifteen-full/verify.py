from math import comb
def beta(w,n):
 q,r=divmod(w,n);return n*q*q+(2*q+1)*r
def census(mode):
 U,A,AA,P,n=63,112,224,105,15; det=U*AA-A*A
 out=[]
 for s in (0,3): # nonfull implies s multiple 3, old bound s<=4
  if mode=='one' and n*2-s>28:continue
  d=6*n+beta(2*n-s,14) if mode=='one' else 12*n-3*s
  K=10*n+s;W=225;X=2*n*8+2*s;Y=3*(n*8-s)
  def pr(M,X,M1,X1):return AA*M*M1-A*(X*M1+M*X1)+U*X*X1
  for h in range(23):
   for b in range(4,1+P-h):
    kk=14*n+2*(P+b+3*h)-d;ww=15*n+6*P-2*b+4*h;kw=6*P-2*b-2*h
    rr=det*kk-pr(K,X,K,X);ss=det*ww-pr(W,Y,W,Y);tt=det*kw-pr(K,X,W,Y)
    if min(rr,ss)<0 or rr*ss<tt*tt:continue
    ok=True
    for u,v in ((1,2),(1,1),(1,3),(2,3),(2,5),(3,4),(3,5),(3,7),(1,0),(0,1)):
     m=u*K+v*W;t=u*X+v*Y;en=u*u*kk+2*u*v*kw+v*v*ww
     g=(t*U-m*A)//det
     for j in range(g-1,g+3):
      if en-2*j*t+j*j*AA<beta(m-j*A,U):ok=False
    if ok:out.append((s,h,b))
 return out
one,two=census('one'),census('two')
assert one==[(3,22,4)]
assert two==[(0,21,14),(0,21,15)]+[(0,22,b)for b in range(11,17)]
assert all(h+b<30 for _,h,b in one) and all(h+b<40 for _,h,b in two)
print('PASS one deficient',one,'both deficient',two,'all below the distinct-pair bills.')
