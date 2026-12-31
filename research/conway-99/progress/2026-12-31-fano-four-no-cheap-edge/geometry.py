from collections import defaultdict,Counter
import struct,itertools
alive=set(int(l.split()[0]) for l in open('ffarm32.live'))
arms=defaultdict(dict)
for i,(k,z,*v) in enumerate(struct.iter_unpack('<34Q',open('ffarm32.raw','rb').read())):
 if i in alive:
  marks=tuple(x&((1<<24)-1) for x in v[26:])
  arms[k,z].setdefault(marks,[]).append(i)
for k,line in enumerate(open('fn6ff.boards')):
 t,*g=map(int,line.split());a=[sorted(arms[k,z]) for z in range(4)]
 print(k,t,len(a[2])*len(a[3]),len(a[0])*len(a[1]),*g)
 for z in (2,0):
  for v,w in itertools.product(a[z],a[z+1]):
   print(1,*(v+w))
