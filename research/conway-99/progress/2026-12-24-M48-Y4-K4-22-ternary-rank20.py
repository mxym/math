"""Exact no-Fano ternary rank lower bound for every true Hoffman 22-set. Stdlib only."""
from itertools import product,combinations
from collections import Counter
import json,zlib,base64
v27=list(product(range(3),repeat=3))
dirs=sorted({min(v,tuple(-a%3 for a in v))for v in v27 if any(v)})
dot=lambda x,y:sum(a*b for a,b in zip(x,y))%3
maps=[]
for f in (lambda x,y,z:(y,x,z),lambda x,y,z:(y,z,x),lambda x,y,z:(-x%3,y,z),lambda x,y,z:((x+y)%3,y,z)):
 maps.append([v27.index(f(*v))for v in v27])
def F27(m0):
 tiny=[(0,0,0)];full=(1<<13)-1;hits=[]
 for s in range(1,full+1):
  t=s&-s;t0=t.bit_length()-1;w=tiny[s-t];tiny.append(tuple((a+b)%3 for a,b in zip(w,dirs[t0])))
 for v in v27:
  hits.append(tuple(sum(1<<i for i,y in enumerate(dirs)if dot(y,v)==k)for k in (0,1,2)))
 R=set()
 for low in combinations(range(13),3*m0-1):
  low=sum(1<<i for i in low);hi=full^low
  # Inversion integrality is equivalent to 2 sum_{positive}ell=sum_{high}ell in F3^3.
  s=hi
  while True:
   if all((2*a-b)%3==0 for a,b in zip(tiny[s],tiny[hi])):
    vals=[m0]
    for z,p,n in hits[1:]:
     vv=(low&z).bit_count()+(s&p).bit_count()+((hi^s)&n).bit_count()-2
     assert vv>=0 and vv%3==0;vals.append(vv//3)
    assert sum(vals)==22;R.add(tuple(vals))
   if not s:break
   s=(s-1)&hi
 total=len(R);assert total=={1:5616,2:11934,3:1404}[m0];out=[]
 while R:
  m=min(R);S=[m];R.remove(m);n=0
  while S:
   q=S.pop();n+=1
   for p in maps:
    w=tuple(q[i]for i in p)
    if w in R:R.remove(w);S.append(w)
  out.append((m,n))
 assert [n for _,n in out]=={1:[5616],2:[5616,5616,702],3:[1404]}[m0]
 return out
def quotient(m):
 vv=[v for v,k in zip(v27,m)for _ in range(k)]
 C=[p for p in combinations(range(22),4)if all(sum(vv[i][j]for i in p)%3==0 for j in range(3))]
 groups={v:[i for i,u in enumerate(vv)if u==v]for v in v27};P=[]
 for g in groups.values():
  for a,b in zip(g,g[1:]):
   t=list(range(22));t[a],t[b]=t[b],t[a];P.append(t)
 for a,b,c in product(v27,repeat=3):
  d=a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0])
  if d%3==0:continue
  im=[tuple((x*a[j]+y*b[j]+z*c[j])%3 for j in range(3))for x,y,z in v27]
  if any(m[v27.index(u)]!=m[k]for k,u in enumerate(im)):continue
  t=list(range(22))
  for v,u in zip(v27,im):
   for x,y in zip(groups[v],groups[u]):t[x]=y
  if t!=list(range(22)):P.append(t)
 def orbit(L):
  F=[];index={}
  for t in L:
   if t in index:continue
   i=len(F);S=[t];G=[];index[t]=i
   while S:
    a=S.pop();G.append(a)
    for p in P:
     u=tuple(sorted(p[j]for j in a))
     if u not in index:index[u]=i;S.append(u)
   F.append(G)
  assert sum(map(len,F))==len(L)
  return F,index
 PO,pi=orbit(list(combinations(range(22),2)))
 TO,ti=orbit(sorted({s for c in C for s in combinations(c,3)}));CO,_=orbit(C)
 h=len(PO);b=[2*len(t)for t in PO]+[len(t)for t in TO];U=list(map(len,CO));rows=[[0]*len(U)for _ in b]
 for j,V in enumerate(CO):
  for t in combinations(V[0],2):rows[pi[t]][j]+=1
  for t in combinations(V[0],3):rows[h+ti[t]][j]+=1
 return len(C),h,b,U,rows
def run():
 for m0 in (1,2,3):
  for i,(m,orbit_size)in enumerate(F27(m0)):
   key=str(m0)+','+str(i);n,h,b,U,A=quotient(m);split={'1,0':7,'2,1':1}.get(key)
   ds=json.loads(zlib.decompress(base64.b64decode(DATA[key])));gaps=[]
   assert set(ds)==({'2'}if split is None else {'0','1'})
   for k,price in sorted(ds.items()):
    bb=b.copy();a=A.copy()
    if k!='2':
     rr=[0]*len(U);rr[split]=1 if k=='0'else -1;a=a+[rr];bb.append(0 if k=='0'else -1)
    y=[0]*len(a)
    for t,v in price:assert 0<=t<len(y)and not y[t];y[t]=v
    assert max(y[h:])<=0
    gap=sum(v*w for v,w in zip(y,bb))-sum(u*max(0,sum(t*v for t,v in zip(col,y)))for col,u in zip(zip(*a),U))
    assert gap>0;gaps.append(gap)
   print('zero columns / orbit index / orbit size / allowed blocks / block orbits / strict integer margins:',m0,i,orbit_size,n,len(U),gaps,flush=True)
 print('No dimension-three local zero code. Thus rank_F3(B)>=20 for every real 22-set without Fano.')
