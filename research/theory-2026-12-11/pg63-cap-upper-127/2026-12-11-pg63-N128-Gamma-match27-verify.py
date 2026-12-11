#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1



from itertools import permutations
p=(0,0,0,1,1,1);X,A,U=model(p); I={a:i for i,a in enumerate(A)};IV={v:i for i,v in enumerate(V)}
M=set()
for perm in permutations(range(5)):
 for s in product((1,2),repeat=5):
  f=lambda v:tuple(v[j]*t%3 for j,t in zip(perm,s))
  if {f(a) for a in A}==set(A) and {norm(f(x)) for x in X}==set(X):
   M.add(tuple(IV[f(v)] for v in V))
assert len(M)==8
seen=set(); reps=[]
for j in range(243):
 if j in seen:continue
 U={f[j] for f in M};assert not seen&U and j in U
 seen|=U;reps.append((j,len(U)))
assert len(seen)==243

data="0 1 5zr6eh7yq9jfa51bieep0fu5g9dhfvigyjr6kkslaimt3nhopmaqnbr7tsvntqjusmvxcwwgxbuyl4z6p\n0 2 fffqqquuussshhhzzz222kkkmmmvvv000444eee777tttbbbgggcccdddxxxiii111ooo666jjj888999\n1 1 1hg3ts4ne6vz7jn873a38bb6egufepglqhu9iz0j8fly5mktnajqwmrqdsritf4u6yvm2wscx1wyi1z4r\n1 2 0dr1wh2b75546a072b989a06btdd6xekjfnggfnhpajclkjel7pngfoztpe2qszrvwsl3t3kvxowh1xov\n2 1 0021kn2203us6lf7ilamhbytcdpdxbe6ift5g3jhp7i1gkcwlr9mgqoqepbzqayr7utsmuf4wokxh1ye8\n2 2 1rc3ku4vj5446qn7fz889aevbudcgkeo3fz7gy1hiiipajbrkcglmmm3sn6qoswqn6swoudbvaeyxyz7f\n4 1 jq40b9w3yryld0ev6xnah3nkq5v6rs9pw2215fj112isbyvdbuozm5e9nmw6gkpkjradmuga7egfitszf\n4 2 kv3gy05htms29qiw5d4iud6z718xl9o7l1b4ptxjcn0nv6wfl4rz2jcx6i0wbgq8my2uksfanp7vdbarg\n5 1 1ce3474fj6hk7tw8enab4blgcxbddoez9fv5gq6hw2jgyknuls0n6fppcqkar8zs1ttj8varw3xxrmz7q\n5 2 1013234mr5uh6yc7gt8fuaxkblwdw4edffedgp8h6sijikaxl9ymo7o7mp8grqpsh6ti5ucbwblxkay4e\n8 1 4qt65a7sy8el995azsbkic7hddpegvfmwg6miy0jw2kfzmionv3oj7pocqperugsrju8qvc6wauy4rzn4\n8 2 1tn0ule3pikey2hzpuhcmxj3qsyt4jfx7oytn8x3dqg7vvi54wc8badnis5gjmdurwba82frlv150bmgf\n9 1 0ml1cd4eg5686os7zp8py9jea72burcv4dr0edofy9iafj1hlbim4co9zpi6qnartjt5wul1vf7y0xz8t\n9 2 0201314np5om6vh8149cuascc0od8veligt5hmeigjjiglaznxao6kp4nqytse8uqxvh6w9lxuqyzwzwy\n10 1 0xy3ro5uw66a8je908aa6bmics7d4hf3cgfuhkqjw1kobllvm9gnbjod3p8xrzks5zttnun0vc5wg2zpm\n10 2 uqyszrwpuyantg4n2takwmeiecd8wlvi66sgrd22fpgx3i6v195zrsphb70a5194mo951kjfd7xcu8o4m\n11 1 202njr0eeq9w123ciuj5l6fibdnl4cgnp8mgaryhctmbhkw7eamp3qtl1vg99uo375zvfdxafy87pv4sz\n11 2 rc38wmg4uwg0veb419qxtbpinu2ez60sko3f1583nvaqj5kqk0sjhghlem8w9tc7ydibpyd7fvau2nd7y\n13 1 0011102pq3564825ld7yo8ki93ab29cjudu4f9nibcjvbkczlnvmirnz7osjpofr7sstktd5urhv4wzf8\n13 2 1od2nv3mu4645807dz805bfscp1dz7f4xg2yhr8i9rjbpkklmcgnv2ouwpjbri9sstuwow3jx7cy5fzg3\n14 1 0nl3ce4sx5md6b37788fn952ajfcxadhvfz9gloho6jr5lv1mksn4co9yrtis3tt8puumvaqwwjxg0z6r\n14 2 8ri211nehljeztqxqv7cyoibuss9a9048fdf103ehnwzzbkxyf4rpr3ltkmk655cy7480jgjibot3lv9c\n17 1 ly7v8p0tvxxgrpeb40mo9jlriduu7zpznzcayg1h1igno1985hlwm4fis7jknfyd0ccu54rt9b6853twd\n17 2 0fq17a25b3rd5lp6iu7479dtaymb61dt9ejnfkihhgiu6lp5maynejp3fqzvr0etm2u2lvqzwxxysrzbk\n27 1 i1c3uotwlm0hc4d129byqjmw9zrwvnuh4aa2fq8ggskiyvc1e3kqn7ssg2pzn9eye5zf6hkxrbt4opoj3\n27 2 1ho2du3ct4845596tn7epdv3elmfs1g3qhz7ip0j7xlmemgjnigo1hp0irj2syvtn6u2dv6lxryyxrzus\n28 1 k8d8neqf9nduu0rzqg1cnpeawultaxlkqv2p0liavzook5zyrh1ex4it5hp2253jjt667776bimdrbxwf\n28 2 o1i9jvc3uwl3pblfnk4pdqzwzi7i7z5940aavm6kx17yjmemb2bsoo6unyrynkfjv9tqq855d4pgccadx\n29 1 0381hc2yu3kj4235cdauxbilcltdx7ejoht4izaj5hkmqlp6m0innrpavrrntwmud0ve2wogxvky1sz4y\n29 2 aydztsbfzsztnqampbkkc494lgjdayy1kwowtd2227153ph0845h0pxrx3wmell531j8vvj8gnhquqfif\n30 1 1502px3oy4dc5326yw7mkaxobjmcgpd7fganhv5iitj2ektal1jmlrosdp6qsbzt4vuuhvwlwhbx0syc7\n30 2 b199xe0io6rclw2y6gi9uqf4vn6eo7od5asiugbhedj7zrzyc3vw2lxk0zyr7ms4qf8uhk0xf4q5cp2lw\n31 1 si74mnwzf0yshhtb05kkp3ngi4jz2ueoact0nr41clug6ofbppk9qvmbcavxtuiyaofs2rj1ve3gw9ddw\n31 2 0351522mw3wn4do5218iu9thacxbqkcxado4e1tffjiedk0ym9rnpboblpspqvqrl8th9u8iwn3xacyk0\n32 1 0dm11b2ek3tp5xz6hg7qo8psanfb68co9dz7ew6f8jhiti0ck3hl5nnr5oavp2yrvdtj4uuiwl0xk2zbq\n32 2 9it2410rgye8mobdv2gnjq5f7ls304bmou1esahls76hwv2dpj0h9ufq5obmjgnt7kacy5fqi3r8kprxz\n33 1 433o2x8gk0clnsa9kclq7eio3182yvh4hmnrdmtxaptwnptez0sir0fewc7fvd16oqqpmkhzgzb589jv5\n33 2 sg8327tys28an9rh7x8juks4c5od3tzk0oc5p1hedjrn9qam9zegli6tlw4g5ocjed1hp061amqbfyybf\n34 1 0jc1tr23a3yt4455hi8069osawqbmdcdwdfxf9hhbnikzjiukx3l5mmq7opkpueq1ytlbuc1vvjw8oyap\n34 2 420azcfr71ippos769b56e8zd3u57aigmusy9vhv1eklf0426eq8nrwqxh9vspooc4lfkqxwrj3cdg3ud\n35 1 hyaulb4hi3ie8a0w7y5tt2srz6wt4uyqg9gkq1xibns0qf8hkevp5pon6jv4dksmw1cz7auz0cmg2f6fd\n35 2 0jo2vc6gz7sn9b0a1ab46c2vfmkghlhlgiy7j9uko8laqmkfnneo0jqwystxtxsu6mv8hwpwxfby7izzr\n36 1 00a2393nh5lk6548jl9twab2bmfcagddxez7fy5ghth6iigujo1levmiznq6ocbq8srf8sret2rxxdysm\n36 2 0fv2ip3gr5ls6b676a8we9tgacwdklev2fjcgr3h3ojq0k8qlmfmo9n7to9mp2iq0jrd7t5kuuyvahwe8\n37 1 600z6zrzgmeviy8pfa5gja59wc7on5vodj1fsaw0uq1spx3sl2i8dhq7rym33b4e4cnjxgitkw24qob81\n37 2 0sc1993io4ls5cq7nua0bbxdcq5eehfmmg8tivak3xlz0mdknu7o5eqtrrwzs4ltg8u7nvaiw6gxk3zrw\n38 1 0a62383wv4df6ih8lc905a27buxebifjoghuhfpip0jq2kv9lx3m6lnnqp4rq9ss8zue1vmawgbxsmyyd\n38 2 0kw1982603354ms6oc8gu9loazec4qdbyew9gedhp2jhkky3lflms4n1zoc6p2hqurransqpu8gydbz0m\n39 1 s9yd2l95b775mkoj6iyc60jfep95vsh8nv0qzm3nz2letxgabik3lj2b48wrqxhi3dwqgky0ph16nmcdx\n39 2 0991xm2kx4yh5a47gy8569vga45bsicr7dnkfhdhdfibsjo3kclmfnn8oo3jqwwr7csibtztvjaxtvyl1\n40 1 2283cl4nk5gh6op8vw9rvbpucmsfz4g4iheri8njy9ljzm3jn9coh0pl5qqmrtfsi6tsgvf3w5xybozwe\n40 2 0nz1ym2353et44a523890908bkrcmkdifejefdig8vh5xifdkrblggm1yns4qh1rvqstwtwsvxuxbczzo\n41 1 mjzjguakd9wr13b386obvzh8hmxn2hcewqok7fcpsfxn3bptsug2dmfz5llq447uqekx0e1ndcywapr7o\n41 2 1iq2433eu43255a6dp7gx808bhscybdp6fr5gcehx4iq1kjjlfnnlfon9p6dq1ir2gtoouswvuyw7hybc\n42 1 1kg2403384767ce8839rub17cq9ddzebjfs1gu5hisifojwakmpljymnqnetol4pg2qavrpmsxnwoizzd\n42 2 0361702253hp4yj6037lt8pl9fzadwb82cnkdwafjdhcfiz4kihlt7mqbn1ypm9qbmrrswk1xvvyaez4i\n43 1 idqh1f339mq6pn56povwkjo0ngwgt4rm7obu1emsvgw2t2hdt6v0rzxyc993yl28ilbkels8kx1e0nd8j\n43 2 0xl1qj2243ev5dq6re7978pmauhbzccbzds0e6rfcig0phauiikj5xm7tnggpm8qf6svwuhavwsxj5z8f\n44 1 1rx2ge3515766mn7zw8939imbuzc1kenufqbgcrhfoi6jj3dkt9lkpmo5osfqh2r8ts2qte0ulayyczj8\n44 2 1nx2b94dq5jy6pc7zgauibsjc1sdq4e4pg7zhkhiauj2olramx0nfnoovp9lqlbrywsc1um7x0mywrzi5\n108 1 omtmgm5e043rgnnh47skwtx9xfv7d3b0syq5j21zlok6aeidctqrz62cbqah1rkwjzf52dsp91u8vliwy\n108 2 0bk1rs2h33n947m5pp6i87m482l93na9fbk0ejofvchxhiyijoek0bl82mlqoejpq7rs1s1rtavvtawgg\n109 1 02w18u2n54e06vj7re8wdc72ezsfyvguti47k06ltzmglnfgo1npo8qx4rq9t6hucqv9mwixxkrylpzmo\n109 2 0g21xw2i33uo57l69h73f8eb9h6avubcacogdnzeb8f05g20hfrkzel57mqmnrkpp4rknuavw1xxw1zlc\n110 1 11x3wj56v6bw7yl8c497zan3bxeckge86fvoglmh9bjtskfhl5amounhkop9pu0qait3cvq2wetxgyymp\n110 2 0f41yw2tp4zv68h7c08d892la5ibg6c07e42firg6bhsnirfjktkwcla1m75nhsrbzsljtjkueew1yypa\n112 1 08t1f926p50q61r77v8un95wargbk3ddkeqyfpzh31knemehnouot0pbiqz4rs2sybtlxuwavv7w2jyac\n112 2 0la1tq3yy4op57n6m67n589c95ga0lbi7c89dfueevfudizhjxildxnczop4p4oqbwrjfwarxq8yhjzw1\n113 1 04q3td49w5f36e27i68pg90ubojeurf70gjiibajvsllfm6bngmow4p5cq2kr3ntmxunzvx8wr7xz1zq5\n113 2 0ma1qu2ot49g5rq8wp9g4an1btsc88dxmfbbh22iizjkvkvjlydn47oayqlnrs0s0rt7wu5xvjkxu5ydl\n116 1 03w1k62ud36o5qe7si8rh9vnal3bbqd84ewvf08heckfjlptm25oz7pmuqt2r5fsamt9lunxv7gwdsyy0\n116 2 0g315f2d630g4xv5uz8owbrxd70ekyf15g21hslkhtlycm38nqnov2rmkslhtz4uauvw7wfmxbryndz6s\n117 1 04p1c92g03rk5qc7ti85y9iaa1vb2scfmdpxfljg76hstizwjknkhll37odzpjqq8gry5so2t0eyafzbd\n117 2 hlt7rpimuwdlducqw8leykb2m1b8qwygjr3sucdp7rn54btvjyg3amgziv2q10hfjo54nt6z4n56vx0h1\n118 1 0xi12z2k63m758x6oc7c084y9apaumcfld08fzsistkrumqvoiqp6dq7frpasv4tdou9kv1eww2x3gztb\n118 2 01i1i03e65oq63e7h99usbvudmwe71fkzg22h97itlkzfmrmn44oq5pbxq5os8tts8ulhwx3xpby6vzfk\n119 1 05p1fb3yg5zl7uh84x98rawcbc6cxtdekerzfhdh12j74kb0nnep9iqdwrjosp3uq1vs5wv9xafykqz0j\n119 2 24f3al4qo5bi7c28suazqbpyc27d14elxfueghzh78itmjxgl3amitn55oo6pybq9wsedtdcu8swjhxgj\n121 1 03x17r28t3ol4vg5m86la72p8bqac5bycczudfnehff0bgtskdhl59ma0o6dqgoreys4itkwvq1y1jzr4\n121 2 ktg0blm76cwmifpwrbla2rdi9yrjeq79js8vtgknit40dglsbxod4015c6m73zwuhnevfqjehnuvs85c1\n122 1 0av1i324q4m85f16e07xk9oiag9cztdupe94fqxgpri67j12kszlkcm7bodyp2mqcwrw6sjuwlox5nz0h\n122 2 0h01nb3qu7xs8yr91ka2mboycctda9elzgzjimvjjwk91lrnmvin3aogep6pqu3s7xukgvdcxs7ybozel\n125 1 02y1xi23w4n95c27h484zabrbl3cupdzvfysgghhfcksxlkdnwoo1kqrbr5est5tq0uanw7mx0jyduzo6\n125 2 fky23g72d6opxaqos1yu6e98ddtnnrhwhaqxzen3g280kvcc0j098e11i5f3m44p6ol55sz7kyfubuqxa\n126 1 0as1qk2te42p55t6n98k1agbbogcdng67iijjvuk34lrvm82nuwos0qz6r0mslxtcru1cv4hxy3ybfzjy\n126 2 1vpl8046mflyr2vungmb3qs1diozt7j49pq6kxd9eaodixmfbows5xh125j88wr0aknguyfl7zt6pqa9e\n127 1 3k52xi44uwo6e97ucrpho6znbumc51qnsmrvlmdhdcjvtklfs7gtp2yy37wkx6loex00w9bpztad28v3e\n127 2 0xz1ou21i3i04j856l6l584j9vvacad53erhf36hfqi21j84kqnlnomyfnewos2rhesbsuz7v7yykdz0x\n128 1 16p2wg33x4pe55u6n88xc98qak2bulca7ddmevofrzh10ilnkehlsymcinb1pfwsz9tt4uhvvyawmry4k\n128 2 0zy2ww3bl4ys59j65m8vv9oxbl3c06dhoe40fiqgnthpcirejdpl3bm65ntgox9pchreitgnuffys4zar\n130 1 qagl83jdc76vuwbefmk78ftqs9lpv243o05rththzzcb5mnd60p1e95i4bm0api9qjvr1gxwz4k32xnkf\n130 2 6bilplhwgd2456nuu8aqwrej2lb7m7ffvz4st9tc35y1yshk4sz3trggxjreqjfbi6edui7awaqnnokyc\n131 1 5tj8m36qci11xlqhyx7g52i2qw7snym7arcwkxopr83pkw9ea3ubzfujvt6gvepl26eflgb9d5040rcdm\n131 2 02h2bm34c4n66tw9dbbfacrgdjofxnggyh02iskjodkislmpmpln64oz9pcjqq5ru3skit9uu3rx1xzlf\n134 1 v1dekjnxqubn4tic50ijhmqsbl12n6yy2zz30sfae5rrb6vg10wxuaq3l52osgt3okj89da7l68oipgce\n134 2 znf15evt8s3o84i5e1b9casvgltemwop7xarpdh7uywv606d9cb20ji13lommkqfzny7unfzcb9dhpk82".strip().splitlines()
assert len(reps)==48 and len(data)==96
base36='0123456789abcdefghijklmnopqrstuvwxyz'
for (q,sg),row in zip(((j,s) for j,t in reps for s in (1,2)),data):
 jj,ss,l=row.split();assert (q,sg)==(int(jj),int(ss))
 W=[tuple(base36.index(z) for z in l[i:i+3]) for i in range(0,len(l),3)]
 assert len(W)==27 and all(len({z[i] for z in W})==27 for i in range(3))
 assert all(add(A[a],A[b])==add(V[q],A[c],sg) for a,b,c in W)
print('N128 Gamma true disjoint 27 matching exact: 243 shifts × both signs, 48 × 2 certificate rows')
