from itertools import combinations_with_replacement,combinations,product
from collections import Counter
from functools import cache
from math import comb
import json,zlib,base64
REG=range(-1,4)
def configs():
 L=set()
 for a in combinations_with_replacement(REG,12):
  if sum(a)==0 and a.count(3)<=1:L.add(tuple(a.count(i) for i in REG))
 for ty,rs in enumerate(((0,0)+(1,)*9,(-1,)+(1,)*10,(-2,2)+(1,)*9)):
  for us in sorted({tuple(a+b for a,b in zip(x,y))for x in L for y in L}):
   if us[-1]+(ty==2)>1:continue
   norm=2+sum(i**2 for i in rs)+sum(n*i*i for i,n in zip(REG,us))
   if norm<29 or (ty==2 and norm<31) or (us[-1] and norm<43):continue
   yield ty,rs,us,norm
def program(rs,us,norm):
 cats=[('A',0,2),('C',1,2)]+[('U',i,us[i+1])for i in REG if us[i+1]]+[('R',i,rs.count(i))for i in sorted(set(rs))]+[('O',0,60)]
 n=len(cats); J=n-1; o=n-1; sizes=[x[2] for x in cats];typ=[x[0]for x in cats];val=[x[1]for x in cats]
 IU=[i for i in range(J)if typ[i]=='U'];IR=[i for i in range(J)if typ[i]=='R'];pairs=list(combinations(range(J),2));F=[];rhs=[];ou=[]
 @cache
 def counts(indices,sz,hi):
  if not indices:return ((),) if sz==0 else ()
  a,*rest=indices
  return tuple((k,)+r for k in range(min(sz,hi[0])+1) for r in counts(tuple(rest),sz-k,hi[1:]))
 for a,((t,j,xx)) in enumerate(cats):
  hi=[x-(a==i) for i,x in enumerate(sizes)]
  if t=='A': dcvals=[2]; da=0
  elif t=='C':dcvals=[0];da=2
  elif t=='U':dcvals=[0,1];da=1
  else:dcvals=[0,1];da=0
  na0=len(F)
  for dc in dcvals:
   du=12 if t=='A' else 2 if t=='C' else 3-2*dc if t=='U' else 4-2*dc
   dr0=[0] if t=='A' else range(min(sum(hi[i] for i in IR),14-du-da-dc)+1)
   for uv,dr in product(counts(tuple(IU),du,tuple(hi[i] for i in IU)),dr0):
    usum=sum(q*val[i] for q,i in zip(uv,IU))
    for rv in counts(tuple(IR),dr,tuple(hi[i]for i in IR)):
     if usum+sum(q*val[i]for q,i in zip(rv,IR))+dc!=2-4*j:continue
     q=[0]*n;q[0]=da;q[1]=dc
     for i,z in zip(IU,uv):q[i]=z
     for i,z in zip(IR,rv):q[i]=z
     q[o]=14-sum(q)
     if q[o]>hi[o] or q[o]<0:continue
     # Direct common-neighbor restriction between the center and each anchor
     # and its two compulsory exterior common witnesses used already as counts.
     rows=[int(a==i)for i in range(n)]+q[:J]+[int(a==i)*q[k]-int(a==k)*q[i]for i,k in pairs]+[q[i]*(q[i]-1)+int(a==i)*q[i]for i in range(J)]+[q[i]*q[k]+int(a==i)*q[k]for i,k in pairs]
     # 2(e-100)=sum_R d_R-4*sum_R dc when ell=2.
     ee=(dr-4*dc) if t=='R' else 0
     ex=max(0,dr-4-dc) if t=='U' else max(0,dr-3-2*dc) if t=='R' else 0
     ub=[-ee,ee,2*ex-3*ee,ex*(t=='U')-ee]
     F.append(rows+ub)
  if len(F)==na0:return None
 rhs=sizes+[14*x for x in sizes[:J]]+[0]*len(pairs)+[2*x*(x-1)for x in sizes[:J]]+[2*sizes[i]*sizes[k]for i,k in pairs]
 return F,rhs+[-20,42,-60,-20],len(rhs)

PROOFS='eJzFVW2O3SAMvBBI+AvwWZ72Bqv+6/07NjTJ282+rVRVVVAEhPhjZmwej7dyM1o5nypdcsLDYkk0z2/UmpWhcuyQMe/ppFHEqbSbpw7Fz6PjJZpORAqpWRHSInMW67pO2gg/fDpli7mQl9pz3T0tkJ4OXuQTjzsXhB6/Tdt7XSNw09MKNfr90SIy6fe5wH+YqSsOGrNo2jptV3akqgHPXlNZKdH0XGGWniv18WUaa1TuvADXGWcZhABGOMsZjw0cC9/Gy9wv88/88IjvLCPoBa6XTOmYsVkeysBn2qy5qjQj1TCbsrho4z6dNZQPH/Fr9UIXx3eJXCKnyD8R/5hNcnMvwe8i+vfjx8/399cbX+ztAR0ApjET9t4vwuXmK33zmbBEcZD6MzbUwdqUrCYOTudEGYA+HpAniW9jqWuRE8Yap8lnTpJy2WivkgKFVQ36UdSuoENwpyJbCeyHFbjSFiL0FPMhsvEdMZCtRWNaTaEOXjVDQ2B+lhui8biEuLxcYNi1piVLz7SMZjtppODZ76IzVdswIqXUmXVABoz6zqT/Tyk9S+TV6k9F9wClH1sDz6B00cwtUPCjtpV28/XWnySmHi9boAoH4ymdvqCdcwEoU7MpghrC/YIGmq6oz92kUyVbOYjNo+LVR7FkY52eHfGwwZpBGNqi9K2lSQNx7iOayroyrGenQVG0aFcOwYPE0C2xRWXAIq2kwHXsNNxmFBqlFjqKCtnpIx3MLpfgZ45GG1dUYGIrV+y5tSG3p5MzzsURvm6j8PPnll2edo/GxZt377qHeNerxkXLGrUYtjxLE19R+clPoJOOOX+E0DFC78vM3/XJt1+qO9WU'
def run():
 C=list(configs());P=json.loads(zlib.decompress(base64.b64decode(PROOFS)));assert len(C)==len(P)==189
 ct=Counter();left=[];cols=0
 for (ty,rs,us,n),y in zip(C,P):
  Q=program(rs,us,n)
  if Q is None:
   assert y==[];ct['empty']+=1;continue
  F,rhs,m=Q
  if y is None:
   if ty==2 and n==33:
    assert n+23+2*(-14-2)==24; ct['024']+=1; continue
   left.append((ty,us,n));continue
  assert len(y)==len(rhs) and all(isinstance(k,int) for k in y)
  assert all(i<=0 for i in y[m:])
  assert sum(i*j for i,j in zip(y,rhs))>0 and all(sum(i*j for i,j in zip(y,col))<=0 for col in F)
  ct['strict']+=1;cols+=len(F)
 assert ct=={'empty':173,'strict':8,'024':1}
 assert left==[(ty,(k,24-2*k,k,0,0),13+2*k if ty==1 else 19+2*k) for ty,ls in ((1,[8,9,10]),(2,[6,8,9,10]))for k in ls]
 print('PASS: 189 actual-value histograms before local rows;',dict(ct),'strict price columns',cols,'remaining',len(left))
 print(left)
if __name__=='__main__':run()
