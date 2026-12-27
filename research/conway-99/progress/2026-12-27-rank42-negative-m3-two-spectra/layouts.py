from itertools import combinations,product,permutations
from collections import Counter
from math import comb
def enum():
 # Physical X vertices: z=0,v=1,b1=2,b2=3,a3=4,b3=5, antipodes 6,7. Fresh low U1..3 use 8..10; R3 uses 11, tender T uses 12, negative D uses 13, p=14.
 p=14;D=13;F0=[{0,1,2},{0,1,3},{0,4,5}];RNG=set(range(8));st=Counter()
 def fresh(u,poss,default):return [x for x in poss if u(x)]+[default]
 for w,x3 in product([4,5],[1,2]):
  F=F0+[{1,w,6,7}]
  color=[3,1,2,2,x3,3-x3,-1,-(x3 if w==4 else 3-x3)] # z separate, pos labels +1=alpha,+2=beta
  for anti in ([(0,0)]if w==4 else[(1,0),(0,1)]):
   s=[1,1,0,0,1,0,*anti]
   for R in [x for x in F[3]if not s[x]]:
    for us in range(256):
     U={j for j in RNG if us>>j&1}
     if R in U or len(U&F[3])!=1 or sum(s[j]for j in U)>3:continue
     uu=[len(U&y)for y in F]
     if any(q>2 for q in uu)or uu[0]+uu[1]<1:continue
     # U_i signs from the neutral repeated remote R.
     a,b=1-uu[0],1-uu[1];gcol=-color[R]
     if a==b==-1:continue
     u1opt=fresh(lambda j:color[j]==gcol and s[j]==a,U-{0},8);u2opt=fresh(lambda j:color[j]==gcol and s[j]==b,U-{0},9)
     for u1,u2 in product(u1opt,u2opt):
      if u1==u2:continue
      for su3 in (-1,0,1):
       sr3=1-uu[2]-su3
       if sr3 not in(-1,0,1):continue
       for u3 in fresh(lambda j:s[j]==su3,U-{0,u1,u2},10):
        for rr3 in fresh(lambda j:s[j]==sr3 and (u3>=8 or color[j]==-color[u3]),RNG-U-{0,R},11):
         if u3<8 and rr3<8 and color[u3]!=-color[rr3]:continue
         cL=({p,u1,R},{p,u2,R},{p,u3,rr3})
         if any((cL[i]&cL[j])-{p} for i,j in [(0,2),(1,2)]):continue
         isloc=(0 in U)
         for tc in [1,2]:
          # neutral other high point t equals U4 exactly when z remote.
          poss=(RNG-U if isloc else U)-F[3]-{0,u1,u2,u3,R,rr3}
          for t in fresh(lambda j:s[j]==0 and color[j]==tc,poss,12):
           u4=0 if isloc else t;C=list(cL)+[{p,0,t,D}]
           if any((C[i]&C[3])!={p}for i in range(3)):continue
           if any(len(C[i]&C[j])!=len(F[i]&F[j])or len(C[i]&F[j])!=len(C[j]&F[i])for i in range(4)for j in range(i+1)):continue
           ui=[u1,u2,u3,u4];allU=U|set(ui)
           sc={**dict(enumerate(s)),p:-1,t:0,D:-1,R:0,u1:a,u2:b,u3:su3,rr3:sr3}
           if len(allU)>10 or sum(sc[x]==1 for x in allU)>3 or sum(sc[x]==0 for x in allU)>6 or sum(sc[x]==-1 for x in allU)>1:continue
           if any((sc[ui[i]]==-1 and (sc[R if i<2 else rr3]!=0 or uu[i]!=2))for i in range(3)):continue
           cl={**dict(enumerate(color)),R:color[R],u1:gcol,u2:gcol,t:tc,D:3-tc}
           if u3<8:cl[rr3]=-color[u3]
           if rr3<8:cl[u3]=-color[rr3]
           # order of loops includes harmless multiplicity at an unlabeled fresh (u3,R3) color, which is left unconstrained.
           for kk in range(64):
            M=[[int(i==j==3)for j in range(4)]for i in range(4)];k0=0
            for i in range(3):
             for j in range(i+1):
              M[i][j]=M[j][i]=kk>>k0&1;k0+=1
            if any(sum(M[i])!=2-uu[i]for i in range(3)):continue
            if any(M[0][k]and M[1][k]for k in range(3)):continue
            if any(M[i][j]and ui[i]in F[j]for i in range(4)for j in range(4)):continue
            A=[frozenset((F[j]&allU)|{15+i for i in range(4)if M[i][j]})for j in range(4)]
            if any(len(z)!=2 for z in A)or len(set(A))!=4 or frozenset([15,16])in A:continue
            core=set.union(*C,*F);O=list(range(15,23));rC=[15+i for i in range(4)];rF=[19+i for i in range(4)]
            for nu in product((0,1),repeat=3):
             for order in (0,1):
              yes=set();no=set();err=False
              ed=lambda x,y:tuple(sorted((x,y)))
              for i in range(4):
               for j in range(i+1,4):no.update([ed(rC[i],rC[j]),ed(rF[i],rF[j])])
               for j in range(4):(yes if M[i][j]else no).add(ed(rC[i],rF[j]))
               for x in core:
                (yes if x in C[i]else no).add(ed(rC[i],x));(yes if x in F[i]else no).add(ed(rF[i],x))
              for x in core-{p}:(yes if x in allU else no).add(ed(p,x))
              for x,y in combinations(core,2):
               if sc[x]==sc[y]==1 or (sc[x]==sc[y]==-1 and p not in (x,y)):no.add(ed(x,y))
              def pair(box,edges):
               edges={ed(*z)for z in edges}
               for xx,yy in combinations(box,2):(yes if ed(xx,yy)in edges else no).add(ed(xx,yy))
              for i,j in enumerate(ui[:3]):pair(C[i],[(p,j)])
              pair(C[3],[(p,u4),(D,t if isloc else 0)])
              for i,bb in enumerate([2,3,5]):pair(F[i],[(bb,0 if nu[i]else [1,1,4][i])])
              pp=sorted(x for x in F[3]if sc[x]==1);nn=sorted(x for x in F[3]if sc[x]==0);pair(F[3],[(pp[0],nn[order]),(pp[1],nn[1-order])])
              if yes&no:continue
              vv=core|set(O);adj={x:{y for y in vv if y!=x and ed(x,y)in yes}for x in vv}
              if any(len(adj[x]&adj[y])>2-(ed(x,y)in yes)for x,y in combinations(vv,2)):continue
              if any(sum(sc.get(y,0)==1 for y in adj[x])>(0 if sc[x]==1 else 3 if sc[x]==-1 else 2)or sum(sc.get(y,0)==-1 or y in rF for y in adj[x])>(6 if sc[x]==1 else 1 if sc[x]==-1 else 4)for x in core):continue
              yield (w,x3,anti,R,us,a,b,su3,sr3,u1,u2,u3,rr3,t,tc,kk,nu,order), (C,F,allU,sc,cl,yes,no,adj)
