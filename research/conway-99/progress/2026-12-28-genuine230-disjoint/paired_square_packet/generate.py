from pathlib import Path
from itertools import permutations
import json,argparse
root=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser();p.add_argument('original',type=Path,help='directory with published rooted_join.cpp, rooted_join.json and rooted_population.json');p.add_argument('--out',type=Path,default=Path('.'));a=p.parse_args();dst=a.out;src=a.original
 r=json.loads((src/'rooted_join.json').read_text());d=json.loads((src/'rooted_population.json').read_text());ans=set()
 for j in (0,1):
  for i,slots in enumerate(r[str(j)]):
   n,z,_=d[str(j)][i]
   for h,k,t in slots:
    if t!=2 or min(h,k)<2*j:continue
    for x in permutations((h,k)):
     for y in permutations(set(range(4))-set(x)):
      shift=x+y
      def ty(p):return sum(1<<shift[q] for q in range(4) if p>>q&1)
      ans.add((j,i,tuple(n[ty(s)] for s in range(16)),tuple(z[ty(s)] for s in range(16))))
 with (dst/'work_oprow.dat').open('w') as f:
  for j,i,n,z in sorted(ans):print(j,i,*n,*z,file=f)
 s=(src/'rooted_join.cpp').read_text()
 def rp(k,h):
  nonlocal s
  assert s.count(k)==1
  s=s.replace(k,h)
 rp('struct Join{','struct OD{int j,i,n[16],z[16];};std::vector<OD> ops;long long duo[10];\nstruct Join{')
 rp('attempts[2]++; U all','''U agr=0,opp=0;
 for(int i=0;i<16;i++)if(match[i]>=0){if(i>=8&&match[i]>=8)agr|=bb(v[0][i]);if((i<8)!=(match[i]<8))opp|=bb(v[0][i]);}
 if(pc(agr)!=2||pc(opp)!=2||(g[0]&g[1]&agr)!=agr)return false;
 int p=tz(opp),q=tz(opp&(opp-1));if(!bit(k[p],q)||!bit(g[p],q))return false;
 attempts[2]++; U all''')
 rp('attempts[3]++;return true;',(root/'paired.inc').read_text()+'attempts[3]++;return true;')
 rp('if(it<st||it>=en)continue;','if(it<st||it>=en||t.k!=2||t.j!=1)continue;')
 rp('ios::sync_with_stdio(false);','FILE* fin=fopen("work_oprow.dat","r");assert(fin);OD O;while(fscanf(fin,"%d%d",&O.j,&O.i)==2){for(int&x:O.n)fscanf(fin,"%d",&x);for(int&x:O.z)fscanf(fin,"%d",&x);ops.push_back(O);}fclose(fin);ios::sync_with_stdio(false);')
 (dst/'board.cpp').write_text(s)
if __name__=='__main__':main()
