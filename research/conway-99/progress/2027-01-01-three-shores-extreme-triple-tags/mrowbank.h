struct Marks{int a[11],sel;};vector<Marks> optrow[42];unsigned char active[42];
void variants(int i,const Bank&b){U v=g[i];int own=i>=21&&i<=27?1<<(i-21):i>=39?1<<(i-32):0,k0=pack(v);
 optrow[i].clear();
 for(int s=0;s<1<<(int)b.rare.size();s++){Marks x{};x.sel=s;bool ok=true;int tot=14-pc(v)-pc(s);
 for(int k=0;k<(int)b.rare.size();k++)if(pc(k0&b.rare[k])+int(s>>k&1)>2||(own&&bool(s>>k&1)!=bool(own&b.rare[k])))ok=false;
 for(int j=0;j<nMark;j++){int z=mk[j],c=(i==z?14:2-int(v>>z&1))-pc(v&g[z]);for(int k=0;k<(int)b.rare.size();k++)if(s>>k&1)c-=b.rare[k]>>j&1;
 x.a[j]=c;tot-=c;if(c<0||c>b.a[j]||(own&&c!=(bool(own>>j&1)?b.a[j]:0)))ok=false;}
 x.a[nMark]=tot;if(tot<0||tot>b.a[nMark]||(own&&tot))ok=false;if(ok)optrow[i].push_back(x);}
 active[i]=(1<<optrow[i].size())-1;}
bool compat(Marks &x,Marks&y,int m,const Bank&b){int l=pc(x.sel&y.sel),h=l;for(int k=0;k<=nMark;k++){l+=max(0,x.a[k]+y.a[k]-b.a[k]);h+=min(x.a[k],y.a[k]);}return l<=m&&m<=h;}
bool feasibleMarks(const Bank&b,bool full){vector<int>sc;for(int i=0;i<n;i++)if(full||i<28||i>=39){variants(i,b);if(!active[i])return false;sc.push_back(i);}
 bool changed=true;while(changed){changed=false;
 for(int i:sc)for(int j:sc)if(i!=j){int a=2-int(g[i]>>j&1)-pc(g[i]&g[j]);int cnt=0;
 for(int x=active[i];x;x&=x-1)for(int y=active[j];y;y&=y-1)if(compat(optrow[i][at(x)],optrow[j][at(y)],a,b)){cnt|=1<<at(x);break;}
 if(!cnt)return false;if(cnt!=active[i])changed=true,active[i]=cnt;}
 for(int k=0;k<3;k++){int fullset=(1<<b.rare.size())-1,good[7]={},choice[7];auto rec=[&](auto&&self,int j,int u)->void{
 if(j==7){if(u==fullset)for(int i=0;i<7;i++)good[i]|=1<<choice[i];return;}
 for(int a=active[7*k+j];a;a&=a-1){int t=at(a),s=optrow[7*k+j][t].sel;if(!(u&s)){choice[j]=t;self(self,j+1,u|s);}}};rec(rec,0,0);
 for(int j=0;j<7;j++){if(!good[j])return false;if(good[j]!=active[7*k+j])changed=true,active[7*k+j]=good[j];}}
 }
 return true;}

