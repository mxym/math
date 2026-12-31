from math import comb
from collections import Counter
# columns of a homogeneous integer moment system: target feature vectors are the nonnegative span of these physical count columns. Includes moment slacks.
def beta(k,n):
 if not n:return 0 if not k else 10**5
 a,b=divmod(k,n);return n*a*(a-1)//2+a*b
bp={0:{0},1:{0},2:{0,1},3:set(range(4)),4:set(range(7)),5:{0,2,3,4,5,6,7,8,9},6:set(range(3,11)),7:{6,7,8,9,12,13},8:{9,10,12,16},9:{12,20},10:{15}}
def columns():
 cols=[]
 def emit(q):
  cols.append({str(k):v for k,v in q.items() if v})
 for s in (10,11,12):
  for j in range(8):
   for l in range(max(0,2*j-7),j+1):
    for n in range((max(bp)if s==10 else 5)+1):
     if j>4 and n:continue
     for b in bp[n] if s==10 else [0]:
      g=comb(n,2)-b
      cb=beta(max(0,4-j)*n,14-4*j+2*l)
      for c in range(cb,g+1):
       if n and 20*n+2*(s-10-j)*n*n+8*b-8*c<(2*s-2*j)*(n%2):continue
       # A pin with any adjacently repeated private site has j<=3 by complementary grade.
       if c and j>3:continue
       for nat in ([False,True] if n==2 and g else [False]):
        d=Counter({(s,'L0'):1,(s,'L1'):j,(s,'L2'):comb(j,2),(s,'cap'):l,(s,'load'):n})
        if b and j!=2:d['d3flip',min(j,4-j)]+=b if j<2 else -b
        for ee,x in enumerate((g-c,c)):
         if not x:continue
         jk=4-j-ee;assert jk>=0
         if s==10:d['mix',ee,nat,j]+=x;d['boxB',ee,nat]+=x
         if s==12:d['mix',ee,nat,jk]-=x
         if s==11:
          if j!=jk:d['ortho',ee,nat,min(j,jk)]+=x if j<jk else -x
          d['box2O',ee,nat]+=x
        emit(d)
  emit({(s,'cap'):1}) # safe even if exact for the two edgeless cases.
 # unknown e per unoriented 024, bounded by second moment; use physical slack on just 024.
 emit({(12,'L1'):4,(12,'L2'):9,(12,'cap'):-4})
 for nat in (False,True):
  for ee in (0,1):
   # If no split a shell of additional 123/Fano bank contributes no charge; use exact source cap with slack.
   os=[(0,0),(0,0),(0,1),(0,3),(0,4),(0,6),(3,7),(6,6)]
   for n in range(8):
    oset=[0,comb(n,2)]if nat else sorted(set(os[n]))
    for o in oset:
     emit({('bank',ee,nat):1,('boxB',ee,nat):-(comb(n,2)-o),('box2O',ee,nat):-2*o})
 return cols
