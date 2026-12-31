// All counts refer to old=39 named vertices. Unnamed are all 60 singletons.
long long cpstat[3]={};
int MM[39][39],TT[39][39];
U maskzero[39],m0[39],m1[39];
const U nearP=30ULL+(30ULL<<7)+(30ULL<<14),cenP=1ULL+(1ULL<<7)+(1ULL<<14);
bool setupcap(){
 for(int i=0;i<39;i++){maskzero[i]=0;for(int j=0;j<39;j++){MM[i][j]=rem(i,j);if(!MM[i][j])maskzero[i]|=1ULL<<j;if(MM[i][j]<0)return false;}}
 for(int i=0;i<39;i++){m0[i]=m1[i]=0;for(int j=0;j<39;j++){int t=2*MM[j][j]-MM[i][j];for(U a=g[i];a;a&=a-1)t-=MM[at(a)][j];if(t<0)return false;TT[i][j]=t;if(!t)m0[i]|=1ULL<<j;if(t==1)m1[i]|=1ULL<<j;}}
 return true;
}
vector<U> caprows(int m){
 U dm=U(m)<<21,allowed=(1ULL<<39)-1;for(U v=dm;v;v&=v-1)allowed&=~maskzero[at(v)];
 vector<U> bs[12];unsigned av=(allowed&BB)>>28;
 for(unsigned x=av;;x=(x-1)&av){bs[pc(x)].push_back(U(x)<<28);if(!x)break;}
 vector<U> out;int cc=pc(dm);for(int i=0;i<7;i++)for(int j=7;j<14;j++)for(int k=14;k<21;k++){
 U q=dm|(1ULL<<i)|(1ULL<<j)|(1ULL<<k);int ce=pc(q&cenP);if((q&~allowed)||ce>1)continue;
 for(U b:bs[1+cc+ce]){U v=q|b;bool ok=true;for(U x=v;x;x&=x-1)if(maskzero[at(x)]&v)ok=false;if(!ok)continue;U w1=0,w2=0;
 for(int u=0;u<39;u++){int p=pc(v&g[u])+int(v>>u&1);if(p>2){ok=false;break;}if(p<2)w1|=1ULL<<u;if(!p)w2|=1ULL<<u;}
 if(!ok)continue;for(U x=v;x;x&=x-1){int i=at(x);if((m0[i]&w1)||(m1[i]&w2)||((w1>>i&1)&&(m1[i]&w1&v))){ok=false;break;}}
 if(ok)out.push_back(v);
 }}return out;
}
void testcaps(){
 ++cpstat[0];if(!setupcap())return;++cpstat[1];
 int x=0,y=0;for(int m:ll){if((m&3)==3)x=m;if((m&12)==12)y=m;}assert(x&&y&&x!=y);
 auto a=caprows(x),b=caprows(y);if(a.empty()||b.empty())return;++cpstat[2];
 }
