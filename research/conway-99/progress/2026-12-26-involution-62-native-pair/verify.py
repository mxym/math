from math import comb
from collections import Counter
def T(n,s):
 if n==0:return 0 if not s else 100000
 d,j=divmod(s,n);return n*comb(d,2)+j*d
def wedges(n):
 out=[]
 for ap in [0,1]:
  for ell in range(3-ap):
   h=2-ap-ell;r=n-26-h
   eb=(56+4*h if ap==0 else 49+2*h)
   for ji in range(h*r+1):
    for jo in range(ell*r+1):
     if ji+jo>r:continue
     b=2*r-ji-jo
     for v in range(comb(r,2)+1):
      if T(r,2*v)+2*T(12,b)+T(h,ji)+T(ell,jo)>2*comb(r,2)-v:continue
      out.append((eb+2*b+ji+v,ap,ell,ji,jo,v))
 return out

R=wedges(37)
maxima=[max(item[0]for item in R if item[1:3]==(a,l))for a in [0,1]for l in range(3-a)]
assert maxima==[116,119,122,110,115]
print('native 37-site edge caps',maxima)
from math import comb
from collections import Counter
def extcase(N,rank=14):
 n=99-N;em=n*(27+n)//18;rows=[];H=Counter()
 for c in range(N//2+1):
  F=N-2*c
  for a in range(min(28,c)+1):
   xx=28*N-27*c-9*a;maxcost=2*rank*63*xx-2*xx*xx
   if xx>rank*63 or maxcost<0:continue
   for e in range(min(em,122)+1):
    max_t=(maxcost//rank-2*n*N-45*(14*n-2*e))//81
    if max_t<0:continue
    for t in range(0,min(max_t,14*F,14*n-2*e)+1,2):
     for ef in range(min(F*(F-1)//2,(14*F-t)//2)+1):
      fc=(14*F-t-2*ef)//2
      for b in range((c-a)//2+1):
       cs=2*c-a-fc-4*b
       if cs<0 or cs>(max_t-t)//2:continue
       # bounds on how many fixed-neighbor incidences can be placed on each swap.
       if fc>a+2*(c-a-2*b):continue
       # trace fixed pair common capacity (very loose negative)
       if F*(F-1)-ef>2*(c-a-2*b)+ef*max(0,F-2)+t*max(0,F-1)//2:continue
       rows.append((c,a,e,F,t,ef,b,cs))
 print(N,len(rows),Counter((c,a)for c,a,*_ in rows))
 return rows

def more(N):
 R=extcase(N);n=99-N;keep=[]
 for c,a,e,F,t,ef,b,cs in R:
  x=28*N-27*c-9*a
  dp2=2*n*N+45*(14*n-2*e)+81*t+162*cs;gap2=14*(126*x-dp2)-2*x*x
  # if the actual fixed minimum is <=avg, test all possibilities.
  def ok(g,D2):
   return (14*(126*g-D2)-2*x*g)**2<=2*13*g**2*gap2
  if F:
   good=[d for d in range(15)if ok(28,2*(n+63*d))]
   if not good or not min(good)*F<=t<=max(good)*F:continue
  keep.append((c,a,e,F,t,ef,b,cs))
 print('remaining',N,len(keep),Counter((c,a)for c,a,*_ in keep));print(keep[:35],flush=True);return keep


R=more(62)
assert R==[(30,28,122,2,2,1,1,16),(30,28,122,2,4,0,1,16)]
for c,a,e,F,t,ef,b,cs in R:
 X=28*62-27*c-9*a
 D=2*37*62+45*(14*37-2*e)+81*t+162*cs
 gap=2*(X-63)**2-13*(126*X-D-2*63**2)
 assert gap in (1560,3666)
 print('strict',t,ef,gap//2)
