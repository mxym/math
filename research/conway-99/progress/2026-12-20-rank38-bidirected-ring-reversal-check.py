import sys,json,pathlib
p=pathlib.Path(__file__).with_name('2026-12-20-rank38-bidirected-ring-reversal-receipt.json')
expected=json.loads(p.read_text());out=[]
for f in sys.argv[1:]:
 for l in open(f):
  if not l.startswith('XCAP '):continue
  _,i,j,m,h,n,N,s,ms=l.split();g=[int(k) for k in s.split('/')];assert int(m)==1 and int(n)==int(N)==1199 and len(g)==5 and sum(g)==1199 and g[-2:]==[0,0];out.append([int(i),int(j),int(h),*g[:3]])
assert sorted(out)==expected and [r[0]for r in expected]==list(range(1199));print(len(out),[sum(x[j]for x in out)for j in [3,4,5]])
