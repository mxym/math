from fractions import Fraction as F
from math import ceil,floor,comb
def choose2(n):return n*(n-1)//2
def cap(d):
 if d<0:return -1
 return max((choose2(a)+choose2(min(a,d-2*a)))//2 for a in range(d//2+1))
def minmax(N,f,U,D=0):
 d1=F(3264557,105693)+F(2107009,105693)*(692-N)+F(584187,10066)*(2-2*f)+F(186929,2157)*(U-323)+F(1858,719)*D
 neg=-F(794288,105693)+F(1035008,105693)*(692-N)+F(288591,10066)*(2-2*f)+F(92983,2157)*(U-323)+F(881,719)*D
 return ceil(d1/2),floor(-neg)
def urange(n,f):
 lo=ceil(F(174014,539)+F(339,539)*(691-n)+F(349,1078)*(2-2*f))
 hi=floor(F(1471401221,4556167)-F(1035008,4556167)*(691-n)-F(865773,1301762)*(2-2*f))
 return range(lo,hi+1)
end=[694,692,690,688,685,682,680,679,676];t0=[702,700,698,696,694,691,689,687,684];h0=[775,773,770,768,766,763,761,759,757]
assert cap(12)==7 and cap(7)==1
bad=[];rows=[]
for f,n0 in enumerate(end):
 for n in range(n0,min(t0[f],h0[f])):
  Us=list(urange(n,f));good=[]
  for u in Us:
   need,dq=minmax(n,f,u)
   if dq<0 or need>cap(dq):bad.append((f,n,u,need,dq))
   else:good.append(u)
  if good:rows.append((f,n,good));break
print('rejected integer triples before or on first surviving shelf, (F,N,U,B6 floor,d+Q cap):',bad)
print('first nonexcluded N per F and remaining U:',rows)


assert bad==[(0,694,322,11,12),(1,692,323,16,7),(2,690,324,21,2),(5,682,326,13,9),(6,680,327,19,4),(7,679,328,14,8)]
assert [x[1]for x in rows]==[695,693,690,688,685,683,681,679,676]