def ckey(k,D):
 C,F,U,s,col,yes,no,G=D;R=k[3];u,v=k[9:11];ans=[]
 for a in(0,1):
  m={i:i for i in range(23)}
  if a:
   for i,j in ((2,3),(8,9),(15,16),(19,20)):m[i],m[j]=m[j],m[i]
  if R==7:m[6],m[7]=7,6
  def rem(x):return tuple(sorted(m[t]for t in x))
  ec=tuple(sorted((m[x],s[x])for x in s))
  ans.append((ec,tuple(sorted(rem(e)for e in yes)),tuple(sorted(rem(e)for e in no))))
 return min(ans)

def footprint_key(D,k):
 C,F,U,s,col,yes,no,G=D
 return(tuple(tuple(sorted(x))for x in C+F),tuple(sorted(s.items())),tuple(sorted(yes)),tuple(sorted(no)),k[3],k[9],k[10],sum(k[16][:2]))
def layouts():
 raw=0;nu=Counter();seeds={};present=set();rs=Counter()
 for k,D in enum():
  if k[3] in(4,5):continue
  raw+=1
  C,F,U,*_=D
  if sum(k[16][:2])!=1 or len(U&{0,1,2,3})!=1 or {k[9],k[10]}&F[3]or{2,3}&C[3]:continue
  nu[k[0]]+=1
  seeds.setdefault(footprint_key(D,k),(k,D))
 for k,D in seeds.values():
  ck=ckey(k,D)
  if ck in present:continue
  present.add(ck);rs['r0']+=1
  r,l,h,v=model(k,D,full=False)
  if not propg(r,l,h,v,D):continue
  rs['r1']+=1
  for tr in [x for x,sg in D[3].items()if sg==-1 and x!=14]+[44]:
   rs['r2']+=1
   r,l,h,v=model(k,D,tr)
   dd=propg(r,l,h,v,D)
   if dd:
    rs['r3']+=1
    yield k,D,dd,tr,r,l,h,v
 assert(raw,nu[4],nu[5],len(seeds),rs['r0'],rs['r1'],rs['r2'],rs['r3'])==(5528,1204,672,498,139,17,44,13)
