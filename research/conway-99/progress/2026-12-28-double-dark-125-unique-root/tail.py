from itertools import combinations
def bits(m):
 while m:q=m&-m;yield q.bit_length()-1;m-=q
def unpack(line):
 a=list(map(int,line.split()[1:]));n=a[0];H=a[1:1+n];a=a[1+n:];I=[]
 for s in range(2):
  p,q,x,sw=a[:4];src=a[4:20];r=a[20:20+n];ds=a[20+n:20+2*n];I.append((p,q,x,sw,src,r,ds));a=a[20+2*n:]
 assert not a;return H,I
def columns(H,I,G):
 n=len(H);ALL=(1<<n)-1;R=G['row'];pop=G['pop'];mask=[];ordinary=[];natives=[];pos=[];neg=[];known=[]
 for p,q,x,sw,src,rs,ds in I:
  M=[sum(1<<i for i,k in enumerate(rs)if k==t)for t in range(10)];mask.append(M);ns=sum(1<<i for i in src);ordinary.append(ns);natives.append([sum(1<<src[i]for i in bits(m))for m in G['res']])
  pos.append(sum(1<<i for i,d in enumerate(ds)if d==1));neg.append(sum(1<<i for i,d in enumerate(ds)if d==-1));assert neg[-1].bit_count()==7;known.append([[(r&m).bit_count()for m in M]for r in H])
 sat=[sum(1<<j for j in range(n)if j!=i and (H[i]&H[j]).bit_count()==2-(H[i]>>j&1))for i in range(n)]
 u=ALL&~(ordinary[0]|ordinary[1]);com=ordinary[0]&ordinary[1];subs=[];z=u
 while True:
  subs.append(z)
  if not z:break
  z=(z-1)&u
 words=[]
 for a in natives[0]:
  for b in natives[1]:
   if (a^b)&com:continue
   for v in subs:
    m=a|b|v;ids=tuple(bits(m))
    if len(ids)>14 or any(sat[j]&m for j in ids)or any((h&m).bit_count()>2-(m>>i&1)for i,h in enumerate(H)):continue
    c=(m>>10&1)+(m>>11&1)
    for d in (0,1):
     dd=(d,c-d)
     if dd[1]not in(0,1):continue
     for s,(p,q,x,sw,src,r,ds)in enumerate(I):
      pp=m>>p&1;qq=m>>q&1;aa=qq-pp;t=dd[sw]-(m>>x&1);w=aa-2*t;F=aa-t
      if abs(w)!=abs(aa) or abs(F)>1:break
      k=2 if pp and qq else (3 if w==1 else 4)if pp else (5 if w==1 else 6)if qq else 9
      if r.count(k)>=pop[k]or k!=9 and any((m&v).bit_count()>cc for v,cc in zip(mask[s],R[k])):break
      if any(r[i]!=9 and known[s][i][k]>=R[r[i]][k]for i in ids):break
      if dd[s] and any((H[i]&pos[s]).bit_count()>=(H[i]&neg[s]).bit_count()+2-4*ds[i]for i in ids):break
      t=(m&neg[s]).bit_count()
      if t>(4 if dd[s]else 3)or (m&pos[s]).bit_count()>t+2-4*dd[s]:break
     else:words.append(m)
 return words
def rows(H):
 tags=[0];rhs=[99-len(H)]
 for i,h in enumerate(H):
  tags.append(1<<i);rhs.append(14-h.bit_count())
  for j in range(i):tags.append((1<<i)|(1<<j));rhs.append(2-(h>>j&1)-(h&H[j]).bit_count())
 return tags,rhs
def check(line,price,G):
 H,I=unpack(line);qs=columns(H,I,G);ts,r=rows(H);n,g,vy=price;assert len(qs)==n and len(dict(vy))==len(vy)and all(0<=i<len(ts)and type(v)is int for i,v in vy)
 assert -sum(r[i]*v for i,v in vy)==g>0
 a=[(ts[i],v)for i,v in vy];assert min(sum(v for t,v in a if q&t==t)for q in qs)>=0;return n,g
