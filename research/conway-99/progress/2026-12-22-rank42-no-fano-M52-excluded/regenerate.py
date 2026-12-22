from verify import *
from flint import fmpq_mat as Q
R=[];tags=[]
for s,ref,h in product(range(4),(True,False),range(len(DIRECTIONS))):
 for k,ls in REL.items():
  for z in range(len(ls)):
   tag=(s,ref,h,k,z);v=row(*tag)
   if any(v):R.append(v);tags.append(tag)
M,rk=Q(R).transpose().rref();L=[next(i for i in range(len(R))if M[j,i])for j in range(rk)];B=Q([list(x)+[1 if k==(2,32)else 2 if k==(4,44)else 0]for k,x in zip(keys(),zip(*(R[i]for i in L)))]);T,r=B.rref();assert r==rk and all(T[i,j]==int(i==j)for i,j in product(range(r),repeat=2));out=[(tags[L[i]],str(T[i,rk]))for i in range(rk)if T[i,rk]];Path(__file__).with_name('combination.json').write_text(json.dumps(out,separators=(',',':'))+'\n');print('full',len(R),rk,len(out));verify()
