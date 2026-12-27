from pathlib import Path
import json,sys,zlib,base64
pp={'__name__':'prev'};exec((Path(sys.argv[5])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],pp);globals().update({k:v for k,v in pp.items()if not k.startswith('__')})
exec((Path(__file__).parent/'physical.py').read_text())
def main(pr):
 e,T,m,sz=120,6,2,0;xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));U=uniqueM(A,3,m,sz)
 met=[];seen=set();rsv={};live={}
 def test(key,M):
  assert key in pr and key not in seen and M is not None;E,b,L,d=M[:4];seen.add(key)
  y=json.loads(zlib.decompress(base64.b64decode(pr[key])));met.append(ck(vstack([E,-L],format='csr'),np.r_[b,-d.astype(np.int64)],len(b),y));return True
 for qt,who,tau in [(1,1,5),(1,1,6),(2,0,6)]:
  V=jointS(A,U,e,T,m,sz,4,qt,who,14,tau,True);rsv[qt,who,tau]=V;ww=list(rootLayout(m,sz,qt,who));ks=[]
  for j,ca in enumerate(ww):
   key=f'r/{tau}/{qt}/{who}/{j}'
   if key in pr:test(key,rootShelf(A,V,ca,False))
   else:ks.append(j)
  assert ks==([4,5]if qt==1 else[10]);live[qt,who,tau]={ww[j]for j in ks}
 R0=shore40(A,U,e,T,m,sz,14,5);R1=shore40(A,U,e,T,m,sz,14,6);assert (R0[0]!=R1[0]).nnz==0 and (R0[2]!=R1[2]).nnz==0 and np.array_equal(R0[1],R1[1])
 W=(*R0[:3],np.maximum(R0[3],R1[3]),*R0[4:]);V=scoped(A,W,m,sz,4)
 cs=list(p2cases());assert len(cs)==274;pool=[];rem=[];rawmate=Counter()
 for i,ca in enumerate(cs):
  ee,L3,L4,FF=ca;mt=ee[ee.index(-1)^1];qt,who=((2,0)if mt in(3,4)else(1,mt));rawmate[qt,who]+=1
  if not any((ee,tuple(L4))in v for (q,w,t),v in live.items()if(q,w)==(qt,who)):continue
  pool.append(i);keys=[k for k in ('coarse/'+str(i),'full/'+str(i),'plus/'+str(i))if k in pr];assert len(keys)<=1
  if not keys:rem.append(i);continue
  key=keys[0];typ=key.split('/')[0]
  if typ=='coarse':M=smallp2(A,V,ca,0)
  if typ=='full':M=p2grid(A,V,ca)
  if typ=='plus':
   S=rsv[qt,who,6]
   if qt==1:
    X=rsv[qt,who,5];assert (S[0]!=X[0]).nnz==0 and (S[2]!=X[2]).nnz==0 and np.array_equal(S[1],X[1])
    S=(*S[:3],np.maximum(S[3],X[3]),*S[4:])
   M=plusgrid(A,S,ca)
  test(key,M)
 assert rawmate=={(1,0):71,(1,1):77,(2,0):126};assert pool==list(range(121,148))+list(range(263,269))
 assert rem==list(range(137,148))and set(pr)==seen
 print('PASS 274 labeled low-pair root orbits -> 33 -> 11',rem,'actual exact receipts',len(pr),'columns',sum(q[0]for q in met),'least margin',min(q[1]for q in met))
 for a in [137,138]:print('remaining signed p-matching',a,cs[a][0])
if __name__=='__main__':
 prices={}
 for fil in sorted(Path(__file__).parent.glob('prices-*.json')):
  part=json.loads(fil.read_text());assert not(prices.keys()&part.keys());prices.update(part)
 main(prices)
