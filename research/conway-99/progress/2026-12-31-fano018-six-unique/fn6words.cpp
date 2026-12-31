#include<bits/stdc++.h>
using namespace std;using u=uint32_t;int pc(u x){return __builtin_popcount(x);}int ix(u x){return __builtin_ctz(x);}
u groups[37];u* g=groups+5;u FP[2],FN[2],BP[2],BN[2],W[2],ban[32];int H[2][32],upper[2];vector<u> sub[2];
vector<u>go(){
 for(int i=0;i<32;i++){ban[i]=0;for(int j=0;j<32;j++)if(i!=j&&pc(g[i]&g[j])>=2-int((g[i]>>j)&1))ban[i]|=1u<<j;}
 for(int t=0;t<2;t++){u a=groups[3+t];int k=20+t*6;FP[t]=(a&1023)|(7u<<k);FN[t]=(a&~1023u)|(56u<<k);BP[t]=((1023u<<10)&~a)|(7u<<k);BN[t]=(1023u&~a)|(56u<<k);W[t]=0;upper[t]=1;sub[t]={0};
 for(u x=FP[t];x;x&=x-1)for(u y=FN[t];y;y&=y-1)sub[t].push_back((x&-x)|(y&-y));for(int i=0;i<32;i++){if(!((FP[t]|FN[t])>>i&1)&&!(g[i]&(FP[t]|FN[t])))W[t]|=1u<<i;H[t][i]=pc(g[i]&BP[t]);if(!((BP[t]|BN[t])>>i&1)&&H[t][i]==3)upper[t]=0;}}
 u shared=(FP[0]|FN[0])&(FP[1]|FN[1]),free=~(FP[0]|FN[0]|FP[1]|FN[1]);int v=(3*pc(shared)+5*pc(W[0]&(FP[1]|FN[1]))-12)/2;
 vector<u> out;for(u x:sub[0])for(u y:sub[1]){if((x^y)&shared)continue;if(!x&&!y&&pc(W[0]&W[1])==v)continue;
 for(u w=free;;w=(w-1)&free){u m=w|x|y;bool ok=true;for(int t=0;t<2;t++){int ha=pc(m&BP[t]);if(ha!=pc(m&BN[t])||ha>2+upper[t]||pc(m&W[t])>(((t?y:x)!=0)?3:0)){ok=false;break;}}
 if(ok){for(u a=m;a;a&=a-1)if(m&ban[ix(a)]){ok=false;break;}}
 if(ok){for(int i=0;i<32;i++)if(pc(m&g[i])>2-int((m>>i)&1)){ok=false;break;}}
 if(ok)out.push_back(m);if(!w)break;}}
 sort(out.begin(),out.end());assert(unique(out.begin(),out.end())==out.end());return out;
}
int main(){ifstream f("fn6two.bin",ios::binary);ofstream o("fn6two.words",ios::binary);int t=0;long long s=0;while(f.read((char*)groups,sizeof(groups))){auto v=go();u k=v.size();o.write((char*)&k,4);o.write((char*)v.data(),4*k);s+=k;t++;}cerr<<t<<" boards, "<<s<<" total columns\n";}
