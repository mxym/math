string path75;
using wide=__uint128_t;
wide bit(int j){return (wide)1<<j;}
int pop(wide y){return __builtin_popcountll((uint64_t)y)+__builtin_popcountll((uint64_t)(y>>64));}
int fst(wide y){uint64_t a=y;return a?__builtin_ctzll(a):64+__builtin_ctzll((uint64_t)(y>>64));}
u special[28]; long long leafs=0,beyond=0; int mode=1,branchcap=200,inn=0,loose=0;long long fullG=0,keepB=0,totalInner=0;
struct Actual{u m[75];wide L[75]{},H[75],inc[27]{}, universe=bit(75)-1;int need[75][27];bool change=false;
 bool put(int i,wide a,bool present){if(present){if(a&~H[i])return false;a&=~L[i];L[i]|=a;for(wide s=a;s;s&=s-1)L[fst(s)]|=bit(i);}else{if(a&L[i])return false;a&=H[i];H[i]&=~a;for(wide s=a;s;s&=s-1)H[fst(s)]&=~bit(i);}change|=(a!=0);return true;}
 bool run(int *v,B chosen){
 int n=0;for(int i=0;i<28;i++)m[n++]=special[i];for(int c=chosen._Find_first();c<MX;c=chosen._Find_next(c))m[n++]=cards[c].mask;
 for(int h=0;h<2;h++)for(int i=0;i<5;i++)for(int j=0;j<5;j++){int z=v[idx(4+h,i,j)];for(int a=0;a<z;a++){assert(n<75);m[n++]=(1u<<(4+10*h+i))|(1u<<(9+10*h+j));}}int wb=5*pc(W[0]&(sm[2]|sm[3]))/2;while(wb--){assert(n<75);m[n++]=0;}assert(n==75);
 for(int i=0;i<n;i++){H[i]=universe^bit(i);for(int b=0;b<24;b++)if(m[i]>>b&1)inc[b]|=bit(i);for(int t=0;t<2;t++)if(!(m[i]&(15|sm[2*t]|sm[2*t+1])))inc[24+t]|=bit(i);}
 inc[26]=universe;for(int i=0;i<n;i++){for(int j=0;j<i;j++){int c=pc(m[i]&m[j]);if(c>2)return false;if(c==2){H[i]&=~bit(j);H[j]&=~bit(i);}}for(int b=0;b<24;b++)need[i][b]=2-int(m[i]>>b&1)-pc(m[i]&g[b]);for(int t=0;t<2;t++)need[i][24+t]=3*int(!(inc[24+t]&bit(i)))-pc(m[i]&W[t]);need[i][26]=14-pc(m[i]);}
 inn=0;bool ans=search();totalInner+=inn;if(ans){beyond++;static ofstream output(path75,ios::binary);uint32_t k32=k;output.write((char*)&k32,4);output.write((char*)m,sizeof m);if((beyond%200)==1)output.flush();}return false;}
 bool search(){if(++inn>branchcap){keepB++;return true;}const int n=75;for(int it=0;;it++){change=false;for(int i=0;i<n;i++)for(int b=0;b<27;b++){
 int r=need[i][b];wide must=L[i]&inc[b],allowed=H[i]&inc[b];int lo=pop(must),hi=pop(allowed);if(r<lo||r>hi)return false;
 if(r==lo){if(!put(i,allowed&~must,false))return false;}else if(r==hi){if(!put(i,allowed,true))return false;}
 }
 if(mode>=2)for(int i=0;i<n;i++)for(int j=0;j<i;j++){int c=pc(m[i]&m[j]);wide lo=L[i]&L[j],hi=H[i]&H[j];int a=c+pop(lo),b=c+pop(hi);int can=!!(H[i]&bit(j)),must=!!(L[i]&bit(j));if(a>2-must||b<2-can)return false;
 if(a==2){if(!put(i,bit(j),false))return false;can=0;}if(b==1){if(!put(i,bit(j),true))return false;must=1;}
 if(a==2-must){if(!put(i,L[j]&~lo,false)||!put(j,L[i]&~lo,false))return false;}if(b==2-can){if(!put(i,hi,true)||!put(j,hi,true))return false;}
 }
 if(!change)break;}
 int best=1000,pick=-1;wide al=0;bool positive=true;for(int i=0;i<75;i++)for(int j=0;j<27;j++){wide w=(H[i]^L[i])&inc[j];int m=pop(w);if(!m)continue;int rem=need[i][j]-pop(L[i]&inc[j]);int r=min(rem,m-rem);int cost=(r==1?m:100+m);if(cost<best){best=cost;pick=i;al=w;positive=(rem*2<=m);}}
 if(pick<0){fullG++;return true;}if(best>=100){int j=fst(al);al=bit(j);wide saveL[75],saveH[75];memcpy(saveL,L,sizeof L);memcpy(saveH,H,sizeof H);for(bool s:{false,true}){memcpy(L,saveL,sizeof L);memcpy(H,saveH,sizeof H);if(put(pick,al,s)&&search())return true;}return false;}
 wide savedL[75],savedH[75];memcpy(savedL,L,sizeof L);memcpy(savedH,H,sizeof H);wide skips=0;for(wide a=al;a;a&=a-1){wide one=a&-a;memcpy(L,savedL,sizeof L);memcpy(H,savedH,sizeof H);if(put(pick,skips,!positive)&&put(pick,one,positive)&&search())return true;skips|=one;}return false;}

};
