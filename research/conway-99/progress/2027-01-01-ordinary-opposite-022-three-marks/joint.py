from join28 import *
def canon(R):
 # Same hidden-role multiset; permute equal mask rows throughout their internal triangles if ever tied.
 return tuple(sorted(x&((1<<22)-1)for x in R[22:25])+sorted(x&((1<<22)-1)for x in R[25:]))
def comp(k,a,si,sj,x,y):
 q,p,m,h,_=D[k];K=range(4);pairs=list(combinations(K,2));square=(h>>pairs.index((si,sj))&1)
 # Merge permitted only opposite sign, only if entire 22-site footprint equal.
 # If >2 shared physical neighbors, forced merge, spending an opposition.
 m1=set();m2=set();tot=0
 for i,A in enumerate(x):
  for j,B in enumerate(y):
   if (A&B).bit_count()>2:
    if A!=B or (i<3)==(j<3) or i in m1 or j in m2:return False
    m1.add(i);m2.add(j);tot+=1
 # two-square incidence total=4, single incidence total=2, dot>=2.
 return tot<=2*square
def run():
 J=json.load(open('glue22hot.json'));cnt=Counter();rows=[];nc=0;hist=Counter()
 for ii,(k,A,S,T,_)in enumerate(J):
  cache=[];count=[]
  for i in range(4):
   t,out=count0(k,A,S,T,i)
   nc+=t;v={canon(r)for r in out};cache.append(v);count.append(len(v))
  hist[sum(x>0 for x in count)]+=1
  if min(count):
   rows.append([ii,k,A,S,T,[[list(x)for x in sorted(z)]for z in cache]])
   survivors=[z for z in product(*cache) if all(comp(k,A,i,j,z[i],z[j])for i,j in combinations(range(4),2))]
   cnt['whole']+=len(survivors);cnt['hot']+=1;cnt['choices']+=prod(count)
   print(ii,k,count,len(survivors),flush=True)
 assert nc==11312 and hist=={0:12,1:9,2:1,3:3,4:1},(nc,hist)
 assert cnt=={'choices':160000,'whole':2476,'hot':1},cnt
 json.dump(rows,open('glue22joint.json','w'),separators=(',',':'));print('joint screens',cnt)
count0=count
if __name__=='__main__':run()
