from pathlib import Path
import sys
p=Path(__file__).with_name('source.py')
PUBLIC=Path(sys.argv[2]).resolve()
sys.argv=[sys.argv[0],sys.argv[1],sys.argv[3]]
s=p.read_text()
s=s.replace('basis=[]','basis=[];SRCROWS=[]').replace('  if d:R.append([w//d for w in [z[i]for i in range(len(O))]])','  if d:R.append([w//d for w in [z[i]for i in range(len(O))]])')
s=s.replace(' Er=[]\n for a in range(0,len(R),150):',' Er=[]\n SRCROWS.extend(R)\n for a in range(0,len(R),150):')
s=s.replace("targets=[sel(2,32,lambda d,e:(d,e)==(8,8)),sel(2,32,lambda d,e:d==8)]","targets=[sel(4,44,lambda d,e:d==16) if s==22 else add0(sel(2,32,lambda d,e:(d,e)==(8,8)),sel(4,44,lambda d,e:(d,e)==(16,16)))]")
s=s.replace('targets=[','def add0(a,b):\n a=a.copy()\n for k,v in b.items():a[k]+=2*v\n return a\ntargets=[',1)
s+="""
target=[targets[0][i]for i in range(len(O))]
U,k=Q(SRCROWS).transpose().rref()
pivs=[next(j for j in range(len(SRCROWS))if U[i,j])for i in range(k)]
D0=[SRCROWS[j]for j in pivs]
W,r=Q([list(a)+[v]for a,v in zip(zip(*D0),target)]).rref()
assert r==k and all(W[i,j]==(i==j)for i in range(k)for j in range(k))
terms=[(pivs[i],str(W[i,k]),D0[i])for i in range(k)if W[i,k]]
Path(sys.argv[2]).write_text(json.dumps({'s':s,'orbits':O,'rows':len(SRCROWS),'rank':k,'target':target,'terms':terms},separators=(',',':')))
print('EXACT',s,len(O),len(SRCROWS),k,len(terms),flush=True)
"""
exec(compile(s,str(p),'exec'),{'__file__':str(p),'PUBLIC':PUBLIC})
