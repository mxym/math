from itertools import product,combinations
import json,base64,zlib
from collections import defaultdict
from time import time
# 17 coordinate profiles: (f,g,h); all five physical fields f,g,h,f-g,f-h are unit.
V=[x for x in product([-1,0,1],repeat=3) if abs(x[0]-x[1])<=1 and abs(x[0]-x[2])<=1 and any(x)]+[(0,0,0)]
assert len(V)==17
def rho(x):
 f,g,h=x;return(f,g,h,f-g,f-h)
R=[rho(x) for x in V]
def make(t):
 a,b,x,y,p,m,c,n=t
 D={(1,1,1):x,(1,1,0):a-x,(1,0,1):b-x,(1,0,0):9-a-b+x,(-1,-1,-1):y,(-1,-1,0):9-a-y,(-1,0,-1):9-b-y,(-1,0,0):a+b-9+y,(0,1,1):p,(0,-1,-1):m,(0,1,-1):c,(0,-1,1):n,(0,1,0):9-a-p-c,(0,-1,0):a-m-n,(0,0,1):9-b-p-n,(0,0,-1):b-m-c,(0,0,0):63+p+m+c+n}
 return tuple(D[v] for v in V)
def canon(sizes):
 out=[]
 for neg,sw,cm in product((-1,1),(0,1),(0,1)):
  d={}
  for (f,g,h),k in zip(V,sizes):
   if sw:g,h=h,g
   if cm:g,h=f-g,f-h
   d[neg*f,neg*g,neg*h]=k
  out.append(tuple(d[x] for x in V))
 return min(out)
def catalog(delta):
 cf=defaultdict(list)
 for a,b in product([4,5],repeat=2):
  for x,y in product(range(6),repeat=2):
   for p,m,c,n in product([0,1],repeat=4):
    if delta==3 and (p or m) or delta==4 and not(p or m):continue
    if x+y+p+m-c-n!=delta:continue
    t=a,b,x,y,p,m,c,n;z=make(t)
    if min(z)>=0:cf[canon(z)].append(t)
 return cf
