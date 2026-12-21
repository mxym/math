# Contact moment for a repeated common-star high-exchange image

Zhang, Yongxian

Use the assumptions and output of the [common-star high-exchange transport](2026-12-21-337-common-star-high-exchange-unified.md). If a given output \(g\) at exchange \(r=20\) or \(21\) has two unordered decompositions, they recover the same \(P,p\) and moving set \(D\). Let \(e\) be the induced same-shore edge number in either shore of the exchange sign vector \(\delta\); the row equation gives the same number on both shores. Then
\[
 r=20 \Longrightarrow e\le10,\qquad r=21\Longrightarrow e\le11 .
\]
This paragraph does not tighten the bound of three decompositions.

To see the underlying exact identity, take the two half-sum/half-difference neutral fields \(f,h\) of norms \(2a,2b\), respectively. Their supports partition \(D\), and their shores are independent by absence of 228 and 230: \((a,b)=(10,10)\) or \((10,11)\). Each of the four cross-shore edge counts is \(e\), by the neutral equation at vertices outside either support and the induced same-shore count for \(\delta=f+h\).

Write \(h_f(x)=d_{f=1}(x)=d_{f=-1}(x)\) when \(f(x)=0\); likewise for \(h_h\). Put \(\phi(x)=(x-1)(x-2)/2\). For a short field with shore size \(a\), the zero-layer height sum is \(10a\), and its pair sum is \(\sum\binom{h_f}{2}=a(a-1)-6a\) (every positive pair is nonadjacent; each negative site has four positive neighbors). Thus its total \(\phi\) is \(99+a^2-19a\). On \(D\) the height in the *other* field is \(s(x)=(d_D(x)-4)/2\), and its sum on either support is \(2e\). On \(D^c\) put \(H(x)=h_f(x)+h_h(x)=d_D(x)/2\). Then \(\sum_{D^c}H=10(a+b)-4e\), and \(\sum_{D^c}h_fh_h=2ab-9e\): summing the two-positive-shore common-neighbor ledger gives \(2ab-e\) globally, and each of the two negative shores contributes \(4e\) in \(D\). Expanding \(h_fh_h=H-1-\phi(h_f)-\phi(h_h)+\binom{H-2}{2}\) on \(D^c\) now gives the exact identity
\[
 \sum_{x\in D}\phi(s(x))+\sum_{x\notin D}\binom{H(x)-2}{2}
  =(a+b)^2-31(a+b)+297-5e,
\]
where \(\binom z2=z(z-1)/2\) also for negative \(z\). The constant before \(5e\) is 87 at \(r=21\) and 77 at \(r=20\).

Here is the original wide-wing ledger used to lower-bound the left side. In either input let \(B\) be the eight negative private sites at \(q\) and \(F\) its 17 far negatives. The [endpoint edge ledger](2026-12-21-337-common-star-exchange-endpoint.md#ten-to-one-endpoint-price) gives \(e(B\cup F)=16\). The common negatives removed from \(B\cup F\) to form one moving shore are \(I\); let \(m=16-e\), \(j=e(I)\). Since the two moving shores are disjoint and each input has \(16\) edges in its own \(B\cup F\), exactly \(2(m-j)\) edges leave \(I\) for \(D\). Thus \(I\) contains at least \(|I|-(m-j)\) vertices of height \(H=0\), each contributing 3. The root \(p\) is another such site, as \(D\) misses its closed star.

Let \(O\) be the \(p\)-private common zero four, and let \(K=e(O,I)\). Each \(O\) site has seven negative neighbors in either input; it has one fixed negative neighbor in the matching of the \(p\)-link, and its other fixed negative neighbors lie in \(I\). So it has \(H=6-d_I(x)\). Together the four sites contribute at least \(24-3K\), using \(\binom{4-k}{2}\ge6-3k\). For \(v\in I\cap B\), exactly two common neighbors with \(p\) split between \(O\) and old negative neighbors outside \(B\cup F\). Its full negative degree is three, hence \(d_O(v)=d_{B\cup F}(v)-1\). For \(v\in I\cap F\) its full negative degree is two, giving \(d_O(v)=d_{B\cup F}(v)\). Summing, \(K=m+j-|I\cap B|\).

At \(r=21\), \(I\) consists of four private negatives; \(q\) has \(H=4\) and adds one. The lower bound is therefore
\[
 (24-3(m+j-4))+3(4-m+j)+3+1=52-6m .
\]
Since \(m=16-e\), the exact identity gives \(11e\le131\), hence \(e\le11\).

At \(r=20\) there are two cases. If \(t=1,u=0\), \(I\) has five private negatives and \(q\) has \(H=3\), giving lower bound \(57-6m\). If \(t=0,u=1\), \(I\) has four private and one far negative and \(q\) has \(H=4\), giving \(55-6m\). In either case the 77 identity gives \(e\le10\). All named sets are disjoint from \(p,q\) and \(O\) where their contributions are added.