DATA={"1,0":"eJxNlEsOIzEIRO+StVsy/mHmKlFOMpq7D1BFlE3sxoAxvMrfV3/9eb+lyfy0927mv9qe/LL8kt5WLO5yYx1taKyTXrJro3C89W3tWWEZnZYx2jyxTuQYqw48xxixOWUxuEzcPoX2ufCNSufBYjxdvWWa5e5xsEbbaZ8ZtVa6r6p4HbjtnvbtUXnpZn276tubBgYcf1EkPAL78fw91s3z8rv0M2bWukIHInTy5brQX63ilDlUecBcGo8Nw0XVt1Lege8azMVr70bcPZjxrWZZR2KTbI6hR+buOSTjODvfKn2wVOl+xcFu04lFSr9fJ0P9IpGg564YEoIgTlFa9gxqRv982ksCSI+5GcNYtisGskaSisY3LwvIHgWyE8ziW4Kb08EtiuConFZWdZvoJaYZNKTl6xzXJ/EZMaTeQSzK+eE0yk5Qn7zbUU2XyQvnBINO7nMN7ALtw8FNbRrdiB7A9YdnrDXjVSU50bjOmcbJLpdDw2WsfSHPjgblN4a2B3vsuJ/CHQam2MrVfrDv4P6ZEpvxFcCDPpzSzKkRHdx7lNlDFNkIV0UatJN079yCNjyZQR15jYsDULo6snZlhS6OZRBFtsU1kQW6KDJ1iAHiWKR/8wkuB2609HQBpQsEUFnniQkkYFkYxcL32uINLhzIiqW5fkCeXdRi9SeQktrgVIhPqKt2RWhfCAyVgeYe2C0todGtoBc+PuT1uCRLV9PL+Pz7D2EnXjA=","2,0":"eJw1UtmNQzEI7CXfRDLm3laiVLLa3pfr/Rhs8DAM/L7u6+fzQdAvfC68MQ3Bu24MN08BylMB68lA8nSorMhkTosnnSgHYR4uYCUgwe07DywKYCGiPj8N3pPh+eLlxL7cAq3CN0HbJjcrS9DFboLeU45sIME60eFWlRuTSGfihNDXxKkCtOSIp1kS6CzdsHXz5MuHEq2q8aIxLmNOvMJl2gAPLksDsG4fnPRKO056DRQjlpzJFxyR5LbEknAtosjjaPMX60mJ77cYvnpWU8WRQWuWxUCpp6U8PFU2rtOQGmAVVH8AErEaszPTMpwKVoDVodH8NN6ArNVR0qw3xnyvNdJamtPEvfrsJbqPQzNh51kbX4auo6jv0vniBBS9eBoO7HDc+RU0/YRMv5G6N91IxXptYyeCZ6XHg431/fsHAPi2Mw==","2,1":"eJxNlFtyWCEMQ/eSbzODsXl1K5msJNO9V5JJ2y9zLyBs+cD3R//49fnZbfUv+3RrF2HYcIQw3whZX9N8IixrkYjbmmaP+WC8+C4NaDFAKzUIzEjB09rmWp+WisvGYNzmXYNjIQ2oaWZ0a4cqA3JDg2EzGCGmtWPbpdg4OFDZXwuuiG6HGQe2ulMtBlOhSoQtxbTgnkBZSbWAytbg2uBMohzuTaowhoVivoQSxWjhssVjE87IkdntcmIydSYy41U102jhnLbkLA/Xjl3aE0lMbYUPyT+r2+CWBS2dslCKIppEyZXmWjjfGQui1FzH9HnNqbg71mlAJRa6obS5ZIelYtpUnBaKu47ax1Kdv/X/oDeTCsdflkf+coAC9WMWQmep4IO6VMa5Vfnt+n/9/b/DNp26UfsvTHYecScHzOKu6tzdpoZdaC4BCK/EW3cTeMlOBGr8sg8vyNucolwk00H1nuSK85bnf9CXMA9B3tYpyIvkXncCkKs+H69hgF3uAvX5Q/ot0pvM8/3uD1Bv6hhZ9/MQr8F4VQ/Y8FgXH0B9F+CeBbg/wOsblSwN4FbMwlqKoNqjIBaJOaxK/rni+ZjN+Uwhzf2HZvF/XlJ5qzfAu7gB30GxibRHYb4L8raz8EZPCu+Cl1gLocXrXVjLNtB8vWg+D2YfUTQX3pRYhXWlQ7BXgV3uEWy1eb9nDFxXTQC7NoPkc4rkJueAsh4mkrwKZCF04l1yAH16AV3vBIiuif2XbD06IPuuItsf2qrsjofOjfcaAGnZB6DrAd11NoHOx7Muk3fQ1h/ZehSnihchvDouL//h/vsP7khaow==","2,2":"eJwljVEOwCAIQ+/id0ksqHO7ivEky+4+kB9eWkp5i5ZnrQptG4voPhUSwiChGoSOflYDYo6ZYM0ImRnaCdFPZrDjlI50r1R3/qhRsb8frLAerA==","3,0":"eJw1j0sOxCAMQ+/StZFwQvnMVaqeZDR3HyelGx4Y7JjvYcfnuio4b1xEWYKBJviDhmLBUxQ6qHXq0MQF1jDKmQGynkFHSTbkM24zO1IeSPVNoWIi1eqmoSQV8wgnLNlRPDh0EYE2M8kWsnGVHH2cYPzE93yP+WH0/r5QwgjOZyTVYZcx5u7+/QE2x0J4"}
if __name__=='__main__':run()
