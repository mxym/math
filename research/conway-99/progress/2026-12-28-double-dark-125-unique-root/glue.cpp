#include <bits/stdc++.h>
using namespace std;using M=uint64_t;int pc(M x){return __builtin_popcountll(x);}int ix(M x){return __builtin_ctzll(x);}M B(int i){return 1ULL<<i;}int bit(M x,int i){return(x>>i)&1;}template<class F>void each(M x,F f){while(x){f(ix(x));x&=x-1;}}
int popu[10],rg[10][10],native113[113],cz[10]={0,0,0,1,-1,1,-1,2,-2,0};struct Z{M h[24];int src[16],r[24],p,q,x,sw,e,f,tag,dd[24][2],fc[24]{};
void read(){for(auto&v:h)cin>>v;for(auto&v:src)cin>>v;for(auto&v:r)cin>>v;cin>>p>>q>>x>>sw>>e>>f>>tag;for(int i=0;i<16;i++)fc[src[i]]=i<8?1:-1;
 for(int i=0;i<24;i++){int aa=(i==p?3:-bit(h[i],p))-(i==q?3:-bit(h[i],q));assert((aa-cz[r[i]])%2==0);int t=(aa-cz[r[i]])/2-fc[i];dd[i][sw]=t-(i==x?3:-bit(h[i],x));dd[i][1-sw]=-t-(i==21-x?3:-bit(h[i],21-x));assert(abs(dd[i][0])<=1&&abs(dd[i][1])<=1);}}};
