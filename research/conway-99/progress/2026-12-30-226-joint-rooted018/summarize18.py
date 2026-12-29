from joint18 import *
def feature(a):
 I=[x[0]for x in a[0]];A=[[0]*14 for _ in range(14)];k=0
 for j in range(14):
  for i in range(j):A[i][j]=A[j][i]=a[1][k];k+=1
 P=[i for i in range(14)if I[i]==1];N=[i for i in range(14)if I[i]==-1];h=len(P);m=sum(A[i][j]==3 for i in P for j in N)
 xa=sorted(A[i][j]==2 for i,j in combinations(P,2));xb=sorted(A[i][j]==1 for i,j in combinations(N,2))
 hh=tuple(sorted(sum(A[i][j]==1 for j in range(14))+int(I[A[i].index(3)]==1)for i in range(14)if I[i]==0))
 return h,m,sum(xa),sum(xb),hh
def run():
 srcs,K=both(); catalog={}; non=json.loads(Path('fullcl.map').read_text());keep={j for j,n,nf in (map(int,r.split())for r in Path('fullcl.keep').read_text().splitlines())};pref=defaultdict(list)
 for j,(i,ek)in enumerate(non):
  if j in keep:pref[i].append(ek)
 for i,(a,ss)in enumerate(srcs.items()):
  ar=sorted(ss);keyset={(int(j[0]==0),int(j[0]==2)) for j in ar};h,m,aa,ab,hh=feature(a)
  if i in pref:keyset|={ (sum(ar[i][0]==0 for i in ind),sum(ar[i][0]==2 for i in ind))for ind in pref[i]}
  # 1 double Q2 canonical view, recorded in arc families of joint18-surv.
  key=f'{h}{m}{aa}{ab}:'+''.join(map(str,hh));catalog.setdefault(key,set()).update(keyset)
 fr=defaultdict(set)
 for k,vs in catalog.items():fr[k.partition(':')[0]]|=vs
 print('by type',sorted(fr.items()),flush=True);Path('agg18view.json').write_text(json.dumps({k:sorted(v)for k,v in catalog.items()},separators=(',',':')))
if __name__=='__main__':run()
