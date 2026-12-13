from check import *
def vsetup(L):
 s={i:t for i,t,k,*_ in json.loads(Path(str(L)+'.json').read_text())if k=='liveB'}
 pts=getrows(L)[0]
 for i,p,rows in json.loads(Path('sync-'+str(L)+'.json').read_text())[1]:
  for erow in rows:yield i,p,pts,list(map(int,s[i])),erow
def problem(pts,rho,E):
 pivot=[]
 for i,p in enumerate(pts):
  if E[i]in(1,4)and rk([pts[x]for x in pivot]+[p])>len(pivot):pivot.append(i)
 if len(pivot)<5:pivot=[]
 flex=[i for i,e in enumerate(E)if e in (1,3,4)and i not in pivot]
 extra=[i for i,e in enumerate(E)if e==3]
 forced=sum(1<<j for j,i in enumerate(flex)if E[i]==3)
 M=[odd[pts[i]]for i in flex]
 _,K=basis([list(v)+[0]for v in zip(*M)])
 tests=[x for x in Y if 1<=sum(x)<=2 and max(x)==1]
 assert len(tests)==15
 # baseline m0, for the centered symmetric exception
 zero_map={0:[0,0],1:[None,2,-2],3:[0],4:[None,-4],9:[3]}
 a=[zero_map[t][r] for t,r in zip(E,rho)]
 A=[[dot(p,y)**2%3 for p in pts]for y in tests]
 b=[sum(i*j for i,j in zip(a,row))for row in A]
 assert all(z%3==0 for z in b)
 Z=[[row[j]for j in extra]for row in A]
 _,kern=basis([[z[i]for z in Z]+[0]for i in range(len(extra))])if extra else (None,[[int(i==j)for j in range(15)]for i in range(15)])
 guard=[]
 for m in kern:
  row=[-rho[i]*dot(m,[w[i] for w in A])%3 for i in flex]
  pos,neg=[sum(1<<i for i,v in enumerate(row)if v==k)for k in (1,2)]
  val=-sum(y*(x//3)for y,x in zip(m,b))%3
  guard.append((pos,neg,val))
 return K,forced,guard,pivot,flex,extra

def bit(v):return tuple(sum(1<<i for i,t in enumerate(v)if t==j)for j in (1,2))
def encode(item):
 i,p,P,rho,E=item
 assert set(zip(rho,E))<={(0,0),(0,3),(0,9),(1,1),(1,4),(2,1)}
 K,f,g,piv,flex,extra=problem(P,rho,E)
 assert len(flex)<64 and len(K)<=18
 return K,f,g,piv,flex,extra
def run():
 subprocess.run(['g++','-std=c++17','-O3','-mpopcnt','-o','trial','phase.cpp'],check=True)
 for L in orbits():
  items=list(vsetup(L));count=Counter();out=[];spec=[]
  for j,item in enumerate(items):
   K,f,g,piv,flex,extra=enc=encode(item);spec.append(enc)
   count[len(piv),len(K),len(extra),len(g)]+=1
   out.append((j,len(K),f,len(g)));out.extend(bit(v)for v in K);out.extend(g)
  pack=('\n'.join(' '.join(map(str,t))for t in out)+'\n').encode()
  print('INPUT',L,len(items),sha256(pack).hexdigest(),sorted(count.items()),flush=True)
  answer=subprocess.check_output(['./trial'],input=pack)
  print('OUTPUT',L,len(answer),sha256(answer).hexdigest(),flush=True)
  Path(str(L)+'.out').write_bytes(answer)
  j=0;current=[];alive=[];stats=Counter()
  for ln in answer.decode().splitlines():
   tag,*T=ln.split()
   if tag=='KEEP':current.append(list(map(int,T)));continue
   assert tag=='END'
   num,all_,passed,ok=map(int,T)
   K,f,g,piv,flex,extra=spec[j]
   i,p,P,rho,E=items[j]
   assert j==num and all_==3**len(K) and len(current)==len(set(map(tuple,current)))==ok
   a=int(''.join(map(str,E)))
   print('TEST',L,j,i,p,a,len(K),len(extra),len(g),all_,passed,ok)
   if ok:alive.append([j,i,current])
   stats['all']+=all_;stats['odd']+=passed;stats['even']+=ok;stats['live']+=int(bool(ok))
   current=[];j+=1
  assert j==len(items)and not current
  print('TOTAL',L,stats,flush=True)
 print('PASS')
if __name__=='__main__':run()
