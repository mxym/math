from pathlib import Path
import sys
exec((Path(sys.argv[3])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0])
from itertools import combinations_with_replacement
from collections import Counter,defaultdict
from scipy.sparse import coo_matrix
def motifs(V,xx,yy):
 E,b,L,d,inf,nx,ny=V;rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq=inf;X=(rr<4).astype(int);p=(rr==0).astype(int);R=(rr==3).astype(int);U=((rr==1)|(rr==2)).astype(int);P=(s==1).astype(int);Q=(s==-1).astype(int);N0=1-P-Q;ad=U+C;W=1-Y;a=int(s[p==1][0]);bp=int(B[p==1][0]);b0=int(f[p==1][0]);uq=bp+4*a+2-b0;un=10-uq-bp
 dRP=(1-p)*(B-gp-ad*int(a==1));dRQ=(1-p)*(N-f-gq-ad*int(a==-1));dR=(1-p)*(h-2+c);dR0=dR-dRP-dRQ
 rp=6-bp-int(a==1);rq=13-uq-int(a==-1)
 G=[(p,ad,1),(U*P,gp,bp),(U*Q,gq,uq),(U*N0,u-gp-gq,un),(R*P,dRP,rp),(R*Q,dRQ,rq),(R*N0,dR0,25-rp-rq),(C-I,c-i,4-b0),(I,i,b0),(F-I,f-i,4-b0)]
 G.append((W,14-yh,55+b0))
 ns=len(rr);n=E.shape[1];H=[j for j in range(11)if G[j][2]];near={1,2,3,7,8}
 def pair(a,b):return min(a,b),max(a,b)
 def ww(c,a,b):return(c,)+pair(a,b)
 def fits(v):return all(G[j][2]>=m for j,m in Counter(v).items())
 ps=list(combinations_with_replacement(H,2));caps={};edge={};ok={}
 for j,l1 in ps:
  z,dz,_=G[j];w,dw,_=G[l1];pk=pair(j,l1);edge[pk]=z*dw;ok[pk]=edge[pk].any() and fits((j,l1))
 for cc in H:
  for j,l1 in ps:
   v=G[cc][0]*(G[j][1]*(G[j][1]-1)//2 if j==l1 else G[j][1]*G[l1][1])
   if v.any()and fits((cc,j,l1)):caps[ww(cc,j,l1)]=v
 shapes=[];labels=[]
 for a0,b1,c1 in combinations_with_replacement(H,3):
  v=(a0,b1,c1);W3=Counter(ww(v[j],v[(j+1)%3],v[(j+2)%3])for j in range(3))
  if fits(v)and all(w in caps for w in W3):labels.append((3,v));shapes.append((3,max(v),W3,Counter(pair(v[j],v[(j+1)%3])for j in range(3))))
 for e1,e2 in combinations_with_replacement(ps,2):
  a0,c1=e1;b1,d1=e2;v=(a0,b1,c1,d1)
  if not fits(v)or any(0 in z and any(j in near for j in z)for z in (e1,e2)):continue
  if set(e1)<=near and 0 not in e2 or set(e2)<=near and 0 not in e1:continue
  W4=Counter(ww(v[j],v[(j+1)%4],v[(j-1)%4])for j in range(4))
  if all(w in caps for w in W4):labels.append((4,(e1,e2)));shapes.append((4,max(v),W4,Counter([e1,e2])))
 er=[];ee=[];lr=[];rrs=[];zero=np.zeros(ns,np.int32);xc=np.array(xx).T;yc=np.array(yy).T;zx=0*xc[0];zy=0*yc[0];kc=len(shapes);pieces=lambda rows,bs,rhs:(rows.append(bs),rhs)
 def eq(ph,vs,rh=0):er.append((ph,vs));ee.append(rh)
 def le(ph,vs,rh=0):lr.append((ph,vs));rrs.append(rh)
 for mode in (0,1,2):
  ixmax=10 if mode==2 else 9 if mode else 6;S=np.ones_like(X)if mode==2 else Y if mode else X;SH=[(j,t,wx,bb)for j,(t,ma,wx,bb)in enumerate(shapes) if ma<=ixmax];wkeys={k:v for k,v in caps.items()if max(k)<=ixmax}
  parts=defaultdict(Counter);ends=defaultdict(Counter);tris=defaultdict(Counter);st=Counter();sumw=zero.copy();tot=Counter();births=defaultdict(Counter);pb={}
  for jj,t,wx,bc in SH:
   if t==3:st[jj]=1
   for w,amt in wx.items():parts[w][jj]=amt;tot[jj]+=amt;births[w[0]][jj]+=amt
   for gg,val in bc.items():(tris if t==3 else ends)[gg][jj]+=val
  # O=raw wedge minus uses by triangles and chordless squares. O>=0, plus structural zero bins.
  for (g,j,z),cap in wkeys.items():
   row=parts[g,j,z];sumw+=cap;pb[g]=pb.get(g,0)+cap
   if mode==2 or (j in near and z in near and g!=0)or(j==0 and(z in near or mode)):
    eq(-cap,row);continue
   if g==0:
    # centered at p by any two p-neighbors; exact exterior witness with those same two colors
    dc=G[j][1];dd=G[z][1];ext=(1-S)*(dc*(dc-1)//2 if j==z else dc*dd)
    eq(ext-cap,row);continue
   if j==0: # X p endpoint with remote z, its sole common inner neighbor belongs to group g.
    A0=G[z][0]*(u==1)*G[g][1];eq(A0-cap,row);continue
   le(-cap,row)
  if mode==2:eq(zero,st,231)
  else:eq(np.r_[zero,zx if mode else -xc[1],-yc[1]if mode else zy],st)
  le(np.r_[sumw,zx if mode else -xc[3],-yc[3]if mode else zy],{j:-v for j,v in tot.items()})
  for j,z in ps:
   if max(j,z)>ixmax:continue
   ec=edge[j,z];tj=tris[j,z];nj=G[j][2];nz=G[z][2];mul=1+(j==z);(eq if mode==2 else le)(-ec,{v:mul*vv for v,vv in tj.items()})
   raw=zero.copy();C0=Counter()
   for g in H:
    if g>ixmax or (g,j,z)not in caps:continue
    raw+=caps[g,j,z];C0.subtract(parts[g,j,z])
   # Open pairs plus opposite-square pairs use disjoint nonedge pairs. Distinct outside witness capacity also holds.
   C1=C0.copy();C1.update(ends[j,z]);(eq if mode==2 else le)(mul*raw+ec,{t:mul*k for t,k in C1.items()},nj*(nz-(j==z)))
   dc=G[j][1];dw=G[z][1];ex=(1-S)*(dc*(dc-1)//2 if j==z else dc*dw);le(raw-ex,C0)
  if mode==2:continue
  # Lower budgets directly on 2*B_g, not on a sum over unrelated classes.
  degree=yh if mode else h;nS=44-b0 if mode else 36;A0=ad*(14-degree)if mode else U*np.maximum(0,10-degree)+R*(u==1)
  for j in H:
   if j==0 or j>ixmax:continue
   z,dz,_=G[j];g=degree*degree+degree-12-2*nS+A0;net=z*g+(1-S)*degree*dz;v0={a:2*vv for a,vv in births[j].items()}
   for ep in range(12):
    ph=z*np.maximum(0,g+ep*(14-degree))-(1-S)*np.maximum(0,ep-degree)*dz
    ph2=net+z*np.maximum(0,-g-ep*(14-degree))-(1-S)*np.maximum(0,degree-ep)*dz
    le(ph-2*pb.get(j,0),v0);le(ph2-2*pb.get(j,0),v0)
 def make(rows):
  al=[];rs=[];ks=[];vs=[]
  for j,(a,pr)in enumerate(rows):
   al.append(csr_matrix(a[None,:]if len(a)==n else np.r_[a,zx,zy][None,:]))
   for kk,v in pr.items():
    if v:rs.append(j);ks.append(kk);vs.append(v)
  return hstack([vstack(al),coo_matrix((vs,(rs,ks)),shape=(len(rows),kc),dtype=np.int32)],format='csr')
 E=vstack([hstack([E,csr_matrix((len(b),kc))]),make(er)],format='csr');L=vstack([hstack([L,csr_matrix((len(d),kc))]),make(lr)],format='csr');return E,np.r_[b,ee],L,np.r_[d,rrs]

def census(a,b0,de,bp,y=None,x=None,constructor=motifs):
 assert a in (0,1) and b0 in (0,1,2) and de in (0,1) and (a==0 and bp in (0,1,2) or a==1 and bp==0)
 if y is None:y=biggen(44-b0,1,False)
 if x is None:x=Xs(a)
 assert len(x)==(607 if a else 468)
 k0=4-b0;n=40+k0;tymin=3+de;ep=g42['edgeCap'](n,a);gain=4+k0-2*de
 yy=upper([w for w in y if w[0]<=ep and w[1]>=max(7,tymin+gain) and w[0]>=117+3*(4+k0)+de]);xx=upper([v for v in x if v[1]>=tymin and v[1]<=max(w[1]for w in yy)-gain and v[0]+3*(4+k0)+de<=max(w[0]for w in yy)])
 V=anti(4,a,b0,de,max(t[1]for t in yy),0,yy,xx,bp);w=constructor(V,xx,yy);return w,V[0].shape[1]

def main():
 db=json.loads((Path(__file__).parent/'prices.json').read_text());expect=[(5534,16281),(6468,1345),(6602,41469),(5475,15074),(6310,5642),(6422,22938)];y=biggen(44,1,False);x=Xs(0);seen=[]
 for de in range(2):
  for bp in range(3):
   ky=f'{de}/{bp}';w,n=census(0,0,de,bp,y,x);out=pricecheck(w,n,db[ky]);print('exact',ky,out,flush=True);seen.append(out)
 assert sorted(db)==sorted(f'{d}/{k}' for d in range(2)for k in range(3)) and seen==expect
 print('PASS all neutral disjoint',sum(v for v,m in seen),min(m for v,m in seen))
if __name__=='__main__':main()
