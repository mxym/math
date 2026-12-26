const reps=["aaaaaaaaaaaaaabaaaabdaaabcdaaaabcadbaaacbbccaaaacbcbacbaacbbaabbbbacabbaabbbbacaabbaabbbbaa","aaaaaaaaaaaaaabaaacbbaabdaacaacabbaaaadbaaaacacaabbababacbbbbaaaadcaaabbabababcabbbbaaaabad"];for (const word of reps){
const G=Array.from({length:14},()=>Array(14).fill(7));let x=0;for(let i=0;i<14;i++)for(let j=0;j<i;j++)G[j][i]=G[i][j]=[1,-1,2,-2]['abcd'.indexOf(word[x++])];
const counts=[0,0,0,0], ex=[];for(let i=0;i<14;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){const a=[G[i][j],G[i][k],G[j][k]],h=a.filter(t=>Math.abs(t)==2).length;if(a[0]*a[1]*a[2]<0){counts[h]++;if(!ex[h])ex[h]=[i,j,k]}}
if(!counts[1])throw Error("one-heavy negative triangle missing");console.log("negative triples by number of heavy edges",counts,"one example",ex[1]);}
