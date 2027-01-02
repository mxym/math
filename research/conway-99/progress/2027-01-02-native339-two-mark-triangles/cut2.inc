// Exceptional side identities: coarse maximum cut for every physical mark graph.
 LL xb=min(smax,(g*(Q*Q/4)+Q*((Q-1)*(Q-1)/4))/2);
 if(b>ec(m)+ec(l)+xb)continue;
 if (!Q) {
  if(m<=9 && l<=1 && b>15)continue;
  const int oldtab[3][4]={{24,25,27,29},{31,32,35,37},{36,39,43,46}};
  if(7<=m&&m<=9&&l<=3&&2*b>oldtab[m-7][l])continue;
  // All actual singleton edges with two strong endpoints are locked and already covered by the two units.
  if(2*b>ec(m)+ec(l)+2*(m-l))continue;
 }
 if(Q<=2) {
  LL nv=v-l;
  LL singles=nv*nv/4+(C2(m)-C2(nv))+ec(l);
  if(2*(b-xb)>ec(m)+ec(l)+singles)continue;
 }
