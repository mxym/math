from histograms import *
import itertools,sys
def ftrans():
 hh={}
 ix=-1
 for p,o in cases():
  for f in full(p,o):
   ix+=1
   if ix not in (512,821,1052):continue
   for r in cs:
    for d in (-1,1):
     rot=lambda c:(r+d*c)%4
     mask=lambda m:sum(1<<rot(j) for j in cs if m>>j&1)
     fd=Counter()
     for n,m,l,c,w,v in f:
      x=rot(c) if c>=0 else c
      if l=='L' and d==-1:x=(x-1)%4
      fd[l,x,mask(m),w,v]+=n
     tag=tuple(sorted(fd.items()))
     if tag not in hh:hh[tag]=ix
 return [(k,Counter(dict(t)))for t,k in hh.items()]

def writeFF():
 idx=-1
 for p,o in cases():
  for F in full(p,o):
   idx+=1
   if idx not in (512,821,1052,1197):continue
   for q in cs:
    for d in (1,-1):
     new=lambda c:(q+d*c)%4
     nm=lambda m:sum((1<<new(i)) for i in cs if m>>i&1)
     C=[0]*4;T=[0]*16;H=[[[0]*2 for m in range(16)]for c in cs]
     for n,m,l,c,w,v in F:
      if l=='C':C[new(c)]=int(v==-1)
      elif l=='f' and w==-2:T[nm(m)]+=n
      elif l=='v':H[new(c)][nm(m)][v==-1]+=n
     if sum(C[i]for i in [0,2])<sum(C[i]for i in [1,3]):continue
     print(idx,sum(z<<i for i,z in enumerate(C)),*T,*[x for h in H for a in h for x in a])

def writeT():
 ff=ftrans();print(len(ff))
 for idx,F in ff:
  print(idx,len(F),*(n for k,v in sorted(F.items()) for n in [dict(C=0,L=1,v=2,f=3)[k[0]],*k[1:],v]))

if __name__=='__main__':
 import sys
 if sys.argv[1]=='FF':writeFF()
 else:assert sys.argv[1]=='T';writeT()
