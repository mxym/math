from farprofiles2164 import *
from collections import defaultdict
pp=defaultdict(list)
for l in open('pat2164.tbl'):
 p=l.split()
 if p[0]=='P':pp[int(p[1])].append(tuple(map(int,p[2:])))
def blocks(ta,tb):
 exp=np.array([bb[0][ta]+bb[0][tb]for bb in B]);assert all(len({b[ta]+b[tb]for b in bb})==1 for bb in B);bag=defaultdict(list)
 for v in pp[tb]:bag[tuple(np.sum(X[list(v)],axis=0))].append(v)
 sel=[]
 for a in pp[ta]:
  dest=tuple(exp-np.sum(X[list(a)],axis=0));aX=X[list(a)]
  for b in bag[dest]:
   if np.max(aX@X[list(b)].T)>2:continue
   w=list(a)+list(b);tr=X[w].T@X[w];np.fill_diagonal(tr,0)
   if np.any(tr>Q):continue
   sel.append(tuple(w))
 return sel
if __name__=='__main__':
 for i,(a,b)in enumerate([(17,24),(22,28)]):
  S=blocks(a,b);print('Z side',a,b,'count',len(S),flush=True)
  if len(sys.argv)>1:open('sideZ%d.txt'%i,'w').write(''.join(' '.join(map(str,w))+'\n'for w in S))
