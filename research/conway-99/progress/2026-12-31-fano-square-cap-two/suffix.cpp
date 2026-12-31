struct Perm{int d[10];};Perm hv[34],ch[5184];

bool quick(const vector<U>&G,int i,vector<array<U,4>>*out){
 const U N=G[i];int x[3][4], sz[3]{};
 rep(h,3)rep(k,5){int j=4+10*h+5*(i<2)+k,d=2-pc(N&G[j])-int(N>>j&1);if(d<0)return false;
 for(int p=0;p<d;p++){if(sz[h]>=4)abort();x[h][sz[h]++]=j;}}
 if(sz[0]!=4||sz[1]!=4||sz[2]!=4)abort();
 bool block[34][34]{};
 rep(a,34)rep(b,34)if(a!=b)block[a][b]=int((G[a]>>b)&1)+pc(G[a]&G[b])>=2;
 U lut[5][5][5];int sp[3];rep(h,3)sp[h]=4+10*h+5*(i<2);
 rep(a,5)rep(b,5)rep(c,5){
 int h[]={i,sp[0]+a,sp[1]+b,sp[2]+c};U m=0;bool ok=true;
 for(int u:h)m|=1ull<<u;
 rep(y,4)rep(z,y)if(block[h[y]][h[z]])ok=false;
 if(pc(N&m)>1)ok=false;
 if(ok)rep(y,34)if(pc(G[y]&m)+((m>>y)&1)>2){ok=false;break;}
 lut[a][b][c]=ok?m:0;
 }
 do{do{U w[4];bool ok=true;
 rep(j,4){w[j]=lut[x[0][j]-sp[0]][x[1][j]-sp[1]][x[2][j]-sp[2]];if(!w[j]){ok=false;break;}
 rep(k,j)if(pc(w[j]&w[k])>2){ok=false;break;}if(!ok)break;}
 if(ok){if(!out)return true;array<U,4>a;copy(w,w+4,a.begin());sort(a.begin(),a.end());out->push_back(a);}
 }while(next_permutation(x[2],x[2]+4));}while(next_permutation(x[1],x[1]+4));
 if(out){sort(out->begin(),out->end());out->erase(unique(out->begin(),out->end()),out->end());return !out->empty();}return false;}
bool together(const vector<U>&G,const array<U,4>&a,const array<U,4>&b){
 int occ[34][34]{};
 for(const auto*x:{&a,&b})for(auto m:*x)while(m){int i=__builtin_ctzll(m);m&=m-1;U v=m;while(v){int j=__builtin_ctzll(v);v&=v-1;
 if(++occ[i][j]+pc(G[i]&G[j])+int(G[i]>>j&1)>2)return false;}}
 return true;}
bool groups2(const vector<U>&G,const vector<array<U,4>>&a,const vector<array<U,4>>&b){
 for(const auto&s:a)for(const auto&t:b)if(together(G,s,t))return true;return false;}
int main(int argc,char**argv){
 
 init();FILE*fp=fopen("mixed34.in","r");
 U base[34];for(auto &x:base){unsigned long long y;fscanf(fp,"%llu",&y);x=y;}
 int n;fscanf(fp,"%d",&n);if(n!=34)abort();for(auto&v:hv)rep(i,8)fscanf(fp,"%d",&v.d[i]);
 fscanf(fp,"%d",&n);if(n!=5184)abort();for(auto&v:ch)rep(i,10)fscanf(fp,"%d",&v.d[i]);fclose(fp);
 int a,b,c,id=-1,lo=0,hi=235448,mode=0; int ns=0,nd=0,pa=0,ps=0;
 while(scanf("%d%d%d",&a,&b,&c)==3){++id;if(id<lo)continue;if(id>=hi)break;
 vector<U> core(38);rep(i,34)core[i]=base[i];
 auto ed=[&](int i,int j){core[i]|=1ull<<j;core[j]|=1ull<<i;};
 auto pair=[&](int i,int j,int len,const Perm&pp){int x=4+10*i,y=4+10*j;rep(h,2)rep(k,len)ed(x+h*5+k,y+h*5+pp.d[h*len+k]);
 if(len==5){ed(x+4,y+9);ed(x+9,y+4);}};
 pair(0,1,4,hv[a]);pair(0,2,5,ch[b]);pair(1,2,5,ch[c]);
 rep(u,2)rep(v,2){int z=34+2*u+v;ed(z,u);ed(z,v+2);}
 int passed=0,pst=0;bool pr=true;vector<array<U,4>>oo[4];rep(i,4)if(!quick(core,i,&oo[i])){pr=false;break;}
 if(pr)ns++;if(pr)pr=groups2(core,oo[0],oo[1])&&groups2(core,oo[2],oo[3]);
 if(pr)nd++;if(mode==1){printf("%d %d\n",id,pr);continue;}
 if(!pr)continue;
 for(int t=0;t<4;t++){
 vector<U>G=core;rep(k,2)if(t>>k&1){int i=34+k,j=37-k;G[i]|=1ull<<j;G[j]|=1ull<<i;}
 Gram g(G);vector<Star>ss[4];bool ok=true;rep(i,4){ss[i]=stars(G,i,g);if(!ss[i].size()){ok=false;break;}}
 int complete=0;
 if(ok){vector<tuple<int,int,int>>p;rep(i,4)for(int j=0;j<i;j++)p.emplace_back(ss[i].size()*ss[j].size(),i,j);
 sort(p.begin(),p.end());for(auto [s,i,j]:p){if(!test(G,g,i,j,ss[i],ss[j]))break;complete++;}}
 
 if(ok)pst++;if(complete==6)passed|=1<<t;
 }pa+=!!passed;ps+=pst;
 }
 printf("235448 mixed roots: %d four single partial stars; %d same-sign stars compatible; %d capped boards with full stars; %d full boards survive six pair tests; %lld joins checked.\n",ns,nd,ps,pa,countpairs);
 return !(id==235447 && ns==23832 && nd==1056 && ps==4224 && !pa && countpairs==2182408);}
