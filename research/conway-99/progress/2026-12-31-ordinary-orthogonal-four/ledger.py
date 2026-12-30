from fields import *
pairs=list(combinations(range(5),2))
def check(ix,ww):
 hh=D[ix][:8];Hn=Counter(D[ix][8:]);Hn[0]=11;ms=sorted(Hn);gg=[G[i]|sum(((h>>i)&1)<<(16+j)for j,h in enumerate(hh))for i in range(16)]+hh
 V0=[v+[0]*8 for v in V];f=[1]*8+[-1]*8+[0]*8
 # For any exterior x, the two eighteen-fields at each midpoint restrict all 24 adjacency witnesses.
 perm=[]
 for sg in (-1,1):
  for v in V0:
   tr=[(a+sg*b)//2 for a,b in zip(f,v)];perm.append((sg,sum(1<<j for j,x in enumerate(tr)if x==1),sum(1<<j for j,x in enumerate(tr)if x==-1)))
 cr=[(i,j)for i in range(16,24)for j in range(i)]
 K=len(ms);off=[]
 def at(n):
  k=len(off);off.extend([0]*n);return k
 G0=at(K);H2=at(8);CP=at(len(cr));S=at(5);AP=at(24*5);Q=at(5);cross=at(len(pairs));U=at(4*len(pairs))
 assert U+40==len(off)
 off[:K]=[Hn[m]for m in ms];off[H2:H2+8]=[14-pc(h)for h in hh]
 off[CP:CP+len(cr)]=[2-int(gg[i]>>j&1)-pc(gg[i]&gg[j])for i,j in cr];off[S:S+5]=[-sum(v)//2 for v in V0]
 for i in range(24):
  for u,v in enumerate(V0):off[AP+i*5+u]=(-4*v[i]-sum(v[j]for j in range(24)if gg[i]>>j&1))//2
 off[Q:Q+5]=[(56-dot(v,v))//4 for v in V0];off[cross:cross+10]=[-dot(V0[i],V0[j])//4 for i,j in pairs];off[U:]=[1]*40
 w=[0]*len(off)
 for j,s in ww:w[j]=s
 assert min(w[U:])>=0
 n=0;mn=None
 for l,m in enumerate(ms):
  for hm in range(256):
   b=m|hm<<16
   if any(pc(g&b)+(b>>i&1)>2 for i,g in enumerate(gg)):continue
   deg=[((b&mb).bit_count(),(b&nb).bit_count())for sg,mb,nb in perm]
   ids=[j for j in range(24)if b>>j&1];base=w[l]+sum(w[H2+t]for t in range(8)if hm>>t&1)+sum(w[CP+j]for j,(a,c)in enumerate(cr)if b>>a&b>>c&1)
   coeff=[w[S+i]+sum(w[AP+5*j+i]for j in ids) for i in range(5)]
   for z in X.get(m,()):
    ok=True
    for k,(vp,vm)in enumerate(deg):
     sg,_,_=perm[k];v=sg*z[k%5]
     if (not v and max(vp,vm)>3)or(v>0 and (vp>0 or vm>4))or(v<0 and (vm>0 or vp>4)):ok=False;break
    if not ok:continue
    n+=1;a=base+dot(z,coeff)+sum(w[Q+i]*q*q for i,q in enumerate(z))+sum(w[cross+j]*z[i]*z[k]for j,(i,k)in enumerate(pairs))+sum(w[U+4*j+2*(z[i]>0)+(z[k]>0)]for j,(i,k)in enumerate(pairs)if z[i]and z[k])
    assert a>=0,(ix,m,hm,z,a)
    mn=a if mn is None else min(mn,a)
 cost=dot(w,off);assert cost<0;return n,cost,mn
if __name__=='__main__':
 rays={int(k):v for k,v in json.loads(Path('eight-rays.json').read_text()).items()};nums=0
 assert set(rays)=={1,10,11,12,69,70,72,76}
 for d in sorted(rays):
  kind,target,c,ray=rays[d];assert kind=='strict';n,s,m=check(d,ray);assert(n,s)==(c,target);print(d,n,s,m,flush=True);nums+=n
 print('PASS eight remaining selector-B hosts',len(rays),nums)

