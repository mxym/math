"""Complete off-z 18-flag transfer for W10 and W12. See README."""
from frames import *
def flagmaps():
 pos={x:i for i,x in enumerate(Hill)}
 acts=[[pos[img(g,x)]for x in Hill]for g in G]
 assert all(rank(g)==6 and sorted(a)==list(range(56))for g,a in zip(G,acts))
 maps={}
 for key,_ in reps():
  j,i,k=key
  start=(tuple(D[j]),(i,k))
  assert start not in maps
  maps[start]=(key,());q=[start]
  for flag in q:
   for j,p in enumerate(acts):
    h=tuple(tuple(sorted(p[i]for i in row))for row in flag)
    if h in maps:continue
    maps[h]=(key,maps[flag][1]+(j,));q.append(h)
 assert len(maps)==58520
 return maps
def transfer(R):
 maps=flagmaps();rows={}
 for key,(X,W,V,Z) in R.items():
  if len(W)not in (10,12):continue
  z,=Z; assert z not in X
  pairs=[(x,y)for x,y in combinations(X,2) if any(norm(add(x,y,u))==z for u in [1,-1])]
  counts=Counter((sum(not dot(p,x)for x in X),sum(not dot(p,x)for x,y in pairs))for p in P if not dot(z,p))
  print('SPECTRUM',key,len(W),sorted(counts.items()))
  if len(W)==10:assert counts=={(19,0):10,(16,0):90,(10,0):21}
  else:assert all(k!=10 and (k not in(19,16)or t>=2)for k,t in counts)
  B=basis(key[0]);Y={img(B,x)for x in X};q=img(B,z)
  assert Y<=set(Hill)
  seq=[]
  for n in P:
   if not dot(n,q)or sum(not dot(n,x)for x in Y)!=18:continue
   J=tuple(i for i,x in enumerate(Hill)if not dot(n,x))
   S=tuple(i for i in J if Hill[i]not in Y)
   k,word=maps[J,S]
   A=I
   for j in word:A=prod(G[j],A)
   C=prod(inv(A),B);L={img(C,x)for x in X}
   v=tuple(dot(P[k[0]],x)for x in zip(*C))
   h=mask(i for i,x in enumerate(Hill)if x not in L)
   assert h.bit_count()==10 and h&allcuts[k[0]]==mask(k[1:])
   assert norm(v)in V and dot(v,z)
   seq.append((P.index(norm(v)),k,h))
  assert set(p for p,k,h in seq)=={P.index(p)for p in V if dot(p,z)}
  print('FLAGS',key,len(seq),len({(k,h)for p,k,h in seq}))
  rows[key]=seq
 return rows
def run(rows):
 keys=sorted({(k,h)for seq in rows.values()for p,k,h in seq})
 bank=dict(reps());stats=Counter();rec=[]
 print('TASKS',len(keys),sum(len(bank[k])for k,h in keys),flush=True)
 for key,h in keys:
  K,D,U=physical(*key,bank[key])
  p=P[key[0]];r=p.index(1)
  A=sorted(x[:r]+x[r+1:]for i,y in enumerate(Hill)if not h>>i&1 and dot(p,y) for x in[sc(dot(p,y),y)])
  assert len(A)==28
  for j,B in enumerate(U):
   C,Z,cl=graph(A,B,K)
   assert len(cl)<45,(key,h,j,len(cl))
   stats[len(cl)]+=1;rec.append([key,h,j,len(C),len(Z),cl])
 print('HIST',sum(stats.values()),sorted(stats.items()))
 return rec
if __name__=='__main__':
 R=inputs();rows=transfer(R)
 rec=run(rows)
 assert len(rows)==7 and sum(map(len,rows.values()))==429
 assert len(rec)==1344 and max(len(q[-1])for q in rec)==39
 for f,data in [('flags.json',list(rows.items())),('joint.json',rec)]:
  raw=(json.dumps(data,separators=(',',':'))+'\n').encode()
  if Path(f).exists():assert Path(f).read_bytes()==raw
  else:Path(f).write_bytes(raw)
  print('OK',f,len(raw),sha256(raw).hexdigest())
 print('PASS')
