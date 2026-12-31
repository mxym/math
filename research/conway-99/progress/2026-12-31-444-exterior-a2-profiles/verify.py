import ast,json,collections,itertools,os
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from stars import setup,stars
os.chdir(os.path.dirname(os.path.abspath(__file__)))
prices={ast.literal_eval(k):v for k,v in json.load(open('prices.json')).items()}
counts=[0,0,0,0];cases=[]
def key(x):return tuple(key(a) for a in x)if isinstance(x,list)else x
for k,q in itertools.product(range(0,13,2),range(8)):
 p=27-5*k//2-q
 if min(p,k-5-q,34-3*k+2*q)<0 or p>8:continue
 for r in range(max(0,2*p-8),p+1):
  case=k,q,r;cases.append(case)
  if case in ((10,1,0),(10,1,1)):continue
  cnt,_,B,*_=setup(k,q,r);nt=len(cnt);bn=sum(B)
  price={key(i):a for i,a in prices.get(case,[])}
  val=lambda *v:price.get(v,0)
  rhs=sum(s*val('n',i) for i,s in enumerate(cnt))
  rhs+=sum(2*cnt[i]*(cnt[j]-(i==j))*val('p',i,j)for i in range(nt) for j in range(i,nt) if B[i]==B[j])
  gap=-rhs;m=0
  for x,opts,bank in stars(k,q,r):
   if not opts:break
   pvs=sorted({a for _,a in opts})
   for half,items in enumerate([opts,((seq,pv)for pv in pvs for seq in bank[pv])]):
    for seq,pv in items:
     hits=[(i+(bn if half else 0),v)for i,v in enumerate(seq)if v]
     value=(1-2*half)*val('joint',x,pv)+(0 if half else val('n',x))
     for j,a in hits:
      if x!=j:value+=(1 if x<j else -1)*a*val('e',min(x,j),max(x,j))
      if x<=j and B[x]==B[j]:value+=a*val('p',x,j)
      for l,b in hits:
       if j<=l:value+=a*(b-(j==l))*val('p',j,l)
     gap+=99*min(0,value);m+=1
  else:
   assert gap>0 and case in prices
   counts[0]+=1;counts[1]+=m;counts[2]+=len(price)
   print(*case,'columns',m,'multipliers',len(price),'gap',gap);continue
  assert case not in prices;counts[3]+=1;print(*case,'empty neighborhood at class',x)
assert len(cases)==20 and len(prices)==10 and counts[0]==10 and counts[3]==8
print('PASS 20 atom types, 18 excluded, remaining (10,1,0/1). Totals',counts)
