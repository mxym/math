#define main oldfront
#include "front.cpp"
#undef main
int main(int ac,char**av){assert(ac==2);int n=atoi(av[1]);L a,b;Set s;long long c=0,r=0;int z=16-n;int u=(1<<z)-1;col.clear();if(z)col.push_back(u);col.push_back(65535^u);while(scanf("%llu%llu",&a,&b)==2){c++;U q=U(a)<<64|b,g=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(q>>pos(i,j)&1)g|=U(1)<<pos(i+z,j+z);if(psd(g,z)){r++;s.insert(can.run(g,false));}}vector<U>v(s.begin(),s.end());sort(v.begin(),v.end());for(U g:v){U q=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(g>>pos(i+z,j+z)&1)q|=U(1)<<pos(i,j);print(q);}fprintf(stderr,"attach%d input%lld PSD%lld canon%zu\n",n,c,r,s.size());}

