// Coupled additional losses for used high marks and used three-missing genuines.
// Activated numbers need not fill their total capacity.
const LL rem=d-c-2*(Q-q)-(I-g)/2;
bool local_survives=false;
for (LL ug=0;ug<=t;ug++)for (LL uq=0;uq<=q;uq++){
 if(ug+uq>rem)continue;
 LL v=g-t+ug, m=v+uq, l=k-t+ug;
 if (b>ec(m)+ec(l)+smax)continue;
 if(Q>=2 && 4<=g+Q && g+Q<=7 && b>ec(g+Q)+ec(l))continue;
 if(!Q){
  const int floors[9]={713,711,708,705,702,700,697,695,693};
  if(n<floors[f] || b>ec(m))continue;
 }
 if(Q==1 && l<=1){
  LL best=0;
  // L,H count, among the v retained genuine fields, actual product 11 and 4
  // with the sole physical mark, whether or not that mark is a partial endpoint.
  for(LL L=0;L<=v;L++)for(LL H=0;L+H<=v;H++){
   LL rr=min(L*H,2*L);if(l&&L)rr=max(rr,min(L*H,2*(L-1)+H));
   LL sg=(2*(v-l)+l*(m-1)+uq*H+rr)/2;
   LL edges=min(ec(m),ec(v)+uq*H);
   if(uq)edges=min(edges,(m*(m+1)-2*(m%3!=0)-2*L)/3);
   best=max(best,min(edges,(edges+sg)/2));
  }
  if(b>best)continue;
 }
 local_survives=true;
}
if(!local_survives)continue;

