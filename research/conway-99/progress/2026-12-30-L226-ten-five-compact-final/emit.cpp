#define main legacy_main
#include "checked.cpp"
#undef main
int onepref(int ac,char**av){assert(ac==2);for(int i=0;i<10;i++)cin>>c[i]>>m[i];for(int i=0;i<4;i++){cin>>ic[i];for(int&v:o[i])cin>>v;}for(int&v:ff)cin>>v;cin>>Esize;assert(!cin.fail()&&(Esize==4||Esize==8));init();auto X=make();SU H(X);ifstream in(av[1]);assert(in);int j,k,n,lines=0;while(in>>j>>k>>n){assert(0<=n&&n<=25+(int)H.roles.size()&& (k==-3||k==-2||k==1));vector<pair<int,int>>y(n);for(auto&[r,v]:y){in>>r>>v;assert(abs(v)<=100000000);}assert(in);H.eliminate(j,k,y);lines++;}
assert(in.eof());for(int k=0;k<H.h.size();k++)if(!H.h[k]&&X.h[H.off+k])cout<<k<<" ";cout<<"\n";cerr<<"certified conditional types "<<lines<<"\n";return 0;}

int main(int ac,char**av){
 if(ac>=2&&string(av[1])=="prefix")return onepref(ac-1,av+1);
 assert(ac==4&&string(av[1])=="rows");int j=atoi(av[2]),h=atoi(av[3]),id=-1;
 while(cin>>c[0]>>m[0]){
 ++id;for(int i=1;i<10;i++)cin>>c[i]>>m[i];
 for(int i=0;i<4;i++){cin>>ic[i]; for(int&v:o[i])cin>>v;}for(int&v:ff)cin>>v;cin>>Esize;assert(cin&&(Esize==4||Esize==8));
 if(id<j||id>=h)continue;
 init();try{auto X=make();cout<<"M "<<id<<" "<<cnt(pos)<<" "<<X.b.size()<<" "<<X.cols.size()<<"\n";
 for(auto v:X.b)cout<<v<<" ";cout<<"\n";for(auto v:X.eq)cout<<v<<" ";cout<<"\n";
 for(int k=0;k<X.cols.size();k++){auto[v,r,m]=X.tag[k];cout<<v<<" "<<r<<" "<<m<<" "<<X.h[k];for(auto[a,b]:X.cols[k])cout<<" "<<a<<" "<<b;cout<<"\n";}
 }catch(int){cout<<"N "<<id<<" "<<cnt(pos)<<"\n";} }
}
