from pathlib import Path
import runpy,json,hashlib,gzip,base64,sys
P=Path(__file__).resolve().parent
def groups(H,B,L,U,perms):
 n=len(H);assert n==16;ix={b:i for i,b in enumerate(B)};maps=[]
 for p in perms:
  assert sorted(p)==list(range(n))and all(H[i][j]==H[p[i]][p[j]]for i in range(n)for j in range(n));q=[]
  for i,b in enumerate(B):
   s=0;u=b
   while u:t=u&-u;s|=1<<p[t.bit_length()-1];u^=t
   j=ix[s];assert L[i]==L[j] and U[i]==U[j];q.append(j)
  maps.append(q)
 return maps
def components(B,maps,k=None):
 par=list(range(len(B)))
 def rt(a):
  while par[a]!=a:par[a]=par[par[a]];a=par[a]
  return a
 for m in maps:
  if k is not None and m[k]!=k:continue
  for i,j in enumerate(m):
   a=rt(i);b=rt(j)
   if a!=b:par[b]=a
 return [rt(i)for i in range(len(B))]
def main(PH,W):
 project=runpy.run_path(str(P/'projection.py'))['props'];orb=runpy.run_path(str(P/'orbit.py'));rig=runpy.run_path(str(P/'rigid.py'));simple=runpy.run_path(str(PH/'verify.py'))['check']
 ff=W/'left-16.json';assert hashlib.sha256(ff.read_bytes()).hexdigest()=='5cd40e03c83e07369acbb4ca945ffe1f42a8f985587f507defca822d0e901672'
 rows=json.loads(ff.read_text());prices=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('prices-*.b64')))));assert len(rows)==len(prices)==15
 nt=0;minprice=10**100;allcells=0;allvars=0;ordinary=0
 for ii,(s,m0)in enumerate(rows):
  hi,lo=map(int,s.split());g=hi<<64|lo;steps=prices[str(g)];ms=m0.split();closed=False;costs=[]
  for st in steps:
   assert not closed;G=orb['loadgraph'](g,' '.join(ms),16,project);H,B,L,U,*_=G;o=st[0]
   if o=='simple':
    terms,gap=simple(s,' '.join(ms),st[1],16);costs.append((terms,gap,0,0));ordinary+=1;closed=True;continue
   if o=='left':
    assert ii==8 and len(B)==st[1]==69
    a,v,t,gap=rig['check'](G,json.loads((P/'last-edge-flow.json').read_text()));assert (a,v,t)==(1706,1955,28);costs.append((t,gap,v,0));closed=True;continue
   A=groups(H,B,L,U,st[1]);mc=components(B,A)
   if o=='all':
    costs.append(orb['check'](G,None,st[2],mc));closed=True;continue
   assert o in ('cut','cover');tests=st[-1];covered=set()
   for k,w in tests:
    assert k in range(len(B))and mc[k]not in covered;costs.append(orb['check'](G,k,w,components(B,A,k)));covered.add(mc[k])
   if o=='cover':
    trg=st[2];S=[j for j in range(16)if trg>>j&1];assert len(S)==2 and H[S[0]][S[1]]<0 and set(mc[i]for i,b in enumerate(B)if b&trg==trg)<=covered;closed=True
   else:ms=[e for i,e in enumerate(ms)if mc[i]not in covered]
  assert closed;nt+=sum(z[0]for z in costs);minprice=min(minprice,*[z[1]for z in costs]);allvars+=sum(z[2]for z in costs);allcells+=len(costs);print('PASS direct',ii,'certificates',len(costs),'terms',sum(z[0]for z in costs),flush=True)
 print('PASS 15 direct diagrams -> 0; certificates/terms/min gap/column checks',allcells,nt,minprice,allvars)
if __name__=='__main__':main(*[Path(z).resolve()for z in sys.argv[1:3]])

