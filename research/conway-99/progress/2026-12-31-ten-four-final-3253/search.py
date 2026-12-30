from domain import *
from collections import defaultdict
import subprocess
def run(j,left,num,lim,stage,pending=None):
 h=TSite(j);h.sel=np.loadtxt("surv-%d.tab"%j,int,ndmin=2);o=OData(h);words=np.loadtxt('ograph-%d.tab'%j,int)[:,1];h.ss0=h.ss.copy();h.ss=[s for s in h.ss if h.f[s[0]]@Wco%2];rd={a[0]:a for a in h.ss};ro=[np.flatnonzero((h.f==f).all(1))[0]for f in h.oo[:8]]
 name=f"s{stage}-{left}-{num}";outname=name+".ledger"
 g=subprocess.Popen(['./jointflow4',str(lim),str(j),name],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
 rays={}
 for l in open(f'orays-{j}.tab'):
  a,m,n,*ls=map(int,l.split());rays[a,m]=ls
 ex={}
 for l in open(f'exmask-{j}.dat'):
  a=list(map(int,l.split()))
  if len(a)>15:ex[a[0]]=a[15:]
 # Fixed 24 other wing tips, every admissible 35-root row bank (base masks plus odd-wing bits).
 xr=[s for s in h.ss0 if s[1] and not (h.f[s[0]]@Wco)%2]
 opair={}
 for r,n,c,dt,mask,un,q0,q1,rev in xr:
  oo=defaultdict(set)
  for m in ex[r]:
   om=(m>>8)&255;fm=m>>16;ta=(om.bit_count()+(fm&3).bit_count())//2
   oo[fm,ta,(om&h.pos).bit_count()].add(om)
  ps=[]
  for (ft,ta,hp) in dt:
   for ow in oo[int(ft)&2047,int(ta),int(hp)]:ps.append((int(ft),ow))
  opair[r]=np.array(sorted(set(ps)),int).reshape(-1,2)
 rr=[int(np.flatnonzero((h.f==tt).all(1))[0])for tt in h.tr]
 portinfo=[]
 yroles=np.vstack([h.fn,h.oo[:8]]);E=tw.united(j,0)[0][3];ixr=[int(np.flatnonzero((h.f==f).all(1))[0])for f in yroles]
 for r0,v0 in zip(ixr,yroles):
   rr0=[]
   for rr1,n,c,dt,mask,un,q0,q1,rev in xr:
    if not(E[r0,rr1]&2):continue
    vv=h.f[rr1];ct=int(np.flatnonzero(vv[:4]==-1)[0]);bt=int(np.flatnonzero(vv[4:8]==-1)[0]);lf=int(bit(vv[8:]<0))
    if v0[4+bt]<0 and (not (v0[:4]==-1).any() or v0[bt]==-1 or ct==bt):continue
    rr0.append((ct,bt,lf,n))
   portinfo.extend([len(rr0),*[v for a in rr0 for v in a]])
 op=open(outname,'w',buffering=1);n0=0;st=time.time();tot=[0]*5
 for ii,t in h.sel[left:left+num]:
  if pending is not None and (ii,t) not in pending:continue
  k=h.kernel(ii,t)
  if isinstance(k[0],str):continue
  v=o.viable(h,ii,t,k)
  if pending is not None:v=v[np.isin(words[v],list(pending[ii,t]))]
  if not len(v):print(ii,t,0,0,0,0,0,0,file=op,flush=True);continue
  tag,avail=h.process(ii,t,1)
  if tag!='states':print(ii,t,len(v),0,0,0,0,0,file=op,flush=True);continue
  C=k[0];iv=C@(h.wn==-2);target=2*(iv-4-2*h.wn)+C[:,8]+C[:,9];x=[int(ii),int(t),*target[8:],*bit(C),*h.g.ravel(),*h.fn[8:].ravel(),*h.oo[:8].ravel()]
  A=h.T[h.gs[ii]];tx,xx=h.tv[t],h.tx[t];qs=[]
  for a in range(11):qs.append(rays[a,int(h.gs[ii,a])])
  for a in range(8):
   mm=int(bit(tx[:,a]));dg=int(xx[a].sum());ls=[]
   for x1 in ex[rr[a]]:
    oy=(x1>>8)&255;tau=((x1>>8)&1023).bit_count()//2;hp=(oy&h.pos).bit_count()
    if x1>>16==mm and hp-tau==dg:ls.append(oy)
   qs.append(sorted(set(ls)))
  for u in qs:x.extend([len(u),*u])
  for rr1 in ro:
   r,n,c,dt,mask,un,q0,q1,rev=rd[rr1];ac=avail[rr1];w=int(np.flatnonzero(h.f[rr1,:4]<0)[0]);rng=sorted(set((int(mask[i]>>8),int(((5*dt[i,1]+dt[i,2])*4+((mask[i]>>8)&3))))for i in ac));x.extend([rr1,w,int(h.f[rr1]@Wco),len(rng),*[z for q in rng for z in q]])
  # keep exact 27-root alone incidence/PSD admissible proposals (no outer graph assumed)
  x.extend(portinfo)
  if stage==1:x.append(0)
  else:
   h.ss=xr;tt,slots=h.process(ii,t,1);h.ss=[rd[r1] for r1 in ro]
   if tt!='states':print(ii,t,len(v),0,0,0,0,0,file=op,flush=True);continue
   x.append(len(xr))
   for r,n,c,dt,mask,un,q0,q1,rev in xr:
    ac=slots[r];ftok=np.unique(dt[ac,0]);p0=opair[r];p1=p0[np.isin(p0[:,0],ftok)]
    # each p1 may include extra tau/h from same FT; exmask compatibility enforces independently.
    x.extend([r,n,*h.f[r],len(p1),*p1.ravel()])
  x.extend([len(v),*words[v]])
  g.stdin.write(' '.join(map(str,x))+'\n');g.stdin.flush();ls=g.stdout.readline()
  if not ls:raise RuntimeError(g.poll())
  op.write(ls);ar=list(map(int,ls.split()));n0+=1;tot=np.array(tot)+ar[3:];None
 g.stdin.close();assert g.wait()==0;op.close()
 P0=defaultdict(set)
 for line in Path(name+".pending").read_text().splitlines():
  i,t,w,r,n=map(int,line.split());assert w not in P0[i,t] and r in(-1,1);P0[i,t].add(w)
 assert sum(map(len,P0.values()))==tot[2]+tot[3]
 if pending is not None:
  assert sum(map(len,pending.values()))==sum(int(ln.split()[2])for ln in Path(outname).read_text().splitlines()),"no residual is silently dropped"
 return [int(x)for x in tot],dict(P0)
