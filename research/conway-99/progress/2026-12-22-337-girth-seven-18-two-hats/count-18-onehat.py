"""Integral uncolored supplement for the 18-site one-hat excess-five component."""
from collections import Counter
import runpy,sys,time
start=time.monotonic();gen=runpy.run_path(sys.argv[1])['gen'];C=Counter()
for N in gen(18,5,1):
 high=sum(1<<i for i,mask in enumerate(N) if mask.bit_count()>2)
 low=((1<<18)-1)^high
 a=(N[0]&high).bit_count();s=sum((mask&low).bit_count() for i,mask in enumerate(N) if (low>>i)&1)//2
 C[a,s]+=1
expected={(0,0):2304,(0,1):1296,(1,0):192,(1,1):464,(1,2):152,(1,3):8,(2,1):8,(2,2):92}
assert C==expected and sum(C.values())==4516 and max(a+s for a,s in C)==4
print('total',sum(C.values()),'counts',sorted(C.items()),'seconds',round(time.monotonic()-start,2))
