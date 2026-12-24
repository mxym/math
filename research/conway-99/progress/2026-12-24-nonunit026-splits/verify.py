from fractions import Fraction as f
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def inv(m):
 n=len(m);h=[list(r)+[f(i==j)for j in range(n)]for i,r in enumerate(m)]
 for i in range(n):
  t=h[i][i];h[i]=[x/t for x in h[i]]
  for j in range(n):
   if j!=i:h[j]=[x-h[j][i]*y for x,y in zip(h[j],h[i])]
 return [r[n:]for r in h]
def calc(e):
 k=22-4*e; nD=1+e; dim=42-e
 # U=<q,P e_i(,P e_j)>; C on R.
 M=[[f(26),f(2)]+([-f(2)]if e else[]),[f(2),f(4,9)]+([-f(8,63)]if e else[])]
 if e:M.append([-f(2),-f(8,63),f(4,9)])
 M=inv(M)
 def col(x,i,j):return [f(x),f(1-9*i,63)]+([f(1-9*j,63)]if e else[])
 classes=[(6 if e else 0,1,0,1),(3 if e else 10,1,0,0),(6 if e else 8,-1,1,0),(3 if e else 4,-1,0,0)]
 if e:classes += [(6,0,1,0),(6,0,0,1),(1,0,1,1)]
 else:classes += [(6,0,1,0)]
 def pay(v,w):return sum(v[i]*M[i][j]*w[j]for i in range(len(v))for j in range(len(w)))
 if e:
  # Pj, Pfar, Ni, Nfar. Four cross cells each have six edges.
  target={(0,2):6,(0,3):6,(1,2):6,(1,3):6,(2,4):6,(3,4):6,(0,5):6,(1,5):6,(4,5):6}
 else:
  # group0 empty; Pf,Q_i,O_other+, actual 40 cross and four negatives.
  target={(1,2):20,(1,3):20,(2,2):1,(2,3):2,(3,3):1,(2,4):6,(3,4):6}
 valid=[i for i,(cnt,*rest)in enumerate(classes)if cnt]
 rows=[[f(dim)]];mind=[f(23,2)]
 for i in valid:
  z,x1,ip,jp=classes[i];v=col(x1,ip,jp);alpha=f(4,9)-pay(v,v)
  rows[0].append(z*alpha)
 for i in valid:
  z,x1,ip,jp=classes[i];v=col(x1,ip,jp);alpha=f(4,9)-pay(v,v);row=[z*alpha];mind.append(f(z,4) if i<4 else f(0))
  for j in valid:
   w,*au=classes[j];u=col(*au);a=pay(v,u);ed=target.get(tuple(sorted([i,j])),0)*(2 if i==j else 1)
   count=z*w-(z if i==j else 0)
   row.append((z*alpha**2 if i==j else 0)+ed*(f(-8,63)-a)**2+(count-ed)*(f(1,63)-a)**2)
  rows.append(row)
 rowsinv=inv(rows);theta=sum(mind[i]*rowsinv[i][j]*mind[j] for i in range(len(mind)) for j in range(len(mind)))
 assert theta==[f(2991074775963,455251139068),f(2725420027,401241088)][e]
 # Per endpoint red degree <=12. The split graph with 2-lift C4-free has common degree <=2.
 old=250//(theta-f(9,4));survive=[]
 for n in range(1,1+old):
  z=(theta-f(9,4))*n-130 # ten times a lower bound for mean red degree
  if z<=5 or z*(z-10)<=200*(n-1):survive.append(n)
 assert old==[57,55][e] and max(survive)==[55,51][e]
 print('PASS',e,'traces',len(rows),'price',str(theta),'hard cap',max(survive))


calc(0);calc(1)