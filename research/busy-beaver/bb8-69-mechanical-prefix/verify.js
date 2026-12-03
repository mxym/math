function verify(out = console.log) {
  const letters = "ABCDEFGH";
  const REF = "1RG1RA_1RC1LB_1RA0RH_0LE0LD_0LB1LE_0LH1RA_0RD1RZ_0LD0RF";
  const HI = [
    "1RB0RF_0RC1RG_0LD0LC_0LE1LD_1RA1LE_0LC0RH_1RB1RG_0LF1RG",
    "1RB1RA_0RC???_0LD0LC_0LE1LD_1RF1LE_1RA0RG_0LC0RH_0LG1RA",
    "1RB1RA_0RC1RA_0LD0LC_0LE1LD_1RF1LE_1RB0RG_0LC0RH_0LG1RA",
    "1RB1RA_0RC???_0LD0LC_0LE1LD_1RF1LE_1RH0RG_0LC0RH_0LG1RA"
  ];
  const J = [
    "1RB0RF_0RC1RG_0LD0LC_0LE1LD_1RA1LE_0LC0RH_1RB1RA_0LF1RG",
    "1RB1RF_0RC1RA_0LD0LC_0LE1LD_1RF1LE_1RB0RG_0LC0RH_0LG1RA"
  ];
  const U = [
    "1RB1RA_0RC???_0LD0LD_0LE1LD_1RF1LE_1RA0RG_0LC0RH_0LG1RA",
    "1RB1RA_0RC???_0LD0LD_0LE1LD_1RF1LE_1RH0RG_0LC0RH_0LG1RA"
  ];
  const ok = (test, message) => { if (!test) throw Error(message); };
  const equal = (x,y) => JSON.stringify(x) === JSON.stringify(y);
  const tab = L => L.replace(/_/g, "").match(/.{3}/g);
  const fmt = x => x.join("").match(/.{6}/g).join("_");
  const sorted = s => Array.from(s).sort((a,b)=>a-b);
  function run(L, count, head=0, state="A", ones=[]) {
    const T=tab(L), a=new Set(ones), film=[];
    let h=head,q=letters.indexOf(state),mi=Infinity,ma=-Infinity;
    for(let t=0;t<count;t++) {
      ok(q>=0 && q<8,"premature Z");
      const b=+a.has(h), op=T[2*q+b];
      ok(op!=="???","a claimed unread clause was used");
      film.push({t,h,q:letters[q], b, w:+op[0], d:op[1], op});
      mi=Math.min(mi,h); ma=Math.max(ma,h);
      if(op[0]==="1")a.add(h);else a.delete(h);
      h += op[1]==="R"?1:-1; q=letters.indexOf(op[2]);
    }
    return {h,q:letters[q]??"Z",ones:sorted(a),mi,ma,film};
  }
  function enumerate(film) {
    const n=film.length, instr=Array(16).fill(null), positions=Array.from({length:8},()=>[]);
    const bad=Array.from({length:n},()=>new Uint8Array(n)), found=[];
    const bits=film.map(a=>a.b), ops=film.map(a=>2*a.w+Number(a.d==="R"));
    for(let i=n-2;i>=0;i--) for(let j=n-1;j>i;j--) {
      if(bits[i]===bits[j] && (ops[i]!==ops[j] || (j+1<n && bad[i+1][j+1])))
        bad[i][j]=bad[j][i]=1;
    }
    // Only the order in which working-state names are first encountered is standardized.
    function dfs(i,q,k) {
      if(i===n) { found.push(fmt(instr.map(v=>v?v[1]:"???"))); return; }
      if(positions[q].some(j=>bad[i][j])) return;
      positions[q].push(i);
      const s=2*q+bits[i], v=instr[s], o=ops[i];
      if(v) {
        if(v[0]===o) dfs(i+1,v[2],k);
      } else {
        for(let r=0;r<=Math.min(k,7);r++) {
          instr[s]=[o,film[i].w+film[i].d+letters[r],r];
          dfs(i+1,r,r===k?k+1:k);
        }
        instr[s]=null;
      }
      positions[q].pop();
    }
    dfs(0,0,1);
    return found.sort();
  }
  const ref=run(REF,79).film;
  for(const [n, total, partial] of [[69,12,4],[74,6,2],[78,6,2],[79,4,2]]) {
    const rows=enumerate(ref.slice(0,n));
    ok(rows.length===total && rows.filter(x=>x.includes("?")).length===partial,"counts at "+n);
    ok(new Set(rows).size===rows.length,"duplicate canonical rows");
    ok(HI.every(x=>rows.includes(x)),"missing high schema at "+n);
    if(n===69) {
      ok(U.every(x=>rows.includes(x)),"missing U");
      ok(equal(rows.filter(x=>x.includes("?")),HI.concat(U).filter(x=>x.includes("?")).sort()),"other omitted clause at 69");
    }
    if(n===74||n===78)ok(equal(rows,HI.concat(J).sort()),"different J set");
    if(n===79)ok(equal(rows,HI.slice().sort()),"different high set");
    out("N="+n+" complete="+(total-partial)+" partial="+partial);
    for(const x of rows)out("  "+x);
  }

  // Letters in the map strings give new destinations for the old states A through H.
  function relabel(L,map) {
    const ans=Array(16).fill("???"), T=tab(L);
    for(let s=0;s<8;s++) for(let b=0;b<2;b++) {
      const k=2*letters.indexOf(map[s])+b, a=T[2*s+b];
      ans[k]=a.slice(0,2)+(a[2]==="Z"?"Z":map[letters.indexOf(a[2])]);
    }
    return ans;
  }
  const b= relabel(REF,"AEFCDHBG"); b[3]="???"; // old G1; normal A0 successor is zero.
  ok(fmt(b)===HI[1],"S1 map");
  let v=b.slice();v[10]="1RB";v[3]="1RA";ok(fmt(v)===HI[2],"S2 typed alias");
  v=b.slice();v[10]="1RH";ok(fmt(v)===HI[3],"S3 typed alias");
  const s0=relabel(REF,"GEACDHBF");
  s0[2]="0RC"; s0[3]="1RG"; s0[0]="1RB"; // typed true-first alias, then initial duplicate.
  ok(fmt(s0)===HI[0],"S0 map");
  // These are algebraic table identities, not evidence for the two actual high guards.
  out("All four high state mappings verified; full transfer uses the two proven guards.");

  for(const [i,L] of J.entries()) {
    const boot=run(L,219), p=run(L,79).film.at(-1);
    ok(p.t===78 && p.h===-4 && p.w===0 && p.d==="R","J first change");
    ok(boot.h===-15 && boot.q==="E" && equal(boot.ones,[-13,-12,-11,-10,-4]),"J cold entry");
    const local=run(L,14,0,"E",[2,3,4,5,7,29]);
    ok(local.h===-2&&local.q==="E"&&equal(local.ones,[0,1,2,3,7,29]),"J macro final");
    ok(local.mi===-1&&local.ma===6,"J read fence");
    ok(!L.includes("Z"),"J full without halt");
    out("J"+(i+1)+": t78 erased, t219 enters exact 14-step/left-2 drift");
  }
  for(const [i,L] of U.entries()) {
    const test=L.replace("???","1RZ");
    const boot=run(test,506);
    ok(boot.h===-32&&boot.q==="E"&&equal(boot.ones,[-31,-30,-29,-28,-25,-22,-15,-8,-1]),"U cold entry");
    ok(!boot.film.some(a=>a.q==="B"&&a.b===1),"U boot read dormant slot");
    const T=[10,17,24,99], m=run(test,121,0,"E",[1,2,3,4,7,...T]);
    ok(m.h===-7&&m.q==="E"&&equal(m.ones,[-6,-5,-4,-3,0,3,...T]),"U macro final");
    ok(m.mi===-6&&m.ma===8,"U macro read fence");
    ok(!m.film.some(a=>a.q==="B"&&a.b===1),"U macro read dormant slot");
    out("U"+(i+1)+": boot="+JSON.stringify([boot.h,boot.q,boot.ones])+" motifEnd="+JSON.stringify([m.h,m.q,m.ones])+" read="+JSON.stringify([m.mi,m.ma])+"; no B1");
  }
}

verify();
