#define main front_main
#include "front.cpp"
#undef main
int main(){L a,b;Set s;int nt=0,pr=0;while(scanf("%llu%llu",&a,&b)==2){U z=U(a)<<64|b;nt++;if(psd(z,0)){pr++;s.insert(can.run(z,true));}}vector<U>V(s.begin(),s.end());sort(V.begin(),V.end());for(U g:V)print(g);fprintf(stderr,"expand %d rank12 %d unique %zu\n",nt,pr,V.size());}
