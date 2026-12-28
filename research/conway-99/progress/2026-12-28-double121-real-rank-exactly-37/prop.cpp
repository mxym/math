#include "panel.hpp"
struct XCol {Col m;int ur,vr; long long b;};
#include "prop.hpp"
int main(int ac,char**av){ini();int key,w,x,mu,r;ll u,v;ifstream extra(av[1]);while(cin>>key>>u>>v>>w>>x>>mu>>r){auto a=make39(u,v,w,x);int n;extra>>n;vector<XCol>C(n);map<int,int>ids[2];
 for(auto&t:C){extra>>t.m;for(int s=0;s<2;s++){int q=t.m>>(3+12*s)&4095;if(!ids[s].count(q)){int z=ids[s].size();ids[s][q]=z;}(s?t.vr:t.ur)=ids[s][q];}}
 assert(ids[0].size()==60&&ids[1].size()==60);Prop P(a,C);cout<<P.phase<<" "<<P.iters<<" "<<P.priceGap<<" "<<P.kept<<"\n"<<flush;}}
