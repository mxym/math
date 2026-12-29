from model import *
def board(code):
 cells=[(0,3)]*2+[(1,1)]*3+[(1,2)]*4+[(2,1)]*4+[(2,2)]*3+[(3,0)]*2+[(3,3)]
 ee=[]
 for r,j,k in zip(code,[(0,3),(1,1),(1,2)],[(3,0),(2,2),(2,1)]):
  a=[i for i,p in enumerate(cells)if p==j];b=[i for i,p in enumerate(cells)if p==k]
  for i,side in enumerate(r):
   for v in range(len(b)):
    if side>>v&1:ee.append((a[i],b[v]))
 G,V,E,names,q=opG(11,11,(4,5,5,4),tuple(cells),tuple(ee))
 return np.array(cells),G,V,E
def classes():
 for v in range(4):
  non=[l+4 for l in range(4)if v not in (l//2,2+l%2)]
  for o in range(4):
   yield (v,tuple(),o),2
  for l in non:yield (v,(l,),0),1
 for i in range(4):yield (4,(4+i,),0),6
 for i,j in it.combinations(range(4),2):yield (4,(4+i,4+j),0),2 if i//2!=j//2 and i%2!=j%2 else 1
def ext(code,R):
 C,G,V,E=board(code);n=27
 CL=list(classes());base=V[27:31];sc,M,null=R; assert sc==2048 and max(abs(x) for row in M for x in row)<=61088 and max([abs(x)for q in null for x in q]or[0])<=7 and max(abs(int(x))for x in G.ravel())<=99; M=np.array(M,dtype=np.int64); assert np.array_equal(M,M.T); F=2*int(sc)*M-M@G@M; assert int(abs(F).max())<=125107445; assert max(abs(i)for i in F.ravel())*32*32*121 < 2**52; vmax=int(abs(M).max()); assert 32**2*int(abs(G).max())*vmax**2+2*abs(int(sc))*vmax<2**62; assert all(not np.any(G@np.array(q,dtype=np.int64))for q in null)
 EN=E@E;un=[(i,j)for i,j in it.combinations(range(27),2)if 2-E[i,j]-EN[i,j]==0]
 T=np.arange(1<<19,dtype=np.int64);bits=((T[:,None]>>np.arange(19))&1).astype(np.int8)
 for i,j in un:
  if i>=8:bits[((T>>(i-8))&(T>>(j-8))&1)>0]=0
 bits=bits[bits.any(axis=1)];bits=np.vstack([np.zeros((1,19),np.int8),bits])
 Hs=np.array([(C[:,j//2]&(1<<(j%2)))>0 for j in range(4)],np.int8)
 counts=bits@Hs.T
 tlen=[];ls=[];out=[];off=0
 for ix,((v,L,im),ct) in enumerate(CL):
  fixed=np.array([int(z==v and v<4 or z in L) for z in range(8)],np.int8)
  P=base[:,0:4];fs=np.zeros(4,int)
  if v<4:fs[2*(v//2):2*(v//2)+2]=[-int(bool(im&b))for b in (1,2)]
  M=np.ones(len(bits),bool)
  for i,j in un:
   if i>=8:continue
   if j>=8 and fixed[i]:M &= (bits[:,j-8]==0)
   elif j<8 and fixed[i] and fixed[j]:M[:]=0
  for f in range(4):
   # known neighbors in Q+L: sign sum F[fixed]. A zero demands dN-dP=4;
   # remaining unnamed support are negative tips. A selected negative may only see one negative.
   known=-int(base[f,:8]@fixed); M &= counts[:,f]<=4*(1+fs[f])-known
   if fs[f]:M &= (counts[:,f]==0)
  bs=bits[M];a=np.empty((len(bs),32),np.int64);a[:,:8]=2-7*fixed[None,:];a[:,8:27]=2-7*bs;a[:,27:31]=7*fs+4;a[:,31]=-11
  good=(a@F*a).sum(axis=1)<=23*sc*sc
  for q in null:good &= ((a@q)==0)
  bs=bs[good]
  # Nondefinite bases checked separately.
  fl=np.column_stack([np.tile(fixed,(len(bs),1)),bs]);X=np.zeros((len(bs),len(CL)+27+351+27*4),np.int16);X[:,ix]=1;X[:,len(CL):len(CL)+27]=fl
  for h,(i,j) in enumerate(it.combinations(range(27),2)):X[:,len(CL)+27+h]=fl[:,i]*fl[:,j]
  X[:,len(CL)+27+351:]=(fl[:,:,None]*fs[None,None,:]).reshape(len(bs),108)
  tlen.append(len(bs));out.append(X)
 Y=np.array([*[ct for _,ct in CL],*(14-E.sum(axis=1)),*[2-E[i,j]-EN[i,j]for i,j in it.combinations(range(27),2)],*((-4*base-4)-base@E).T.flatten()],np.int64)
 return tlen,np.vstack(out),Y
