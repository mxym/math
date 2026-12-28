import argparse,json
from pathlib import Path
from collections import Counter
def main():
 p=argparse.ArgumentParser();p.add_argument('table',type=Path);p.add_argument('--source',type=Path);p.add_argument('--out',type=Path);q=p.parse_args()
 d=json.loads(q.table.read_text());old=[];new=[]
 for j in range(3):
  for i,slots in enumerate(d[str(j)]):
   for a,b,k in slots:
    if k!=2:continue
    old.append((j,i,a,b))
    if a>=2*j and b>=2*j:new.append((j,i,a,b))
 assert [sum(x[0]==j for x in old) for j in range(3)]==[13,10,4]
 assert [sum(x[0]==j for x in new) for j in range(3)]==[13,2,0]
 assert [(i,a,b) for j,i,a,b in new if j==1]==[(10,2,3),(34,2,3)]
 assert [(i,a,b) for j,i,a,b in new if j==0]==[(29,2,3),(36,2,3),(38,2,3),(39,2,3),(40,0,1),(40,2,3),(41,2,3),(42,2,3),(89,2,3),(93,2,3),(94,2,3),(95,2,3),(126,2,3)]
 print('PASS 13/10/4 -> 13/2/0; j1 rows 10 and 34 each with root 23')
 if q.source is not None:
  assert q.out is not None;s=q.source.read_text()
  h='attempts[2]++; U all';t='if(it<st||it>=en)continue;';assert s.count(h)==s.count(t)==1
  chk="""U agr=0,opp=0;
  for(int i=0;i<16;i++)if(match[i]>=0){
    if(i>=8 && match[i]>=8)agr|=bb(v[0][i]);
    if((i<8)!=(match[i]<8))opp|=bb(v[0][i]);
  }
  if(pc(agr)!=2||pc(opp)!=2||(g[0]&g[1]&agr)!=agr)return false;
  int p=tz(opp),q=tz(opp&(opp-1));if(!bit(k[p],q)||!bit(g[p],q))return false;
  """
  q.out.write_text(s.replace(h,chk+h).replace(t,'if(it<st||it>=en||t.k!=2)continue;'))
if __name__=='__main__':main()