def check(sizes,delta,ful,ncols,price):
 n=17;size=sizes
 keys=[];RHS=[];UU=[]
 def key(k,b,up=False):keys.append(k);RHS.append(b);UU.append(up)
 for i in range(n if ful else n-1):key(('n',i),size[i])
 for i,j in combinations(range(n if ful else n-1),2):key(('e',i,j),0)
 for i in range(n-1):
  for j in range(i,n-1):key(('A2',i,j),12*size[i]*(i==j)+2*size[i]*size[j],not ful)
 if delta==3:key(('eQ',),6,True)
 if sum(sizes[j] for j,z in enumerate(V) if abs(z[1]-z[2])==2)==0:key(('eR',),14 if delta==3 else 10,True)
 for k in range(5):key(('H3',k),1,True)
 for j in (1,2):key(('face',j),1,True);key(('root',j),1)
 k2={k:i for i,k in enumerate(keys)};cn=0
 expected,terms,_=json.loads(zlib.decompress(base64.b64decode(price)))
 L=dict(terms); assert all(v>=0 or not UU[k] for k,v in terms)
 assert sum(RHS[k]*v for k,v in terms)==expected<0
 Q=[g+h-f for f,g,h in V];r=[g-h for f,g,h in V]
 for i,s in enumerate(V):
  if not size[i] or (not ful and i==16):continue
  poss=[]
  dblQ={Q[j]//2 for j in range(n) if size[j] and abs(Q[j])==2}
  for j,z in enumerate(V[:16]):
   if not size[j] or any(a*b>0 for a,b in zip(R[i],R[j])):continue
   if delta==4 and any(Q[i]*a>0 and Q[j]*a>0 for a in dblQ):continue
   if r[i]*r[j]>0 and (abs(r[i])==2 or abs(r[j])==2):continue
   poss.append(j)
  cm=[0]*16;fam=R[i]
  lo=[(4 if a==-1 else 0,4 if a==1 else 0) for a in fam]
  def rec(steps,T,cp,nm):
   nonlocal cn
   if steps==len(poss):
    if i==16 and 14-T>size[16]-1:return
    if any((cp[j],nm[j])!=lo[j] if fam[j]!=0 else cp[j]!=nm[j] for j in range(5)):return
    # f-blind implies g=h=0 since each of its two planes pays on f
    if fam[0]==0 and not cp[0] and (s[1] or s[2]):return
    J=[j for j in poss if cm[j]]
    if delta==3 and Q[i] and sum(cm[j] for j in J if Q[i]*Q[j]>0)>1:return
    if ('eR',) in k2 and r[i] and sum(cm[j] for j in J if r[i]*r[j]>0)>2:return
    e={('n',i):1}
    if ('eQ',) in k2 and Q[i]>0:e[('eQ',)]=sum(cm[j] for j in J if Q[j]>0)
    if ('eR',) in k2 and r[i]>0:e[('eR',)]=sum(cm[j] for j in J if r[j]>0)
    for j in J:
     if j!=i and i<16:e['e',min(i,j),max(i,j)]=(1 if i<j else -1)*cm[j]
     if i<=j:e['A2',i,j]=cm[j]
    if ful:
     if i==16:
      for j in J:e['e',j,16]=-cm[j]
     else:e['e',i,16]=14-T
    for v,j in enumerate(J):
     for k in J[v:]:
      z=('A2',min(j,k),max(j,k));e[z]=e.get(z,0)+cm[j]*cm[k]
    for j,h in enumerate(fam):
     if h==0 and cp[j]==3:e['H3',j]=1
    for j in (1,2):
     face=(0,j,j+2);Z=[k for k in face if fam[k]==0]
     if len(Z)==1 and cp[Z[0]]==0:
      e['face',j]=1
      if fam[0]!=0:e['root',j]=1
    assert sum(L.get(k2[k],0)*v for k,v in e.items())>=0
    cn+=1;return
   j=poss[steps];rr=R[j];bound=min(14-T,size[j]-(i==j))
   for k in range(5):
    if rr[k]>0:bound=min(bound,(lo[k][0] if fam[k] else 3)-cp[k])
    if rr[k]<0:bound=min(bound,(lo[k][1] if fam[k] else 3)-nm[k])
   # Opposite doubles on q must be adjacent (nonadj -> neutral12 at delta=4).
   # Opposite doubles on r must be adjacent when delta=3 (else true016); no such constraint at delta4.
   fixed=abs(Q[i])==abs(Q[j])==2 and Q[i]!=Q[j] or delta==3 and abs(r[i])==abs(r[j])==2 and r[i]!=r[j]
   for m in range(1 if fixed else 0,bound+1):
    cm[j]=m;rec(steps+1,T+m,[v+m*(x>0) for x,v in zip(rr,cp)],[v+m*(x<0) for x,v in zip(rr,nm)])
   cm[j]=0
  rec(0,0,[0]*5,[0]*5)
 assert cn==ncols
 return expected

P={"3":[0,163,"eNqL1jXUiY42NNTRNYyN1TGIBQAhZAP7"],"5":[0,189,"eNqL1jXUiY42NNTRNYyN1TGIBQAhZAP7"],"7":[0,137,"eNqL1jXUiY42NNTRNYyN1TGIBQAhZAP7"],"12":[0,80,"eNqL1jXUiY420dE1jI3VMYgFAB35A80="],"13":[0,130,"eNqL1jXUiY420dE1jI3VMYgFAB35A80="],"14":[0,118,"eNqL1jXUiY420dE1jI3VMYgFAB35A80="],"15":[0,105,"eNqL1jXUiY420dE1jI3VMYgFAB35A80="],"19":[1,4495,"eNpFU22y7SAI2xCdEbCiazlz97+NFwL2/dGU8hEw/J6l8vsN2X/yU57G03lOni/PxTN4bp6nojq4orXCteK1Eugrj86IhJXGQh63kYVUYuZtEp4lh5y8MoQgRFeSUNrf3Xbwpn2ZPDsTLZdnErwNYkh6RJEIRL7JffR9ZKXXGZKfR8Ut73bTofIsAnBVI9rlo+iZsaohRm+00U6OBMvZPKitGsMS5X3qRjN1m+hh1OvylmkiUaH3QwuIAFQmSWEOZTn4xWprlGUlE/rkaPqff7YpIE2E9IdgXerr63ShU6+/KEATpjl5Z35mCG9a8QrfUmP162iUUDSn3t5H+CqKByjLRiY6bYeFRfbsavu9cTs6+S7V6T5dFi/XPsdu3eNd5cyuclZXOXGr4I3L+XS/NkbP2vLZOTQb9tnAbxDM7+d7TUusnJCeAOJw/tIvFbaC4zcsRAP05+UeH0KDSdlslPTM9AITr+zmXcYwdHI3NFgUDMPmq5lBaKlL85vB74jMkYEyNp+3f4dAuZep3kJYxCI/tTRu069lNofc0iqINW0Sc3fpd9yK7yWReq/S0LuxDPVeCCMt96CSDRr3CjtcUVt8JZrW3TeDyis+pU16EHQRhp7bsrta1JIYREyPsC5BLVfqSEaTuVPPPoniQ+fKYn8jTQEXAAdGUr+zbOv+jP+2HDNI/kHS/wBKtUPQ"],"21":[1,3081,"eNo1VNuRJDEIS4iuMmAMxLK1+adxQuz99GiweQnhn68tQn5+jtSv/Kh8VmYX0Ghwfi+/IRqvAR7/Jr/Fb6/3XxDdn42gjpgn7AzeQBr7s3HcRHUy3sBNVR2YYqdtkpZo25usKpbj8AyHORUc0TeeecXnSh35kuDJ55OxWr4bPiWqaOqU3yFW49+JW7zWJcEGYLFnTlzyPTooGvu8aUVzd89Rvl0iw/GWpobaHsGFbY89ZbPoNfmU9+5D02trMXdmD3TYi0zCCFy8eS8QUNWXv0ARTBNPgu1poPRaVJJJ0KK1TKNCZCLEjJ0k6/M/IvSB+pdM/d6QegmHn2Qdb8i4e2Eo5cDAp3zdCzHmDobFNGorSUjGOEZNTKR1rRjpVVoxMD2P1kIsPYxVIPGuYMrB07JTGPJZhAEG+6ppeuuumlALW24Q9ZmqGLQn6Bp9mGTfDVJjO4QqPJSk9lCwRsTPw0ogEcvpz86Mm0XbUfFaBBXfQwRWz6IRNDfGRljvzweFPo4ZEkd65rSR2HNe0Bk+vXS6T6I7pBshonqsE5TVe7NlnaHFPxfD7t4igkdyQcwetMHcVtPa+sxEm+d+QB3X32ceGAUxdJsciPkUEroYe5xM70M+B20Xftsz1B5bwEUpzHThvSBGrQtTnu+1Et/GsRTYTMaL839vDfvhXDPDfnzUqMWEZr9BDS98cnO9wfv6ol1sJ+vGXnxJARkWIygqG4XrXTjZl1c8MRsSUodEGTPtT342one+QJbDyxrr/wSyJbazeZiwu5QPhH4vyYbOkzq1GklCGcSjyUUxXsma8aJ5LcLQd4SQ/DX9/cUz+g/lK1BW"],"28":[0,264,"eNotUFESBTEEu5CdES21Z9l597/GQ/rThJLgeyDfp7L9J5/JgyxcDLc8EYUuVm/Me2SjICd4bz2UWeB2oJRsN1liXYk9DfCbtyXPaYxKDKGilWTj0pJuyZUy8A7sRdiEI6shpRVcJ3I6uUuv4EE9P8zmtfOX/hHXJ6gVyfpTO/ci2XO0UNYxuiB9zF5l+NIbqtSD1mLTCeXZoKckyJJN6DuR5EwJszsG6jDz04cZY9zRTW1+LEA8Nz51DB3iTX5V/QfSIW1K"],"29":[1,3055,"eNpFVFmy5DAIuxCpMniDs3T1/a8xQkq/+YkVh0Uycj5P3G2fz7D9tY/b4/seoLAnxkygyS+Lz83n4fOaz4k1+VbKH+axGrjeQ4tquIq4qrjKxEHPbuNW3W5teyoaXG3sRMDqnV3WkcdN7xfdnFQQMkdzGYjtpHILrmGr5dS21QHV3cj32iThlhxE2/xeootyUoEyRR1dmFsRdgY1LXOJ63DKC0nxdawE6gXbLZMgfmD+wELWPITQ7oe19jUlpnhC+3MYf8bb9yyFnG3MPghl7EHsJlmc0HOo7vpflzvtSUq4yyblwQLieXE+V6lpSZDdjw3TbTIqw2IJTcyCh5aQIer5X0UeY/eEGtdOWohbgqUPbhZaDHLDvJ4ipQJL5hZkFuliiFFshjGKCcboollppWKlccQYqhA94zuIpi2umDVdjlHPS5BvsLuGGK93A651hsC3j3ZuCySq13gBW5BRxIRAgp6rviFxau8YTysC7Y4+1tt4tsWKCK5jrdm3kIQn3MK1i24mTmigzjWMM8ZIzAUCgA0Xbh5rriUnR9+vdwvaFZSvuWPVexti9+ExbPd1Iwj6LOBcaW67Ss4+dGnAtaQJ14Zi/w7odEGqap/q5ter4OrvE21SfbrxHkGb1YW27B287WR0uzob9sVXx/TfMcKlj7Z0UaKNqap5f1Wzi83vFwT+AZYdKBc="],"30":[0,246,"eNo9jdsNACEIBBtaEkFUrMXYfxsnrrkfJgyPXeJYyyC+sSqyOqQfTDotVypn1iGaDCR8XDQnGhEQS07u9nczGlKHsw1uR7/QUqm10KsyQs3e4M8efh5tlP0BmZAsfA=="],"31":[1,1819,"eNo9k9GxZCEIRBNiqqQFhVimXv5pLDTu/GhfLx4bxO9nL8j3u+T8yVc5Qj66c5Xa/DaOzvFwvILTc/ArZ+9DDEMx0xDU5JMrWw1Gh4Mj6NUNMe05BH2glgMKF9z+YVd00UXIB8taZTG9LamoNuWCu6+Jca5QjXZ5SnQ6kXLbb+HBhYQoM7jiwRxCNI1pqMy8xUHh8jlKVTxnMjAZsU00NtWtn2RZ15Eb7IjOUsqseHkO8r0sTGGazyivqpDVySqjTvE5+6uMnjKBKWXdhjtV4Tstvet/2K0NMWtdBYqiBneGvoMC4ixqJVFYiroyG1WIS0QVkoS4kvRcBX1Bud5S/rJOkylluqjxnDyPXgXnPyw8p1j7p3xuBevI5tyXPuH5cq37e+egWo1QVJdhhMvM99UI2gRGY00ZgOkWoM9lECpRW1TntQ4QL3kgJ343gLb2ey7VvTidPKyeCn1aowjozp1waw9EVBuw7vBinVHd8kFIdwQh/nPWvTFp+zw5VPdjfJ31mgQnJOZV5TwrdB8Qfws/Bb9d8KCNu99Bt14wWdEvYw6qRgAT6EYgrJ8R5hqiC+skR/Tev3L1Dx04/Cg="],"37":[1,4909,"eNo9VdFxKDkIa4idMWBsXEvm9d/GCSm5n0RhbQFCOD/fC2/7+VnW/+zH+TPsi9pxAJOBzZ9lX58EOPzzWqzzAJp/PhEs230HiMpDv8TjG8wnXw0uhUSWy7wmvMvq+IBrFZPVcedewrbv1aQ8juR38pww3rvLoufeDfM1Z+62OXBxiRX1A1HvKRWUvu8aiKbS5/O7tlnXWpMwkrjNr8Io9GNBHtt+QY9Q7DaHMiiH57VPd/YoqcZxmwf3+02DvqKpsVdaHAW3xa86KOyyWq9jZ7OcGmbFmqpQQHSevANVbjpRWB6hBE+w3DOU6uugHHdFr3kq+xmpUgeeBRPdUZotQNgvFUvLEtoQW19Zr+DBZ5Z2wX2a3DOG91jSxSBUcK9Rikztpjl4o/YqCtMo/oiqxzoESFRX8ICeAHmQiLDHGfqMPPeynbf+P4DhY8RM/9CRzOYvaRZ/mG3rSlm4NHjnzyQOl5Sm8tpyL6JnwxEwTjFHrPEsW4g1Od4iRDfbdXQsJFSW7xHdP/UhOBKmoiDfzB3Yre+tIAQrutjEoH285jMNL8KyVwpCJM4lHAne0f3+NWb4M6oV4Ub7RoAvuRwBpwfViIDqZ+sgCJGUELoHDRmzC33Ycjx7yYqx1ZgfWbEgVDoS+3moa2TOdhFto5Yw8hizFISPQpfx1pwWJfJ4BfGGZ1QzFi1bNW2U7+pyjx5i2FP/b/T8rU7gjdGjEXvs2ToKRVRAjT1V17xCrhcqasS/bLVGq0MurK77Ygmzu80nAiYA79U1JNs62ibRCsMt7kdgi78rn2CNP3hC4RkuUx2+nQqW3Ucm7LGXLmG4LiNhjR3iESLBSlaCB/JL7mpgpyEGCWapn5TFVrfmwl0m6x2tFEPNOoYHTHbD9qZM1FRHPsL6PnkGK0ttsbHp+javoBzclw7Wwebi/MN/gv8AoLB9vQ=="]}
cs=catalog(4); covered=[]
for i,s in enumerate(sorted(cs)):
 if sum(n for n,(f,g,h) in zip(s,V) if abs(g+h-f)==2)!=2:continue
 full,ncols,price=P[str(i)]; ret=check(s,4,full,ncols,price);covered.append(i);print(i,len(cs[s]),full,ncols,ret)
assert set(map(int,P))==set(covered) and len(covered)==14
print('PASS: no jointly paid delta-4 pair with opposite doubles in q.')

