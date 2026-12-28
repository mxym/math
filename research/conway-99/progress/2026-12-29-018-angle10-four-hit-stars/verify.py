from pathlib import Path
from collections import Counter
from hashlib import sha256
def stats(path):
 s=[set() for _ in range(243)]; counts=Counter()
 for line in open(path):
  i,h,S,T,*v=map(int,line.split()); assert len(v)==20 and S^T==65535 and 0<=i<243 and 0<=h<9
  s[i].add(h);counts[i,h]+=1
 return s,counts
def digest(path):return sha256(Path(path).read_bytes()).hexdigest()
p,c=stats('blocks.txt');b,d=stats('possible.txt')
status=[tuple(map(int,z.split())) for z in open('counts.txt')]; assert len(status)==1944 and len({(i,h)for i,h,n in status})==1944 and {i for i,h,n in status}==set(range(243)) and all(c[i,h]==n for i,h,n in status)
assert sum(c.values())==200456 and sum(d.values())==59346
assert digest('blocks.txt')=='0c9a125792e0e633a27ac4663ba1ed4aa4a5f93c2366eed7daf896cca6d18235'
assert all(v<=q for v,q in zip(b,p))
hist=dict(sorted(Counter(map(len,b)).items()));assert hist=={0:191,1:43,2:6,3:1,4:2}
print('PASS 243 exterior decks; 1944 half cells; 200456 possible repeated supports -> 59346 after exact four-hit stars.')
print('Deck counts by number of possible repeated e11 halves:',hist)
print('Maximum 8+4=12 for e11. No unit026: a10<=13D.')
