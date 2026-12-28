int main(){ini();for(int m=0;m<4096;m++)for(int i=0;i<12;i++)if(m>>i&1)sub[m][sn[m]++]=i;int k,w,x,m;ll u,v;
 while(cin>>k>>u>>v>>w>>x>>m){auto a=make39(u,v,w,x);vector<V> F;int n=checksrc(a,8,F,0);cout<<"H "<<k<<" "<<u<<" "<<v<<" "<<w<<" "<<x<<" "<<m<<" "<<n<<"\n";
 for(const V&f:F){Col P=1|(Col(f.vm)<<15)|(Col(f.good)<<27),N=2|(Col(f.um)<<3)|(Col(f.bad)<<27);int aplus=8-pop(P),aneg=8-pop(N);long long hh=pj.h*pj.h;array<long long,37>L{};long long sum=0,kd=0;for(int i=2;i<39;i++){for(Col h=P&~3ULL;h;h&=h-1)L[i-2]+=pj.d[i-2][ind(h)-2];for(Col h=N&~3ULL;h;h&=h-1)L[i-2]-=pj.d[i-2][ind(h)-2];sum+=L[i-2];kd+=(int(P>>i&1)-int(N>>i&1))*L[i-2];}
  long long margin=16*hh-63*kd;cout<<"F "<<P<<" "<<N;
  for(auto&z:local->X.cols){auto mask=z.m;int pp=pop(P&mask),nn=pop(N&mask);int roles=0;long long dot=sum;for(Col h=mask;h;h&=h-1)dot-=9*L[ind(h)-2];
   for(int sig=-1;sig<=1;sig++){if(sig>0&&(!aplus||pp||nn>4||nn+aneg<4))continue;if(sig<0&&(!aneg||nn||pp>4||pp+aplus<4))continue;
    if(sig==0&&(pp>2||nn>2||pp>nn+aneg||nn>pp+aplus))continue;
    long long h=hh*sig-dot;if((__int128)63*h*h<=(__int128)margin*z.b)roles|=1<<(sig+1);
   }if(roles)cout<<" "<<mask<<":"<<roles;
  }cout<<"\n";
 }cout<<flush;
 }}