struct Obj{
 const Z&a,&b;int n=0;M all,yes[36]{},no[36]{},groups[2][10]{},K[2]{},o[2][113],pos[2]{},neg[2]{};int mp[2][24],rev[2][36],f[2][36]{},roles[2][36]{},F[2][36]{},ds[2][36]{},ns[2][10]{},src[2][16];
 Obj(const Z&A,const Z&B):a(A),b(B){}
 bool init(int arr[24]){n=24;for(int i=0;i<24;i++){mp[0][i]=i;mp[1][i]=i<12?i:arr[i]>=0?arr[i]:n++;}all=B(n)-1;memset(rev,-1,sizeof(rev));
 for(int s=0;s<2;s++){const auto&z=s?b:a;for(int i=0;i<24;i++){int k=mp[s][i];rev[s][k]=i;ds[0][k]=z.dd[i][0];ds[1][k]=z.dd[i][1];f[s][k]=z.fc[i];for(int j=0;j<24;j++)(bit(z.h[i],j)?yes[k]:no[k])|=B(mp[s][j]);}}
 for(int i=0;i<n;i++){no[i]|=B(i);if(no[i]&yes[i])return false;}
 for(int s=0;s<2;s++){const auto&z=s?b:a;
  for(int i=0;i<n;i++){int aa=(i==z.p?3:-bit(yes[i],z.p))-(i==z.q?3:-bit(yes[i],z.q));int T=ds[z.sw][i]+(i==z.x?3:-bit(yes[i],z.x));int w=aa-2*T-2*f[s][i];F[s][i]=aa-T-2*f[s][i];if(abs(F[s][i])>1)return false;
   int old=rev[s][i],r;if(old>=0){r=z.r[old];if(w!=cz[r])return false;}else{if(abs(aa)!=abs(w))return false;bool p=bit(yes[i],z.p),q=bit(yes[i],z.q);r=p&&q?2:p?(w==1?3:4):q?(w==1?5:6):9;}
   roles[s][i]=r;groups[s][r]|=B(i);ns[s][r]++;if(ds[s][i]==1)pos[s]|=B(i);if(ds[s][i]==-1)neg[s]|=B(i);}
  for(int r=0;r<10;r++)if(ns[s][r]>popu[r])return false;
  for(int t=0;t<16;t++){src[s][t]=mp[s][z.src[t]];K[s]|=B(src[s][t]);}
  for(int j=0;j<113;j++){M m=0;each(native113[j],[&](int t){m|=B(src[s][t]);});o[s][j]=m;}
 }return true;
 }
 bool sat(){bool ch=true;
  while(ch){ch=false;auto negset=[&](int i,M m){m&=all&~no[i];if(m){no[i]|=m;each(m,[&](int j){no[j]|=B(i);});ch=true;}};auto posset=[&](int i,M m){m&=all&~yes[i];if(m){yes[i]|=m;each(m,[&](int j){yes[j]|=B(i);});ch=true;}};
  for(int i=0;i<n;i++)if(yes[i]&no[i])return false;
  for(int i=0;i<n;i++)for(int j=0;j<i;j++){int h=pc(yes[i]&yes[j]);if(h>2-bit(yes[i],j))return false;if(h==2)negset(i,B(j));if(h==2-bit(yes[i],j)){negset(i,yes[j]&~(yes[i]|B(i)));negset(j,yes[i]&~(yes[j]|B(j)));}}
  for(int s=0;s<2;s++){
   for(int i=0;i<n;i++){
    if(!f[s][i]){M u=0,v=K[s];int ok=0;for(M m:o[s])if(!(m&no[i])&&!(K[s]&yes[i]&~m)){ok++;u|=m;v&=m;}if(!ok)return false;negset(i,K[s]&~u);posset(i,v);}
    int r=roles[s][i];if(r<9)for(int k=0;k<10;k++){int want=rg[r][k],got=pc(yes[i]&groups[s][k]);if(got>want)return false;if(got==want)negset(i,groups[s][k]&~yes[i]);int may=popu[k]-ns[s][k]+pc(groups[s][k]&~no[i]);if(may<want)return false;if(may==want)posset(i,groups[s][k]&~no[i]);}
    assert(pc(neg[s])==7&&!(neg[s]&~(no[i]|yes[i])));int m=pc(yes[i]&neg[s]),want=m+2-4*ds[s][i],got=pc(yes[i]&pos[s]);if(want<got||m>(ds[s][i]<0?1:ds[s][i]?4:3))return false;if(want==got)negset(i,pos[s]&~yes[i]);
   }
   for(int v:{1,-1}){M m=0;for(int i=0;i<n;i++)if(F[s][i]==v)m|=B(i);int se=0;each(m,[&](int i){se+=pc(yes[i]&m);});if(se>6)return false;if(se==6)each(m,[&](int i){negset(i,m&~yes[i]);});}
  }
 }return true;}
};
long long nodes=0,leaves=0,complete=0,killed=0;
bool ext(const Obj&m){
 int n=m.n;M unknown=m.all&~(m.K[0]|m.K[1]),com=m.K[0]&m.K[1],need[36]{},stop[36]{},forbid=0,allseen=0,seenp[2]{};int ep[2][36]{},er[2][36][10]{};
 for(int i=0;i<n;i++){int d=pc(m.yes[i]);if(d>14)return false;if(d==14)forbid|=B(i);for(int j=0;j<n;j++)if(i!=j&&pc(m.yes[i]&m.yes[j])<2-bit(m.yes[i],j))need[i]|=B(j);stop[i]=m.all&~(need[i]|B(i));}
 for(int s=0;s<2;s++)for(int i=0;i<n;i++){ep[s][i]=pc(m.yes[i]&m.neg[s])+2-4*m.ds[s][i]-pc(m.yes[i]&m.pos[s]);if(ep[s][i]<0)return false;if(m.roles[s][i]!=9)for(int k=0;k<10;k++){er[s][i][k]=rg[m.roles[s][i]][k]-pc(m.yes[i]&m.groups[s][k]);if(er[s][i][k]<0)return false;}}
 bool any=false;
 for(auto u:m.o[0])for(auto v:m.o[1])if(!((u^v)&com)&&!((u|v)&forbid)){M ab=u|v,opt=unknown&~forbid;for(M sub=opt;;sub=(sub-1)&opt){M w=ab|sub;bool ok=pc(w)<=14;
 for(M t=w;t&&ok;t&=t-1)if(stop[ix(t)]&w)ok=false;
 for(int i=0;i<n&&ok;i++)if(pc(w&m.yes[i])>2-bit(w,i))ok=false;
 if(ok)for(int dd=0;dd<=1;dd++){int d[2]={dd,bit(w,10)+bit(w,11)-dd};if(d[1]<0||d[1]>1)continue;bool yy=true;
  for(int s=0;s<2&&yy;s++){const auto&z=s?m.b:m.a;int p=bit(w,z.p),q=bit(w,z.q),aa=q-p,T=d[z.sw]-bit(w,z.x),ww=aa-2*T,F=aa-T,r=p&&q?2:p?(ww==1?3:4):q?(ww==1?5:6):9;
   if(d[s]>18-pc(m.pos[s])||abs(ww)!=abs(aa)||abs(F)>1||m.ns[s][r]>=popu[r]){yy=false;break;}
   if(r!=9)for(int k=0;k<10;k++)if(pc(w&m.groups[s][k])>rg[r][k])yy=false;
   for(M t=w;t&&yy;t&=t-1){int i=ix(t);if((m.roles[s][i]!=9&&er[s][i][r]<=0)||d[s]>ep[s][i])yy=false;}
   int mi=pc(w&m.neg[s]);if(mi>(d[s]?4:3)||pc(w&m.pos[s])>mi+2-4*d[s])yy=false;
  }
  if(yy){any=true;allseen|=w;each(w,[&](int i){need[i]&=~w;});for(int s=0;s<2;s++)if(d[s])seenp[s]|=w;}
 }
 if(!sub)break;}}
 if(!any)return false;for(int i=0;i<n;i++){if(need[i]||(pc(m.yes[i])<14&&!bit(allseen,i)))return false;for(int s=0;s<2;s++)if(ep[s][i]>0&&!bit(seenp[s],i))return false;}return true;
}
void search(Obj m){
 nodes++;if(!m.sat())return;int a=-1,ss=-1;vector<M>best;
 for(int s=0;s<2;s++)for(int i=0;i<m.n;i++)if(!m.f[s][i]&&(m.K[s]&~(m.yes[i]|m.no[i]))){vector<M>v;for(auto h:m.o[s])if(!(m.no[i]&h)&&!(m.yes[i]&m.K[s]&~h))v.push_back(h);assert(v.size()>=2);if(a<0||v.size()<best.size()){a=i;ss=s;best=v;}}
 if(a>=0){for(auto w:best){Obj t(m);each(t.K[ss],[&](int j){auto E=bit(w,j)?t.yes:t.no;E[a]|=B(j);E[j]|=B(a);});search(t);}return;}
 for(int i=0;i<m.n;i++){M u=m.all&~(m.yes[i]|m.no[i]);if(u){int j=ix(u);Obj t(m);t.yes[i]|=B(j);t.yes[j]|=B(i);search(t);m.no[i]|=B(j);m.no[j]|=B(i);search(m);return;}}
 complete++;if(!ext(m)){killed++;return;}cout<<"G "<<m.n;for(int i=0;i<m.n;i++)cout<<" "<<m.yes[i];for(int s=0;s<2;s++){const auto&z=s?m.b:m.a;cout<<" "<<z.p<<" "<<z.q<<" "<<z.x<<" "<<z.sw;for(int i=0;i<16;i++)cout<<" "<<m.src[s][i];for(int i=0;i<m.n;i++)cout<<" "<<m.roles[s][i];for(int i=0;i<m.n;i++)cout<<" "<<m.ds[s][i];}cout<<endl;
}
int mp[24];void aliases(const Z&a,const Z&b,int t,M used){if(t==24){leaves++;Obj m(a,b);if(m.init(mp))search(m);return;}
 for(int j=12;j<24;j++)if(!bit(used,j)&&(a.h[j]&4095)==(b.h[t]&4095)&&a.dd[j][0]==b.dd[t][0]&&a.dd[j][1]==b.dd[t][1]){bool ok=true;for(int i=12;i<t;i++)if(mp[i]>=0&&bit(a.h[j],mp[i])!=bit(b.h[t],i))ok=false;if(ok){mp[t]=j;aliases(a,b,t+1,used|B(j));}}
 mp[t]=-1;aliases(a,b,t+1,used);
}
int main(){int n,k;cin>>n>>k;for(int&i:popu)cin>>i;for(auto&r:rg)for(int&i:r)cin>>i;for(int&i:native113)cin>>i;vector<Z>v(n);for(auto&z:v)z.read();set<pair<int,int>>ok;for(int i=0;i<k;i++){int a,b;cin>>a>>b;ok.insert({a,b});}
 int tested=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(tie(v[i].e,v[i].f)!=tie(v[j].e,v[j].f)&&ok.count({v[i].tag,v[j].tag})){tested++;aliases(v[i],v[j],12,0);}cout<<"TOTAL "<<tested<<" "<<leaves<<" "<<nodes<<" "<<complete<<" "<<killed<<endl;}
