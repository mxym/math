int stars=0;
struct Star{
 wide universe,conf[75]{},rset[190];int rl[190],ru[190],nr=0,ctr=0,limit=1000;wide all,any;bool zz=false;int sol=0;
 void add(wide mask,int l,int u){rset[nr]=mask;rl[nr]=l;ru[nr++]=u;}
 void rec(wide low,wide high){if(++ctr>limit){zz=true;return;}int best=INT_MAX;bool pos=true;wide branch=0;for(;;){wide oldL=low,oldH=high;best=INT_MAX;branch=0;
 for(int j=0;j<nr;j++){auto rr=rset[j];wide a=low&rr,b=high&rr;int A=pop(a),B=pop(b);if(A>ru[j]||B<rl[j])return;if(A==B)continue;
 if(A==ru[j])high&=~(b&~a);else if(B==rl[j])low|=b;else if(A<rl[j]||B>ru[j]){bool p=B<=ru[j]||(A<rl[j]&&(rl[j]-A<=B-ru[j]));int m=B-A;int need=p?rl[j]-A:B-ru[j];int cost=m+(need==1?0:100);if(cost<best){best=cost;pos=p;branch=b^a;}}}
 if(low&~high)return;wide c=0;for(wide w=low;w;w&=w-1)c|=conf[fst(w)];if(c&low)return;high&=~c;if(low==oldL&&high==oldH)break;}
 if(!branch){if(low!=high){branch=low^high;pos=true;best=100;}else{if(!sol++)all=low;else all&=low;any|=low;return;}}
 if(best>=100){wide one=branch&-branch;rec(low,high^one);if(!zz)rec(low|one,high);return;}
 for(wide b=branch;b&&!zz;b&=b-1){wide q=b&-b;if(pos){rec(low|q,high);high^=q;}else{rec(low,high^q);low|=q;}}}
};
bool starcheck(int lim){for(int i=0;i<75;i++){if(H[i]==L[i])continue;Star s;s.any=0;s.all=universe;s.limit=lim;for(int q=0;q<27;q++)s.add(inc[q],need[i][q],need[i][q]);for(int j=0;j<75;j++)if(i!=j){
 int c=2-pc(m[i]&m[j]);s.add((L[j]&~bit(i))|bit(j),0,c);s.add((H[j]&~bit(i))|bit(j),c,75);}
 for(wide a=H[i];a;a&=a-1){int p=fst(a);for(wide b=a&(a-1);b;b&=b-1){int q=fst(b);if(pc(m[p]&m[q])+pop((L[p]&L[q])&~bit(i))>=2-int(!!(L[p]&bit(q))))s.conf[p]|=bit(q),s.conf[q]|=bit(p);}}
 s.rec(L[i],H[i]);stars+=s.ctr;if(s.zz)continue;if(!s.sol)return false;if(!put(i,H[i]&~s.any,false)||!put(i,s.all,true))return false;}return true;}
