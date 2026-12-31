#include <bits/stdc++.h>
using namespace std;using u=uint32_t;using ul=uint64_t;using G=array<u,20>;int pc(u m){return __builtin_popcount(m);}int ix(u a){return __builtin_ctz(a);}
struct Card{int z,id;u mark,out[6],inside[6];};static_assert(sizeof(Card)==60);
G g;int ec(u a,u b){int n=0;for(;a;a&=a-1)n+=pc(g[ix(a)]&b);return n;}
bool roles(const Card&a,const Card&b){u common=a.mark&b.mark;u p=common&1023,n=common>>10;int c=pc(p);
 if((c!=1&&c!=2)||pc(n)!=c||ec(p,n<<10)!=c*c)return false;
 for(auto q:{&a,&b}){u am=q->mark^common;if(c==1){int ce=ec(am&1023,am&~1023u);if(ce<6||ce>7)return false;}}
 for(int i=0;i<6;i++){u x=a.out[i]&b.mark,y=b.out[i]&a.mark;if(pc(x&1023)>1||pc(x>>10)>1||pc(y&1023)>1||pc(y>>10)>1)return false;}
 return true;
}
vector<u> subst(u kpos,u kneg,int sign){vector<u>v;if(kpos>1||kneg>1)return v;if(!kpos&&!kneg)v.push_back(0); for(u a=1;a<8;a<<=1)for(u b=8;b<64;b<<=1){u h=(!kpos?a:0)|(!kneg?b:0);v.push_back(h);}sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());return v;}
struct Merge{
 array<u,32> GG{};u Fpos[2],Fneg[2],Bpos[2],Bneg[2],support[2],priv[2];vector<u> rows[6],cols[6];u col[6]{};int ct[7]{};
 Merge(const Card&a,const Card&b){for(int j=0;j<20;j++)GG[j]=g[j];const Card*tab[2]={&a,&b};
  for(int k=0;k<2;k++){int st=20+6*k;auto& ar=*tab[k];priv[k]=63u<<st;Fpos[k]=(ar.mark&1023)|(7u<<st);Fneg[k]=(ar.mark&~1023u)|(56u<<st);Bpos[k]=((1023u<<10)&~ar.mark)|(7u<<st);Bneg[k]=(1023u&~ar.mark)|(56u<<st);support[k]=Fpos[k]|Fneg[k];for(int i=0;i<6;i++){GG[st+i]=ar.out[i]|(ar.inside[i]<<st);for(u s=ar.out[i];s;s&=s-1)GG[ix(s)]|=1u<<(st+i);}}
  for(int i=0;i<6;i++){u a0=a.out[i]&b.mark,b0=b.out[i]&a.mark;rows[i]=subst(pc(a0&1023),pc(a0>>10),1);cols[i]=subst(pc(b0&1023),pc(b0>>10),1);}
 }
 bool ok()const{for(int j=0;j<32;j++)for(int k=0;k<j;k++)if(pc(GG[j]&GG[k])>2-int((GG[j]>>k)&1))return false;return true;}
 bool end()const{u blinds[2]{};for(int k=0;k<2;k++){u blind=0;for(int i=0;i<32;i++)if(!(support[k]>>i&1)&&!pc(GG[i]&support[k]))blind|=1u<<i;
   blinds[k]=blind;for(u m=blind;m;m&=m-1)if(GG[ix(m)]&blind)return false; // actual zero roots W are independent
   for(int i=0;i<32;i++){int p=pc(GG[i]&Fpos[k]),n=pc(GG[i]&Fneg[k]);if(!((support[k]>>i)&1)&& (p!=n||p>1))return false; // full F known
      if(!((Bpos[k]|Bneg[k])>>i&1)){if(pc(GG[i]&Bpos[k])!=pc(GG[i]&Bneg[k])||pc(GG[i]&Bpos[k])>3)return false;}}
 }
 int t=pc(support[0]&support[1]),u=pc(blinds[0]&support[1]),v=pc(blinds[1]&support[0]);
 if(u!=v||u!=2*pc(blinds[0]&Fpos[1])||v!=2*pc(blinds[1]&Fpos[0]))return false;
 if((t==2&&u!=2)||u>2||2*pc(blinds[0]&blinds[1])>3*t+5*u-12)return false;
 for(int k=0;k<2;k++){int h[4]={};if(pc(blinds[k])>15)return false;for(int i=0;i<32;i++){if(!(support[k]>>i&1)&&!(blinds[k]>>i&1)&&pc(GG[i]&blinds[k])>3)return false;if(((Bpos[k]|Bneg[k])>>i&1)==0)h[pc(GG[i]&Bpos[k])]++;}
 if(h[3]>1||h[0]+h[3]>9||h[2]+3*h[3]>18)return false;}
 return true;}
 vector<ul>* outs=nullptr;bool dfs(int s){if(s==6){if(!end())return false;if(!outs)return true;ul t=0;for(int i=0;i<6;i++)t|=(ul(GG[20+i]>>26)<<(6*i));outs->push_back(t);return false;}for(u w:rows[s]){bool okc=true;for(int j=0;j<6;j++){u a=col[j]+(((w>>j)&1u)<<s);bool found=false;for(u e:cols[j])if(((e^a)&((2u<<s)-1))==0){found=true;break;}if(!found){okc=false;break;}}
 if(!okc)continue;for(int j=0;j<6;j++)if(w>>j&1)GG[26+j]|=1u<<(20+s),col[j]|=1u<<s;
 GG[20+s]|=w<<26;if(ok()&&dfs(s+1))return true;GG[20+s]&=~(w<<26);for(int j=0;j<6;j++)if(w>>j&1)GG[26+j]&=~(1u<<(20+s)),col[j]&=~(1u<<s);}
 return false;}
};
