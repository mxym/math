// Allowed choices for the complete blind neighborhood of each blind.
// All 21 shore-to-blind exterior edge counts are exact given this one neighborhood.
#include <array>
static unsigned char allowWing[11][2048];
static vector<int> wings[11];
bool winginit(){
 int freq1[7];for(int i=0;i<7;i++){freq1[i]=6-2*pc(g[21+i]&DB);for(int tag:ll)freq1[i]-=tag>>i&1;}
 for(int b=0;b<11;b++){
  wings[b].clear();memset(allowWing[b],0,2048);
  U db=g[28+b]&DB;int k=pc(db),deg=14-2*k;int initial=(g[28+b]>>28)&2047;
  for(int s=0;s<2048;s++){if(pc(s)!=k||(s>>b&1)||(s&ban[b])||(s&initial)!=initial)continue;
   U N=db|(U(s)<<28);int Mj[28];bool yes=true;
   for(int i=0;i<28;i++){Mj[i]=2-int(g[i]>>(28+b)&1)-pc(g[i]&N);if(Mj[i]<0){yes=false;break;}}
   if(!yes)continue;
   for(int i=0;i<21;i++){int t=2*deg-Mj[i];for(U r=g[i];r;r&=r-1)t-=Mj[at(r)];if(t<0){yes=false;break;}}
   if(!yes)continue;
   yes=false;
   for(int sel=0;sel<(1<<ll.size());sel++){
    int cnt[7];copy(Mj+21,Mj+28,cnt);int nh=0;bool ok=true;
    for(int t=0;t<(int)ll.size();t++)if(sel>>t&1){if(pc(U(ll[t])&(db>>21))>=2){ok=false;break;}nh++;for(int p=ll[t];p;p&=p-1)cnt[at(p)]--;}
    for(int i=0;i<7;i++){if(cnt[i]<0||cnt[i]>freq1[i])ok=false;nh+=cnt[i];}
    int n0=60-(int)ll.size()-accumulate(freq1,freq1+7,0);
    if(ok&&0<=deg-nh&&deg-nh<=n0){yes=true;break;}
   }
   if(yes){wings[b].push_back(s);allowWing[b][s]=1;}
  }
  if(wings[b].empty())return false;
 }return true;
}

