
def findfields(G,ka,kb,ta,tb,word,ET,ET2,early=True):
 ap,an,bp,bn=word
 BP,BN=maps(ka,kb,ta,tb)
 w=ap|(an<<8)|relabel(bp,bn,ka,kb,ta,tb)
 A=G[:]+[w];A[:29]=[g|(1<<29) if w>>i&1 else g for i,g in enumerate(A[:29])]
 def can(i,j):
  if pc(A[i]&A[j])>=2:return False
  for z in bits(A[i]):
   if pc(A[z]&A[j]) >=2-(A[z]>>j&1):return False
  for z in bits(A[j]):
   if pc(A[z]&A[i]) >=2-(A[z]>>i&1):return False
  return True
 pa=[i for i in range(8)if i not in (0,ka)];pb=[i for i in range(8)if i not in (0,kb)]
 na=[i for i in range(8)if i!=ta];nb=[i for i in range(8)if i!=tb]
 AA=[list(range(8)),list(range(8,16))];BB=[BP,BN]
 def getdeg(rows,cols,BC):return [sum((A[r]>>j)&1 for j in BC)for r in rows]
 EP=[]
 for vs,vs2,mo,mo2,otherB,otherA in [(pa,pb,AA[0],BB[0],BN,AA[1]),(na,nb,AA[1],BB[1],BP,AA[0])]:
  ix=[mo[x]for x in vs]; jx=[mo2[x]for x in vs2]
  ww=list(zip(ix,getdeg(ix,jx,otherB)))
  dd=dict(zip(jx,getdeg(jx,ix,otherA)))
  # candidates with deg0 can be omitted. row ordering by number of admissible assignments helps
  R=[]
  for i,n in ww:
   P=[j for j in jx if dd[j] and can(i,j)]
   kb8=defpa if mo==AA[0]else defna
   choices=[jj for jj in combinations(P,n) if n!=2 or (1<<mo2.index(jj[0])|1<<mo2.index(jj[1]))in kb8]
   if not choices:return 0
   if n:R.append((i,choices))
  R.sort(key=lambda s:len(s[1]))
  EP.append((R,dd))
 ST['row_feasible']+=1
 vals=[]
 def go(t,k):
  if t==2:
   ST['complete_margins']+=1
   if any(pc(A[i]&w)!=1 for i in bits(w)):return False
   vals.append(tuple(A))
   return early
  R,dd=EP[t]
  if k==len(R):
   if any(dd.values()):return False
   if t==0:ST['first_half']+=1
   return go(t+1,0)
  i,opts=R[k]
  for jj in opts:
   if any(not dd[j]for j in jj):continue
   yes=True;done=[]
   for j in jj:
    if not can(i,j):yes=False;break
    A[i]|=1<<j;A[j]|=1<<i;dd[j]-=1;done.append(j)
   if yes and go(t,k+1):return True
   for j in done:A[i]^=1<<j;A[j]^=1<<i;dd[j]+=1
  return False
 go(0,0)
 return vals

def maps(ka,kb,ta,tb):
 BP=[0 if i==0 else ka if i==kb else 16+sum(k not in (0,kb)for k in range(i)) for i in range(8)]
 BN=[8+ta if i==tb else 22+sum(k!=tb for k in range(i))for i in range(8)]
 return BP,BN
def relabel(bp,bn,ka,kb,ta,tb):
 BP,BN=maps(ka,kb,ta,tb)
 return sum(1<<BP[i] for i in bits(bp))+sum(1<<BN[i]for i in bits(bn))
def oldcore(ka,kb,ta,tb,et1,et2):
 G=[0]*29
 def ed(a,b):G[a]|=1<<b;G[b]|=1<<a
 BP,BN=maps(ka,kb,ta,tb)
 for j in range(8):
  for i in bits(M[j]):ed(i,j+8);ed(BP[i],BN[j])
 for i,j in et1:ed(i,BN[j])
 for j,i in et2:ed(j+8,BP[i])
 return G
