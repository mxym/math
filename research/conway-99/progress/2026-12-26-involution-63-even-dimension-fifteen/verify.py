from math import comb
from collections import Counter
def extcase(N,rank=14):
 n=99-N;em=n*(27+n)//18;rows=[];H=Counter()
 for c in range(N//2+1):
  F=N-2*c
  for a in range(min(28,c)+1):
   xx=28*N-27*c-9*a;maxcost=2*rank*63*xx-2*xx*xx
   if xx>rank*63 or maxcost<0:continue
   for e in range(em+1):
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

def check():
 rows=extcase(63);assert len(rows)==34
 n=36;k=14;left=[]
 for c,a,e,F,t,ef,b,cs in rows:
  X=28*63-27*c-9*a;L2=2*n*63+45*(14*n-2*e)+81*t+162*cs
  gap2=14*(126*X-L2)-2*X*X
  def ok(d):
   g=28;d2=2*(n+63*d)
   return (14*(126*g-d2)-2*X*g)**2<=2*13*g*g*gap2
  if F:
   d=[v for v in range(15) if ok(v)]
   if not d or t<min(d)*F or t>max(d)*F:continue
  left.append((e,t,ef));assert (c,a,F,b,cs)==(30,28,3,1,10)
  assert L2%2==0;s2=63*X-L2//2
  if ef==3:
   assert t==0 and (X-126)**2>12*(s2-2*63**2)
  elif ef==2:
   assert t==2;Y=X-63;s=s2-63**2
   if Y*Y<=13*s:
    assert (13*(63*28-n)-Y*28)**2>12*28**2*(13*s-Y*Y)
  else:assert (ef,t)==(1,4)
 assert left==[(124,0,3),(125,0,3),(125,2,2),(126,0,3),(126,2,2),(126,4,1)]
 print('terminal (e,t_F,e_F)',left)
 print('PASS: any involution on exactly 63 graph sites spans at least 15 even native directions')
if __name__=='__main__':check()
