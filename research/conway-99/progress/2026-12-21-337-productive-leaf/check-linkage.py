import json
from verify import typelist
exclude=set(map(int,json.load(open("certificates.json"))))
tight=[]
for i,paths in enumerate(typelist()):
 if i in exclude:continue
 n=[0,0,0]; e=[0,0,0]; j=lmax=d=0
 for path in paths:
  for a,col in enumerate(path):
   deg=(a>0)+(a<len(path)-1)
   (e if col==0 else n)[deg]+=1
   d+=int(col==0 and deg==2 and len(path)==4)
  for a,(c,f) in enumerate(zip(path,path[1:])):
   if {c,f}!={1,2}:continue
   j+=int(len(path)==2)
   lmax+=int(len(path)==3 and 0 in path)
 for l in range(min(lmax,1)+1):
  E=n[1]+e[1]+e[2]+max(0,n[0]+e[0]-j-l)-2*d
  assert 2*E-l+d>=11
  if 2*E-l+d==11:tight.append((i,l,d))
print(tight)