from itertools import combinations
from collections import Counter
ST=Counter()
M=(53,77,83,106,154,166,169,212); N=tuple(sum(1<<j for j,v in enumerate(M)if v>>i&1)for i in range(8))
def pc(x):return x.bit_count()
def pairs(a):return [1<<i|1<<j for i,j in combinations(range(8),2) if pc(a[i]&a[j])==1]
# P deficit pairs, N deficit pairs
defpa,defna=pairs(N),pairs(M)
def bits(a):return [i for i in range(a.bit_length()) if a>>i&1]
def table(SA,SB,RM,CM,DA,DB,e):
 # A columns of sign S_i (selected by B-private rows) and B columns of sign R_j (selected by A-private rows)
 # each A-private i sees B vertices of given sign: via fixed J and chosen e entries; reciprocal for each B j.
 ca=[i for i in range(8)if i not in SA]; cb=[i for i in range(8) if i not in SB]
 out={}
 inf=(1<<8)-1
 for inds in combinations([(i,j)for i in ca for j in cb],e):
  row=list(RM);col=list(CM)
  for i,j in inds:row[i]|=1<<j;col[j]|=1<<i
  if any(pc(row[i])>2 or (pc(row[i])==2 and row[i] not in DB) for i in ca):continue
  if any(pc(col[j])>2 or (pc(col[j])==2 and col[j] not in DA) for j in cb):continue
  ar2=[row[i]for i in ca if pc(row[i])==2];bc2=[col[j]for j in cb if pc(col[j])==2]
  if len(ar2)!=len(set(ar2)) or len(bc2)!=len(set(bc2)):continue
  ha=sum(1<<i for i in ca if pc(row[i])==2);hb=sum(1<<j for j in cb if pc(col[j])==2)
  da=sum(1<<i for i in ca if any(a==i for a,b in inds));db=sum(1<<j for j in cb if any(b==j for a,b in inds))
  # actual v sites at which other board is blind are all counted even when deletions impossible for other reasons
  n0=sum(not row[i]for i in ca)+sum(not col[j]for j in cb)
  ups=[pc(row[i]^RM[i])for i in ca]+[pc(col[j]^CM[j])for j in cb]
  L=sum(a*(a-1)//2 for a in ups)
  extra=sum(max(0,a-1)for a in ups) # improvement to 26-6e for nonisolates
  # Memoize sign-owned subtable incl high private vertices; only maximal blind count for exact same signature
  remA=tuple(aa for aa in DA if aa not in bc2);remB=tuple(bb for bb in DB if bb not in ar2)
  Aedges=[(pc(aa&da),aa)for aa in remA if not aa&(ha|sum(1<<s for s in SA))]
  Bedges=[(pc(bb&db),bb)for bb in remB if not bb&(hb|sum(1<<s for s in SB))]
  # parent pairs for each future p. For a given shore each budget-0 remaining pair is a distinct possible height-2 site.
  EA=(sum(cost==0 for cost,bb in Aedges),min([cost for cost,bb in Aedges]+[8]))
  EB=(sum(cost==0 for cost,bb in Bedges),min([cost for cost,bb in Bedges]+[8]))
  key=(ha,hb,L,extra,tuple(Aedges),tuple(Bedges),sum(1<<i for i in ca if not row[i]),sum(1<<j for j in cb if not col[j]),da,db,tuple(inds))
  out[key]=max(out.get(key,0),n0)
 return list(out.items())
def compute(e):
 out=Counter(); wanted=[];ns=0
 for ka in range(1,8):
  for kb in range(1,8):
   P=(0,ka);P2=(0,kb)
   def inter(a,b):return pc(N[a]&N[b])
   if inter(*P)+inter(*P2)>3:continue
   for ta in bits(N[0]&N[ka]):
    for tb in bits(N[0]&N[kb]):
     # J signs A P={0,ka}, N=ta. B P={0,kb}, N=tb.
     # rows A positive, columns B negative (positive v). RM for A-pos is subset of B-neg: mapped Jneg tb if A sees ta. CM for B-neg is subset of A-pos mapped if sees 0/kb in B.
     eq1=table(P,(tb,),[(1<<tb) if (N[i]>>ta&1) else 0 for i in range(8)],[((1<<0) if M[j]&1 else 0)|((1<<ka) if M[j]>>kb&1 else 0)for j in range(8)],defpa,defna,e)
     eq2=table((ta,),P2,[((1<<0) if M[i]&1 else 0)|((1<<kb) if M[i]>>ka&1 else 0) for i in range(8)],[(1<<ta) if N[j]>>tb&1 else 0 for j in range(8)],defna,defpa,e)
     for (a,b,L,extra,Ea,Eb,za,zb,da,db,et1),cost in eq1:
      for (c,d,L1,extra1,Ec,Ed,zc,zd,dc,dd,et2),cost1 in eq2:
       if any(M[j]&a for j in bits(c)) or any(M[j]&d for j in bits(b)):continue # A & B high2 sets independent. a A.P, c A.N,b B.N,d B.P
       cap=21-5*e-2-L-L1
       ea,eb,ec,ed=[(sum(i==0 for i,j in E),min([i for i,j in E]+[8]))for E in (Ea,Eb,Ec,Ed)]
       if cap<0:continue
       n=cost+cost1; w=24-6*e+extra+extra1
       worst=-100
       for ell in range(1,cap//3+1):
        # actual L/v high root count beyond J; each root high4 uses3, n0<=cap-3ell
        n0=cap-3*ell
        # t sum=6-dQ-dM; among the 6 T sites, at most n0 blind, hence dQ+dM<=n0 for each root
        if n0==0 and min(ea[0],eb[0],ec[0],ed[0])<ell:continue
        if sum(x[1]for x in (ea,eb,ec,ed))>n0:continue
        if n+2*ell-w>0:
         if e==3:
          G=oldcore(ka,kb,ta,tb,et1,et2)
          if not all(pc(g&G[j])<=2-(g>>j&1) for i,g in enumerate(G) for j in range(i)):continue
         words=[]
         for sa,ap in Ea:
          for sc,an in Ec:
           ac=[pc(N[i]&an) for i in bits(ap)];ac2=[pc(M[j]&ap)for j in bits(an)]
           if max(ac+ac2)>1:continue
           if any(t==0 and za>>i&1 for i,t in zip(bits(ap),ac)) or any(t==0 and zc>>j&1 for j,t in zip(bits(an),ac2)):continue
           for sd,bp in Ed:
            for sb,bn in Eb:
             if sa+sc+sd+sb>n0:continue
             bc=[pc(N[i]&bn) for i in bits(bp)];bc2=[pc(M[j]&bp)for j in bits(bn)]
             if max(bc+bc2)>1 or sum(ac)!=sum(bc):continue
             if any(t==0 and zd>>i&1 for i,t in zip(bits(bp),bc)) or any(t==0 and zb>>j&1 for j,t in zip(bits(bn),bc2)):continue
             if pc(N[0]&an)+pc(N[0]&bn)>2 or pc(N[ka]&an)+pc(N[kb]&bn)>2 or pc(M[ta]&ap)+pc(M[tb]&bp)>2:continue
             if e==3:
              wp=ap|(an<<8)|relabel(bp,bn,ka,kb,ta,tb)
              if any(pc(g&wp)>2-(wp>>i&1)for i,g in enumerate(G)):continue
             if e==3:ST['root_words']+=1
             if e==3 and not findfields(G,ka,kb,ta,tb,(ap,an,bp,bn),et1,et2):continue
             words.append((ap,an,bp,bn))
         def comp(x,y):return all(u!=v for u,v in zip(x,y)) and sum(pc(u&v)for u,v in zip(x,y))<=2
         if ell==1 and not words:continue
         if ell==2 and not any(comp(x,y)for x,y in combinations(words,2)):continue
         if ell==3 and not any(comp(x,y) and comp(x,z) and comp(y,z)for x,y,z in combinations(words,3)):continue
        worst=max(worst,n+2*ell-w)
       out[worst]+=1
       if worst>0 and len(wanted)<5:wanted.append((ka,kb,ta,tb,n,ea,eb,ec,ed,L,L1))
     ns+=1
 return ns,dict(out),wanted

if __name__=='__main__':
 n,d,examples=compute(3)
 print('templates',n,'worst-excess counts',sorted(d.items()),'30-site stages',sorted(ST.items()))
 assert n==44 and max(d)==0 and not examples
 assert ST['root_words']==25800 and ST['row_feasible']==11498 and ST['first_half']==12696 and ST['complete_margins']==0
