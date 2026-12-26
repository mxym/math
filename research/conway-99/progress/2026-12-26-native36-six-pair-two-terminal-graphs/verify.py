from pathlib import Path
import sys
raw=(Path(sys.argv[1])/'verify.py').read_text();s=raw.split('for n,k in EXPECTED:whole(n,k)')[0];s=s.replace("assert [len(Q)]+a==EXPECTED[n,k],(n,k,len(Q),a)","print('actualcases',dict(ct))")
s=s.replace("if walkcut(n,k,e,t,m,c):ct[high,'walk']+=1","if walkcut(n,k,e,t,m,c):\n     ct[high,'walk']+=1;GO[high].append([e,t,m,c,r])")
GO={12:[],13:[],14:[]};exec(s);whole(36,6)
def mixed36(rows,ep,ell):
 c=2-ep;h=c-ell;r=10-h;eb=56+4*h if ep==0 else 49+2*h;tb=10+2*h if ep==0 else 12+h
 def T(n,s):
  if n==0:return 0 if s==0 else 10**6
  q,j=divmod(s,n);return n*q*(q-1)//2+j*q
 ret={}
 for e,t,m,cy,odd in rows:
  if t<tb:continue
  ok=[]
  for ji in range(r*h+1):
   for jo in range(r*ell+1):
    if ji+jo>2*r:continue
    b=2*r-ji-jo;f=2*b+ji;v=e-eb-f
    if v<0 or 2*v>r*(r-1):continue
    if T(r,2*v)+2*T(12,b)+T(h,ji)>r*(r-1)-2*v+3*(t-tb):continue
    ok.append([ji,jo,v,b])
  if ok:ret[tuple((e,t,m,cy,odd))]=ok
 return ret

assert [len(GO[i])for i in (12,13,14)]==[94,28,0]
for a,ell in [(0,0),(1,0),(0,1),(1,1),(0,2)]:
 live=mixed36(GO[14-ell],a,ell);print('physical36',a,ell,len(live),sorted({(e,t)for e,t,m,c,r in live}))
 if ell!=2:assert not live
 else:
  assert a==0 and len(live)==94 and {(e,t)for e,t,m,c,r in live}=={(112,10),(113,11)}
  for (e,t,m,c,r),rows in live.items():assert rows==[[0,0,e-96,20]]
print('PASS: complete 36-site native-difference container, two possible edge/triangle pairs')
