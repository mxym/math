struct Pool{U lo[4],hi[4];};
struct Window {U x;int n;};
vector<Window> wins[4];bool validpool(Pool&p){for(int j=0;j<4;j++)if(p.lo[j]&~p.hi[j])return false;return true;}
inline bool pushwin(Pool&p,int j,U x,int n,bool&change){
 U a=p.lo[j]&x,b=p.hi[j]&x;int lo=size84(a),hi=size84(b);if(lo>n||hi<n)return false;
 if(hi==n&&a!=b){p.lo[j]|=b;change=true;}else if(lo==n&&a!=b){p.hi[j]&=~(b^a);change=true;}return true;
}
void prewin(){
 for(int j=0;j<4;j++){wins[j].clear();wins[j].push_back({distant[j],15});
  for(int t=0;t<14;t++)if(!(f[j]>>t&1)){U x=0;for(int i=0;i<84;i++)if(label[i]>>t&1)x|=bit(i);wins[j].push_back({x,3});}
  for(int i=0;i<4;i++)if(i!=j){bool blue=f[i]&f[j];wins[j].push_back({home[i],blue?1:3});wins[j].push_back({negbit[i],blue?1:0});}
 }
}
inline bool poss(int r,U v,const Pool&p){int flag=v>>84;for(int j=0;j<4;j++){
 bool blind=flag>>j&1;U u=bit(n[r]);if((blind&&!(p.hi[j]&u))||(!blind&&(p.lo[j]&u)))return false;
 int k=(blind||r/3==j)?0:3;if(size84(v&p.lo[j])>k||size84(v&p.hi[j])<k)return false;
}return true;}
bool bounds(Pool&p,int now){
 for(int t=0;t<12;t++)if(!(now>>t&1)){U z=saved[t];int m=z>>84;
  for(int j=0;j<4;j++){U x=bit(n[t]);if(m>>j&1){p.lo[j]|=x;p.hi[j]&=~z;}
  else {p.hi[j]&=~x;if(j==t/3)p.hi[j]&=~z;}}}
 if(!validpool(p))return false;bool again;do{again=false;
 for(int j=0;j<4;j++){for(auto w:wins[j])if(!pushwin(p,j,w.x,w.n,again))return false;
  for(int t=0;t<12;t++)if(!(now>>t&1)){U v=saved[t];int k=(t/3==j||((v>>(84+j))&1))?0:3;if(!pushwin(p,j,v&((U(1)<<84)-1),k,again))return false;}}
 for(int j=0;j<4;j++)for(int k=0;k<j;k++){U lo=p.lo[j]&p.lo[k],hi=p.hi[j]&p.hi[k];int a=size84(lo),b=size84(hi),q=(f[j]&f[k])?2:3;if(a>q||b<q)return false;
 if(a==q){U x=p.hi[j]&p.lo[k]&~lo,y=p.hi[k]&p.lo[j]&~lo;if(x||y){p.hi[j]&=~x;p.hi[k]&=~y;again=true;}}
 if(b==q){if((hi&~p.lo[j])||(hi&~p.lo[k])){p.lo[j]|=hi;p.lo[k]|=hi;again=true;}}}
 if(!validpool(p))return false;
 }while(again);return true;
}
