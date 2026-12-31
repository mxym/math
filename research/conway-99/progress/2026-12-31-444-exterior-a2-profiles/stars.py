import itertools as it, collections as co
def mult(size,caps):
 def go(i,rem):
  if i==len(caps):
   if not rem:yield ()
   return
  for j in range(max(0,rem-sum(caps[i+1:])),min(caps[i],rem)+1):
   for tail in go(i+1,rem-j):yield (j,)+tail
 return go(0,size)
def setup(k,q,r):
 p=27-5*k//2-q;n=k-5-q;m=34-3*k+2*q;cnt=[];group=[];B=[];U=[];P=[];S=[];h=[];Y=[];act=[];isfar=[]
 def site(nn,g,a,signs,Pu,Us,H):
  if nn<1:return
  cnt.append(nn);group.append(g);B.append(int(g!=-2));S.append(signs);P.append(Pu);U.append(Us);h.append(H);Y.append([int(Pu>>i&1)-(Us>>i&1)-int(v<0) for i,v in enumerate(signs)]);act.append(a);isfar.append(g==-1)
 for g in range(3):
  for s in (-1,1):
   # axis excludes own group:g0 on groups1,2; g1 on0,2; g2 on0,1. choose f2=f1-f0
   sg=([0,s,s]if g==0 else [s,0,-s]if g==1 else [s,s,0])
   for a in (0,1):
    site(k//2 if a else (12-k)//2,g,a,sg,0,0 if a else 1<<g,[a if i==g else -1 for i in range(3)])
 site(q,-1,0,[0]*3,0,7,[0]*3)
 for g in range(3):site(n,-1,0,[0]*3,0,1<<g,[0 if i==g else 1 for i in range(3)])
 site(m,-1,0,[0]*3,0,0,[1]*3)
 for z in range(8):
  a=z.bit_count();pc=(20+3*p-r,8-2*p+r,p-r,r)[a]
  site(pc,-2,0,[0]*3,z,0,[2+(z>>i&1)for i in range(3)])
 assert sum(cnt)==99
 return cnt,group,B,U,P,S,h,Y,act,isfar
def stars(k,q,r):
 cnt,group,B,U,P,S,h,Y,act,isfar=setup(k,q,r);nt=len(cnt);bi=[j for j in range(nt)if B[j]];zi=[j for j in range(nt)if not B[j]];far=[j for j in bi if isfar[j]]
 seg=[]
 for j in range(0,12,2):seg.append([j,j+1])
 # first 12 types group,sign,activity, both classes nonempty
 for x in range(nt):
  zd=8 if B[x]else 4;bd=14-zd
  shape=[(h[x][i],h[x][i]) if not S[x][i]else (0,4) if S[x][i]>0 else (4,0)for i in range(3)]
  # solve signed six-cell marginals. Segment order group0(-,+), group1(-,+), group2(-,+).
  sh=[]
  for a in range(5):
   # use totals to fix each group's size; on B-far stations the three individual group totals are fixed as well
   st=[sum(rg)for rg in shape];dg=[sum(st)//2-v for v in st]
   poss=[]
   # Enumerate remaining sign allocation into each group (only master index a needed)
   for b in range(dg[1]+1):
    for c in range(dg[2]+1):
     t=(a,dg[0]-a,b,dg[1]-b,c,dg[2]-c)
     if min(t)<0 or sum(t)>bd:continue
     if all(tuple(sum(t[j]for j in range(6)if S[seg[j][0]][i]==z)for z in (1,-1))==shape[i] for i in range(3)):sh.append(t)
  zbank=co.defaultdict(list)
  for zj in mult(zd,[cnt[j]-(j==x)for j in zi]):
   pv=tuple(sum(v for v,j in zip(zj,zi)if P[j]>>i&1)for i in range(3))
   if any(P[x]>>i&1 and pv[i]or pv[i]>(0 if P[x]>>i&1 else 2 if group[x]==-2 else 4)for i in range(3)):continue
   # Adjacent to p_i at most one if height1; sites of each seven-negative core have positive degree 3 or 4.
   if any((U[x]>>i&1 and pv[i] not in (3,4)) or (h[x][i]==1 and pv[i]>1)for i in range(3)):continue
   zbank[pv].append(zj)
  out=[]
  for t in sh:
   kn=bd-sum(t);fopts=list(mult(kn,[cnt[j]-(j==x)for j in far]))
   for sd in it.product(*(list(mult(s,[cnt[j]-(j==x)for j in cell]))for s,cell in zip(t,seg))):
    zflat=sum(sd,());ud0=[sum(zflat[j] for j in range(12)if (U[j]>>i)&1)for i in range(3)]
    for ff in fopts:
     ud=[ud0[i]+sum(v for v,j in zip(ff,far)if U[j]>>i&1)for i in range(3)]
     pv=tuple(ud[i]+shape[i][1]-2-4*Y[x][i]for i in range(3))
     if pv not in zbank:continue
     br=zflat+ff
     # same B-star with fixed P_i-neighbor counts but allow independent Z multiplicities for now.
     out.append((br,pv))
  yield x,list(set(out)),zbank
