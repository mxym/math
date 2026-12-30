from domain import *
import subprocess
def run(j,left,num,lim):
 h=TSite(j);h.sel=np.loadtxt(f'surv-{j}.tab',int,ndmin=2);o=OData(h);words=np.loadtxt('ograph-%d.tab'%j,int)[:,1];h.ss=[s for s in h.ss if h.f[s[0]]@Wco%2];rd={a[0]:a for a in h.ss};ro=[np.flatnonzero((h.f==f).all(1))[0]for f in h.oo[:8]]
 g=subprocess.Popen(['./bipsd4',str(lim),str(j),str(left)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 rays={}
 for l in open(f'orays-{j}.tab'):
  a,m,n,*ls=map(int,l.split());rays[a,m]=ls
 ex={}
 for l in open(f'exmask-{j}.dat'):
  a=list(map(int,l.split()))
  if len(a)>15:ex[a[0]]=a[15:]
 rr=[int(np.flatnonzero((h.f==tt).all(1))[0])for tt in h.tr]
 op=open(f'bgsp-{j}-{left}-{lim}.log','w',buffering=1);n0=0;st=time.time();tot=[0]*5
 for ii,t in h.sel[left:left+num]:
  k=h.kernel(ii,t)
  if isinstance(k[0],str):continue
  v=o.viable(h,ii,t,k)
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
  x.extend([len(v),*words[v]])
  g.stdin.write(' '.join(map(str,x))+'\n');g.stdin.flush();ls=g.stdout.readline()
  if not ls:raise RuntimeError(g.poll())
  op.write(ls);ar=list(map(int,ls.split()));n0+=1;tot=np.array(tot)+ar[3:];print('PROG',ii,t,'mark',n0,*ar[2:],'cum',tot,round(time.time()-st,1),flush=True)
 g.stdin.close();assert g.wait()==0;print("TOTAL",tot.tolist(),flush=True);return tot
if __name__=='__main__':run(*map(int,sys.argv[1:]))
