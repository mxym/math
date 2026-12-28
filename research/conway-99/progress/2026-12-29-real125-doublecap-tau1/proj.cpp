#define main old_main
#include "mother.cpp"
#undef main
struct Proj{
 M a,ban={};U red=4095ull<<13,blue=4095ull<<25,L,R,pm=(31u<<3),qm=(31u<<8);
 int pile[36]={},cell[36][36],ls[36][12],rr[37][37],pr[37],sy[37][37],n=0;vector<int>b;vector<vector<pair<int,int>>> cols; vector<pair<int,U>>labs;
 int C;bool balance=true;int row(int x){b.push_back(x);return n++;}
 int cost(int i,int j){return 2-int(a[i]>>j&1)-pc(a[i]&a[j]);}
 int cntGrp(U m,int z,int k){U s=m&(k?qm:pm);return s?1+ix(s)-(k?8:3):0;}
 vector<pair<int,int>> zhead(int z,U m){vector<pair<int,int>>c;for(U w=m;w;w&=w-1){int i=ix(w);c.push_back({rr[i][i],1});
   for(U r=w&(w-1);r;r&=r-1)c.push_back({rr[ix(r)][i],1});}return c;}
 void topology(){R=(red|blue)^L;
  for(int i=0;i<37;i++)for(int j=0;j<=i;j++){rr[i][j]=rr[j][i]=row(i==j?14:2);if(i!=j&&cost(i,j)<=0)ban[i]|=bit(j),ban[j]|=bit(i);}
  for(int i=0;i<37;i++)pr[i]=row(1);
  for(int i=13;i<37;i++)for(int j=13;j<i;j++)sy[i][j]=sy[j][i]=row(0);
  for(int i=1;i<6;i++)for(int j=1;j<6;j++)pile[6*i+j]=cost(i+2,j+7);
  for(int i=1;i<6;i++){int t=14-pc(a[i+2]);for(int j=1;j<6;j++)t-=pile[6*i+j];pile[6*i]=t;}
  for(int j=1;j<6;j++){int t=14-pc(a[j+7]);for(int i=1;i<6;i++)t-=pile[6*i+j];pile[j]=t;}
  pile[0]=62;for(int i=1;i<36;i++)pile[0]-=pile[i];assert(*min_element(pile,pile+36)>=0);
  for(int i=0;i<36;i++)cell[i][i]=row(pile[i]);
  if(balance)for(int k=0;k<36;k++)if(pile[k])for(int j=0;j<12;j++)ls[k][j]=row(0);
 }
 bool okmask(U m){
  for(U t=m;t;t&=t-1)if(ban[ix(t)]&m)return false;
  for(int i=0;i<37;i++)if(pc(a[i]&m)>2-int(m>>i&1))return false;return true;}
 void vertex(int t,U m){auto c=zhead(t,m);c.push_back({pr[t],1});for(U s=m&~((bit(t+1))-1);s;s&=s-1)c.push_back({rr[t][ix(s)],1});
  if(t>=13)for(U v=m&(red|blue);v;v&=v-1){int j=ix(v);c.push_back({sy[t][j],t<j?1:-1});}cols.push_back(c);labs.push_back({t,m});}
 void center(){for(int i=0;i<13;i++)vertex(i,a[i]);for(int t=13;t<37;t++){
   U side=L>>t&1?L:R,opp=side^L^R,m=a[t];U col= red>>t&1?blue:red;
   vector<U>p={0},q={0};if(!(side&m)){p.clear();for(int u:ids(side&col))if(ad(a,u,t))p.push_back(bit(u));}
   if(!(opp&m)){q.clear();for(int u:ids(opp&col))if(ad(a,u,t))q.push_back(bit(u));}
   for(auto s:p)for(auto v:q){U z=m|s|v;if(pc(z&red)+pc(z&blue)!=2)continue;bool good=true;
    for(U w=z;w&&good;w&=w-1)for(U u=w&(w-1);u;u&=u-1)if(!((m>>ix(w)&1)&&(m>>ix(u)&1))&&(ban[ix(w)]>>ix(u)&1)){good=false;break;}
    if(good)vertex(t,z);}
  }}
 void outside(){vector<U>X[2];for(int k=0;k<2;k++){U side=(k?R:L)|bit(2);for(int x:ids(side))for(int y:ids(side))if(y<x&&!(a[x]>>y&1)&&cost(x,y)>0)X[k].push_back(bit(x)|bit(y));}
  for(auto l:X[0])for(auto r:X[1]){if(((l^r)>>2)&1)continue;U base=l|r;int delta=pc(base&red)+int(base>>2&1)-2;
   for(int g=0;g<36;g++)if(pile[g]&&!!(g/6)-!!(g%6)==delta){int i=g/6,j=g%6;U m=base|(i?bit(i+2):0)|(j?bit(j+7):0);if(!okmask(m))continue;
    int d[12]={};d[0]=d[6]=14-pc(m);
    for(int h=1;h<=5;h++){d[h]=2-int(m>>(h+2)&1)-pc(m&a[h+2]);d[6+h]=2-int(m>>(h+7)&1)-pc(m&a[h+7]);d[0]-=d[h];d[6]-=d[6+h];}if(*min_element(d,d+12)<0)continue;
    bool ok=true;if(balance)for(int q=1;q<64;q++){int need=0;for(int h=0;h<6;h++)if(q>>h&1)need+=d[h];int have=0;for(int k=0;k<6;k++){int cap=0;for(int h=0;h<6;h++)if(q>>h&1)cap+=pile[6*h+k]-(6*h+k==g);have+=min(d[6+k],cap);}if(have<need){ok=false;break;}}
    if(!ok)continue;auto z=zhead(-1,m);z.push_back({cell[g][g],1});if(balance)for(int h=0;h<12;h++)if(d[h])z.push_back({ls[g][h],d[h]});cols.push_back(z);labs.push_back({37+g,m});}
  }
  if(balance)for(int g=0;g<36;g++)if(pile[g])for(int h=g;h<36;h++)if(pile[h]&&(h!=g||pile[g]>1)){
   vector<pair<int,int>>v;for(auto [a,b]:{pair{g,h},pair{h,g}}){v.push_back({ls[a][b/6],-1});v.push_back({ls[a][6+b%6],-1});}
   cols.push_back(v);labs.push_back({-1,0});}
 }
 void solve(int ix0,bool dis){balance=dis;topology();center();outside();
  cout<<n<<" "<<cols.size()<<"\n";for(auto x:b)cout<<x<<" ";cout<<"\n";for(unsigned i=0;i<cols.size();i++){for(auto [j,v]:cols[i])cout<<j<<":"<<v<<" ";cout<<"\n";}
 }
};int main(int c,char**v){int want=atoi(v[1]),t=0;string l;while(getline(cin,l)){if(t++!=want)continue;istringstream s(l);Proj z;string tag;int x;s>>tag>>z.C;for(int k=0;k<7;k++)s>>x;s>>z.L;for(auto&u:z.a)s>>u;z.solve(want,c<3||atoi(v[2]));break;}}
