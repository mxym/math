G39 canon39(G39 const&g){
 auto fix=[&](auto&&self,array<int,39> c)->G39{
 while(1){int nm=*max_element(c.begin(),c.end())+1;array<array<int,40>,39> sig{};array<int,39> o,t;for(int i=0;i<39;i++){sig[i][0]=c[i];for(U s=g[i];s;s&=s-1)sig[i][1+c[bit(s)]]++;o[i]=i;}
 sort(o.begin(),o.end(),[&](int a,int b){return sig[a]<sig[b];});int cn=0;for(int j=0;j<39;j++){if(j&&sig[o[j]]!=sig[o[j-1]])cn++;t[o[j]]=cn;}c=t;
 if(cn==38){G39 z{};for(int i=0;i<39;i++)for(U s=g[i];s;s&=s-1)z[c[i]]|=1ULL<<c[bit(s)];return z;}
 if(cn+1==nm)break;}
 int cnt[39]={};for(int i:c)cnt[i]++;int best=-1;for(int i=0;i<39;i++)if(cnt[i]>1&&(best<0||cnt[i]<cnt[best]))best=i;
 G39 out;out.fill(~0ULL);for(int i=0;i<39;i++)if(c[i]==best){auto t=c;for(int j=0;j<39;j++)if(t[j]>best||(t[j]==best&&j!=i))t[j]++;out=min(out,self(self,t));}return out;};
 array<int,39> colors;for(int i=0;i<39;i++)colors[i]=i<2?0:i<8?1:i<14?2:i==14?3:i<27?4:5;auto a=fix(fix,colors);for(int &v:colors){if(v==1||v==2)v=3-v;if(v==4||v==5)v=9-v;}return min(a,fix(fix,colors));
}
