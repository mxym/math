int bidx(B m){return ll(m)?__builtin_ctzll(ll(m)):64+__builtin_ctzll(ll(m>>64));}
struct Force{
 B yes[99]{},may[99]{};
 const B all=one(99)-1;bool ok=true;int changed=0;
 void set(int i,int j,bool b){B x=one(i),y=one(j);if(b){if(!(may[i]&y)){ok=false;return;}if(!(yes[i]&y)){yes[i]|=y;yes[j]|=x;changed++;}}
 else{if(yes[i]&y){ok=false;return;}if(may[i]&y){may[i]&=~y;may[j]&=~x;changed++;}}}
 void group(int y,B q,int t){int lo=pc(yes[y]&q),hi=pc(may[y]&q);if(lo>t||hi<t){ok=false;return;}
 if(lo==t||hi==t){auto d=q&may[y]&~yes[y];for(;d;d&=d-1)set(y,bidx(d),hi==t);}}
 void diff(int y,B a,B b,int t){int amin=pc(yes[y]&a),amax=pc(may[y]&a),bmin=pc(yes[y]&b),bmax=pc(may[y]&b);
 if(t<amin-bmax||t>amax-bmin){ok=false;return;}
 if(t==amin-bmax){group(y,a,amin);group(y,b,bmax);}if(t==amax-bmin){group(y,a,amax);group(y,b,bmin);}}
 bool run(B named,const B*adjH,const B orient[4][2],int qi,int qj,const B qr[2],const B ps[4],const B ns[4],bool state=false){
 B known=one(98)|(one(14)-1)|one(qi)|one(qj);B nb[99]{};
 for(int i=0;i<99;i++){nb[i]=adjH[i];if(!state){yes[i]=0;may[i]=all&~one(i);}}
 nb[qi]=qr[0];nb[qj]=qr[1];
 for(int i=0;i<99;i++){B fixed=(known&one(i))?all:((named&one(i))?named:B(0));for(B t=fixed;t;t&=t-1){int j=bidx(t);set(i,j,(nb[i]&one(j)));}}
 if(!ok)return false;
 int need[4][99];
 for(int k=0;k<4;k++)for(int y=0;y<99;y++)need[k][y]=4*(1+int(bool(ps[k]&one(y)))-int(bool(ns[k]&one(y))))+pc(yes[y]&ps[k]);
 for(int iter=0;iter<40&&ok;iter++){changed=0;for(int i=0;i<99;i++)if(yes[i]==may[i]){known|=one(i);nb[i]=yes[i];}
 for(int i=0;i<99&&ok;i++){
 group(i,all,14);for(B s=known;s;s&=s-1){int j=bidx(s);group(i,nb[j],(i==j?14:2-int(bool(yes[i]&one(j)))));}
 for(int k=0;k<4;k++){group(i,ns[k],need[k][i]);auto p=orient[k][0],n=orient[k][1];diff(i,n,p,2+4*(int(bool(p&one(i)))-int(bool(n&one(i)))));}
 }
 for(int i=0;i<99&&ok;i++)for(int j=0;j<i&&ok;j++){
  B v=yes[i]&yes[j],w=may[i]&may[j];int lo=pc(v),hi=pc(w);bool adj=bool(yes[i]&one(j)),pos=bool(may[i]&one(j));
  if(lo>2-adj||hi<2-pos){ok=false;break;}
  if(lo==2)set(i,j,false);if(hi==1)set(i,j,true);
  adj=bool(yes[i]&one(j));pos=bool(may[i]&one(j));
  if(adj==pos){int target=2-adj;if(hi==target)for(B d=w&~v;d;d&=d-1){int h=bidx(d);set(i,h,true);set(j,h,true);}
   if(lo==target){for(B d=(w&~v)&yes[i];d;d&=d-1)set(j,bidx(d),false);for(B d=(w&~v)&yes[j];d;d&=d-1)set(i,bidx(d),false);}}
 }
 if(!changed)break;
 }return ok;
 }
};
