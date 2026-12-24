from itertools import product
def chart(d,vals=(2,4)):
 V=list(product(range(7),repeat=d))
 Q=(lambda t:(t[0]*t[1]+t[2]**2+t[3]**2)%7) if d==4 else (lambda t:(t[0]**2+t[1]**2)%7)
 def dist(x,y):return Q([a-b for a,b in zip(x,y)])
 def edge(S,T):return dist(S[0],T[0])*S[1]*T[1]%7 in vals
 for a,b,c in product(vals,repeat=3):
  if a>b:continue
  x=V[0];y=next(y for y in V if dist(x,y)*a*b%7==c)
  W=[(z,h)for z,h in product(V,vals)if edge((x,a),(z,h))and edge((y,b),(z,h))]
  A=[sum(1<<j for j,v in enumerate(W)if edge(w,v))for w in W]
  best=0;cnt=0;cex={}
  def rec(cl,p):
   nonlocal best,cnt
   cnt+=1
   if len(cl)>best:best=len(cl);cex[best]=tuple(cl)
   P=p;ordr=[];bounds=[];b=0
   while P:
    b+=1;Qv=P
    while Qv:
     o=Qv&-Qv;v=o.bit_length()-1;Qv&=~(A[v]|o);P^=o;ordr.append(v);bounds.append(b)
   for v,b in zip(reversed(ordr),reversed(bounds)):
    if len(cl)+b<=best:return
    rec(cl+[v],p&A[v]);p^=1<<v
  rec([],(1<<len(A))-1)
  assert len(W) in (9,10) and best==3
  K=cex[best]
  assert all(A[v]>>w&1 for i,v in enumerate(K)for w in K[:i])
  print(a,b,c,len(W),best+3,cnt)

if __name__=='__main__':chart(2)
