#include<bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}int ct(U x){return __builtin_ctzll(x);}U bit(int p){return 1ull<<p;}
int H[]={18,34,12,68,40,80,96},p,q,ma[7],order[]={0,1,2},levels=2;U G[54];vector<array<int,7>>PP;long long nodes[3],mats[3],done[3],n7[3],n5[3],limit;bool cutoff=false,checkrank=true;int Dbudget,consumed=0,ctr=-1,missing=-1,midmask=0;
void edge(int a,int b){G[a]^=bit(b);G[b]^=bit(a);}
bool legal(int a,int b){
 if(G[a]&bit(b))return false;if(pc(G[a]&G[b])>1)return false;
 for(U f=G[a];f;f&=f-1){int x=ct(f);if(pc(G[x]&G[b])+bool(G[x]&bit(b))>=2)return false;}
 for(U f=G[b];f;f&=f-1){int x=ct(f);if(pc(G[x]&G[a])+bool(G[x]&bit(a))>=2)return false;}return true;}
int rankq(int n,int prime){
 int b[54][54],r=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)b[i][j]=(100*prime+(prime==7?(4+3*(i==j)-bool(G[i]&bit(j))):(1+27*(i==j)-9*(G[i]&bit(j)?1:0))))%prime;
 for(int j=0;j<n;j++){int a=r;while(a<n&&!b[a][j])a++;if(a==n)continue;swap(b[a],b[r]);int f=1;while((f*b[r][j])%prime!=1)f++;for(int a=r+1;a<n;a++)if(b[a][j]){int x=prime-b[a][j]*f%prime;for(int k=j;k<n;k++)b[a][k]=(b[a][k]+x*b[r][k])%prime;}r++;}
 return r;
}
long long zbas=0,zind=0,zjoint=0,zh[50]{};
struct Ztail{
 int ix[44],non[44],piv[44],r,nc,inv[44][44],C[44][44],mapid[44],q0[44],base0[44],coeff[44][44];U bad[44];
 struct Word{U m;array<unsigned char,44> y{};};vector<Word>w[4];int choose[4]{};
 int mo(int x){return (x%7+7)%7;}int iv(int x){int t=1;while(x*t%7!=1)t++;return t;}
 void setup(){int a[44][44],d[44][88]{};for(int i=0;i<44;i++){mapid[i]=-1;bad[i]=0;for(int j=0;j<44;j++){a[i][j]=C[i][j]=mo(4+3*(i==j)-bool(G[i]&bit(j)));if(i!=j&&2-int(G[i]>>j&1)-pc(G[i]&G[j])==0)bad[i]|=bit(j);}}
 r=0;nc=0;for(int c=0;c<44;c++){int s=r;while(s<44&&!a[s][c])s++;if(s==44){non[nc++]=c;continue;}swap(a[s],a[r]);int u=iv(a[r][c]);for(int j=c;j<44;j++)a[r][j]=a[r][j]*u%7;for(int s=r+1;s<44;s++)if(a[s][c]){int b=a[s][c];for(int j=c;j<44;j++)a[s][j]=mo(a[s][j]-b*a[r][j]);}ix[r]=c;mapid[c]=r++;}
 for(int i=0;i<r;i++)for(int j=0;j<r;j++){d[i][j]=C[ix[i]][ix[j]];d[i][r+j]=(i==j);}for(int c=0;c<r;c++){int s=c;while(s<r&&!d[s][c])s++;assert(s<r);swap(d[s],d[c]);int u=iv(d[c][c]);for(int j=0;j<2*r;j++)d[c][j]=d[c][j]*u%7;for(int s=0;s<r;s++)if(s!=c&&d[s][c]){int a=d[s][c];for(int j=0;j<2*r;j++)d[s][j]=mo(d[s][j]-a*d[c][j]);}}
 for(int i=0;i<r;i++){int b=0;for(int j=0;j<r;j++){inv[i][j]=d[i][r+j];b+=4*inv[i][j];}q0[i]=mo(b);}
 for(int k=0;k<nc;k++){int b=4;for(int i=0;i<r;i++)b-=q0[i]*C[ix[i]][non[k]];base0[k]=mo(b);
 for(int a=0;a<44;a++){int z=-(a==non[k]);if(mapid[a]>=0)for(int i=0;i<r;i++)z+=inv[i][mapid[a]]*C[ix[i]][non[k]];coeff[k][a]=mo(z);}}
 }
 bool individual(U m,Word& w){U one=0,two=0,oldbad=0;for(U f=m;f;f&=f-1){int i=ct(f);if((oldbad&bit(i))||(two&G[i]))return false;oldbad|=bad[i];two|=one&G[i];one|=G[i];}if(two&m)return false;
 if(r>=37)for(int k=0;k<nc;k++){int h=base0[k];for(U f=m;f;f&=f-1)h+=coeff[k][ct(f)];if(h%7)return false;}
 int s=0;w.m=m;for(int i=0;i<r;i++){int v=q0[i];for(U f=m;f;f&=f-1){int a=mapid[ct(f)];if(a>=0)v-=inv[i][a];}w.y[i]=v=mo(v);s+=v*(4-bool(m&bit(ix[i])));}
 if(r==38&&s%7)return false;return true;}
 bool compatible(const Word& a,const Word& b,int edge){if(pc(a.m&b.m)>2-edge)return false;if(r==38){int s=0;for(int j=0;j<r;j++)s+=a.y[j]*(4-bool(b.m&bit(ix[j])));if(mo(s)!=4-edge)return false;}return true;}
 bool rec(int l){if(l==4){for(int i=0;i<4;i++)for(U f=w[i][choose[i]].m;f;f&=f-1)edge(44+i,ct(f));edge(46,47);bool good=true;for(int i=0;i<48&&good;i++)for(int j=0;j<i;j++)if(pc(G[i]&G[j])+bool(G[i]&bit(j))>2){good=false;break;}if(good&&(r<38||!checkrank))good=rankq(48,7)<=38;edge(46,47);for(int i=0;i<4;i++)for(U f=w[i][choose[i]].m;f;f&=f-1)edge(44+i,ct(f));return good;}
 for(int i=0;i<(int)w[l].size();i++){if(l==3&&i<=choose[2])continue;bool good=true;for(int j=0;j<l;j++)if(!compatible(w[l][i],w[j][choose[j]],l==3&&j==2)){good=false;break;}if(!good)continue;choose[l]=i;if(rec(l+1))return true;}return false;}
 bool run(){++zbas;if(getenv("DUMP44")){printf("G44 %d",ctr);for(int i=0;i<7;i++)printf(" %d",ma[i]);for(int i=28;i<44;i++)printf(" %llx",(unsigned long long)G[i]);puts("");}setup();if(r>38)return false;zh[r]++;int d0=21+ctr,de[2],k=0;for(int i=0;i<7;i++)if(ma[ctr]>>i&1)de[k++]=21+i;assert(k==2);U base[]={bit(d0)|bit(de[0]),bit(d0)|bit(de[1]),bit(d0),bit(d0)};
 for(int z=0;z<3;z++){for(int i=28;i<36;i++)for(int j=28;j<i;j++)for(int x=36;x<44;x++)for(int y=36;y<x;y++){
 Word u;U m=base[z]|bit(i)|bit(j)|bit(x)|bit(y);if(individual(m,u))w[z].push_back(u);}
 if(w[z].empty())return false;}w[3]=w[2];zind++;if(getenv("DUMPJOINT")){printf("G44 %d",ctr);for(int i=0;i<7;i++)printf(" %d",ma[i]);for(int i=28;i<44;i++)printf(" %llx",(unsigned long long)G[i]);puts("");}if(rec(0)){zjoint++;return true;}return false;}
};
struct Row{U m,t;int ar[14],n,multi;};
struct Layer{
 int lv,hi,n0,rem[52]{},cap[52][52]{},minimum[52]{},id[8]{};vector<Row>rows;vector<int>hit[52];
 bool finish(int mask){
 if(cutoff)return false;mats[lv]++;if(!mask){++done[lv];if(checkrank&&n0+8>38&&rankq(n0+8,7)>38){n7[lv]++;return false;}if(checkrank&&n0+8>44&&rankq(n0+8,5)>44){n5[lv]++;return false;}
  if(lv+1==levels){if(lv==1){Ztail ex;return ex.run();}return true;}Layer next;return next.run(lv+1);}
 int i=ct(mask),a=i+n0;for(int j=i+1;j<8;j++)if(mask>>j&1){int b=j+n0;if(legal(a,b)){edge(a,b);bool good=finish(mask^(1<<i)^(1<<j));edge(a,b);if(good)return true;}}return false;}
 bool possible(int t){const Row&v=rows[t];if(v.multi+consumed>Dbudget)return false;for(int i=0;i<v.n;i++){int a=v.ar[i];if(!rem[a]||t<minimum[a])return false;for(int j=0;j<i;j++)if(!cap[a][v.ar[j]])return false;}return true;}
 bool rec(int dep){
 if(cutoff)return false;if(++nodes[lv],nodes[0]+nodes[1]+nodes[2]>limit&&limit){cutoff=true;return false;}if(dep==8){for(int i=0;i<n0;i++)if(rem[i])return false;return finish(255);}
 int best=-1,cost=100000000;for(int i=0;i<n0;i++)if(rem[i]){if(rem[i]>8-dep)return false;int n=0;for(int t:hit[i])if(possible(t)&&++n-rem[i]>=cost)break;if(n<rem[i])return false;if(n-rem[i]<cost){cost=n-rem[i];best=i;}}
 if(best<0)return false;int old=minimum[best],y=n0+dep;for(int t:hit[best])if(possible(t)){const Row&v=rows[t];bool ok=true;for(int j=0;j<dep;j++)if(pc(rows[id[j]].m&v.m)>2){ok=false;break;}if(!ok)continue;
 minimum[best]=t+1;id[dep]=t;edge(y,hi);
 for(int i=0;i<v.n;i++){int a=v.ar[i];--rem[a];edge(a,y);for(int j=0;j<i;j++){--cap[a][v.ar[j]];--cap[v.ar[j]][a];}}
 consumed+=v.multi;bool done=rec(dep+1);consumed-=v.multi;for(int i=0;i<v.n;i++){int a=v.ar[i];++rem[a];edge(a,y);for(int j=0;j<i;j++){++cap[a][v.ar[j]];++cap[v.ar[j]][a];}}edge(y,hi);
 if(done){minimum[best]=old;return true;}if(cutoff)break;
 }minimum[best]=old;return false;}
 bool run(int depth){lv=depth;hi=order[lv]*7;n0=28+8*lv;int col[2],n=0;for(int i:{0,7,14})if(i!=hi)col[n++]=i;
 for(int i=0;i<n0;i++)for(int j=0;j<n0;j++)cap[i][j]=2-bool(G[i]&bit(j))-pc(G[i]&G[j]);
 for(int b:col)for(int a=1;a<7;a++){rem[b+a]=cap[hi][b+a];assert(rem[b+a]==(a>=5?2:1));}for(int i=21;i<n0;i++)rem[i]=cap[hi][i];
 for(int a=col[0]+1;a<col[0]+7;a++)for(int b=col[1]+1;b<col[1]+7;b++)for(int d=0;d<128;d++){
 int nd=pc(d);if(ctr>=0&&(d>>ctr&1)){if(nd!=1||hi/7==missing)continue;int c=a/7==missing?a:b;if(c/7!=missing||!(midmask>>(c%7)&1))continue;}int multi=nd*(nd-1)/2;if(multi+consumed>Dbudget)continue;U zz=bit(a)|bit(b)|(U(d)<<21);vector<U> vv{zz};bool possible=true;
 for(int l=0;l<lv;l++){int v=7*order[l],ix=(a/7==order[l]?a:b)-v;assert(ix>0&&ix<7);if(ix<5)continue;vector<U>nn;for(int y=28+8*l;y<36+8*l;y++)if(rem[y])for(U z:vv)nn.push_back(z|bit(y));vv.swap(nn);}
 for(U s:vv){U m=s|bit(hi);bool valid=true;for(int i=0;i<n0;i++)if(pc(G[i]&m)+!!(m&bit(i))>2||((s&bit(i))&&!rem[i])){valid=false;break;}if(!valid)continue;
 Row v{};v.m=m;v.t=s;v.multi=multi;for(U f=s;f;f&=f-1)v.ar[v.n++]=ct(f);for(int i=0;i<v.n;i++)for(int j=0;j<i;j++)if(!cap[v.ar[i]][v.ar[j]])valid=false;if(!valid)continue;
 int t=rows.size();rows.push_back(v);for(int i=0;i<v.n;i++)hit[v.ar[i]].push_back(t);}
 }return rec(0);}
};
int main(int argc,char**argv){if(argc>1)levels=atoi(argv[1]);if(argc>2)limit=atoll(argv[2]);if(argc>3)for(int i=0;i<3;i++)order[i]=argv[3][i]-'0';if(argc>4)checkrank=atoi(argv[4]);array<int,7>o{0,1,2,3,4,5,6};do{PP.push_back(o);}while(next_permutation(o.begin(),o.end()));int e;
 while(cin>>p>>q>>e){for(int &a:ma)cin>>a;memset(G,0,sizeof G);memset(nodes,0,sizeof nodes);memset(mats,0,sizeof mats);memset(done,0,sizeof done);memset(n7,0,sizeof n7);memset(n5,0,sizeof n5);cutoff=false;zbas=zind=zjoint=0;memset(zh,0,sizeof zh);
 auto ed=[&](int a,int b){G[a]|=bit(b);G[b]|=bit(a);};
 for(int h=0;h<3;h++)for(auto v:vector<pair<int,int>>{{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}})ed(7*h+v.first,7*h+v.second);ed(0,7);ed(0,14);ed(7,14);for(int i=0;i<7;i++){int h[]={H[i],H[PP[p][i]],H[PP[q][i]]};for(int z=0;z<3;z++)for(int j=0;j<7;j++)if(h[z]>>j&1)ed(21+i,7*z+j);for(int j=0;j<i;j++)if(ma[i]>>j&1)ed(21+i,21+j);}
 ctr=-1;missing=-1;for(int i=0;i<7;i++)if(pc(ma[i])==2){if(ctr!=-1)abort();ctr=i;int h[]={H[i],H[PP[p][i]],H[PP[q][i]]};int nlow=0,actual=0;for(int j=0;j<3;j++){nlow+=pc(h[j]&96);if(h[j]==18||h[j]==12){midmask=h[j];missing=j;}else actual++;}assert(nlow==2&&actual==2&&missing>=0);}Dbudget=9-3*e;for(int a:ma){int k=pc(a);Dbudget-=k*(k-1)/2;}if(Dbudget<0)abort();consumed=0;Layer z;bool ans=z.run(0);cout<<(ans?"YES":cutoff?"OPEN":"NO")<<" "<<p<<" "<<q<<" "<<e;for(int k:ma)cout<<" "<<k;cout<<" |";for(int i=0;i<levels;i++)cout<<" "<<nodes[i]<<":"<<done[i]<<":"<<n7[i]<<":"<<n5[i];cout<<" Z: "<<zbas<<" "<<zind<<" "<<zjoint<<" ranks";for(int z=0;z<44;z++)if(zh[z])cout<<" "<<z<<"="<<zh[z];cout<<endl;}}
