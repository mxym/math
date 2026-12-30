#define main oldmain
#include "front17.cpp"
#undef main
int main(){L h,m,l;while(scanf("%llu%llu%llu",&h,&m,&l)==3){print(can.run(U((X(m)<<64)|l,h),true));}}
