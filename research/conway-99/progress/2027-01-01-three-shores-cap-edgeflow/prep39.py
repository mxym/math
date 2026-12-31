from bbtype import *
from canonbl import read
import sys
def prepare(f,table):
 H=graph(f);d=H[21:,21:];ee=sorted((x,y) for x,y in pairs if d[x,y])
 h,r=getsig(f);p=sum((list(s) for s in ee),[])+list(np.flatnonzero(d.sum(1)==0));v=list(range(21))+[21+j for j in p];H=H[np.ix_(v,v)]
 for z,row in enumerate(table):
  i,*t=row;b=t[:11];lg=t[12:];fb=forcing(b,h,lg)
  if fb is None:continue
  B=np.zeros((39,39),dtype=int);B[:28,:28]=H
  for a,w in enumerate(b):
   for j in range(7):B[28+a,21+j]=B[21+j,28+a]=(w>>j)&1
  for a,w in enumerate(fb[0]):
   for j in range(11):B[28+a,28+j]=w>>j&1
  yield (z,i,*h,*(B@(1<<np.arange(39))),*fb[1],len(lg),*lg)
if __name__=='__main__':
 HCT=int(sys.argv[1]) if len(sys.argv)>1 else 3
 ids=[];nr=nd=0
 for i,line in enumerate(open('canon2.txt')):
  f=tuple(map(int,line.split()));H=graph(f)
  if max(H[21:,21:].sum(1))!=1:continue
  h,r=getsig(f)
  if max(h[:4])>2 or h[:4].count(2)!=HCT:continue
  if len(sys.argv)>2 and i%int(sys.argv[3])!=int(sys.argv[2]):continue
  ids.append(i);table=read(i,line);nr+=len(table)
  for row in prepare(f,table):print(*row);nd+=1
 print('parents',len(ids),'tag tables',nr,'remaining',nd,file=sys.stderr)
