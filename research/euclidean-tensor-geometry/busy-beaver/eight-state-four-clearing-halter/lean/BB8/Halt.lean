import BB8.Stages
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

theorem even_stable {k b : Nat} (h : GoodOut k b) (e : b%2=0) : b%125=68 := by
  have h' := h.2; simpa [stable,e] using h'

private theorem shift (l a b m c : Nat) (h : l+a=b) (z : (a+c)%m=0) :
    l%m=(b+c)%m := by
  rw [← h,Nat.add_assoc,Nat.add_mod l (a+c),z,Nat.add_zero,Nat.mod_mod]

private theorem decomp (k b e : Nat) (hk : 40≤k) (hb : 2*k+100≤b) (he : 1≤e) (hh : e≤3) :
  stageK k (b+1-k) e + (4*(k/5)+(k%5+e-1)) = b := by
  unfold stageK;omega

private theorem stepParity (L q B c : Nat) (h : L+(4*q+2*c)=B) (par : B%2=0) : L%2=0 := by
  omega

private theorem baseResidue (B L : Nat) (h : L+20920706402=B) (m : B%125=68) (par : B%2=0) :
    L%125=41 ∧ L%2=0 := by
  have s := shift L 20920706402 B 125 98 h (by decide)
  rw [Nat.add_mod B, m] at s
  exact ⟨s,by omega⟩

private theorem nextResidue (K B L : Nat) (h : L+(4*(K/5)+2)=B)
    (k : K%125=41) (m : B%125=68) (p : B%2=0) : L%25=9 ∧ L%2=0 := by
  have q : K/5%25=8 := by rw [← Nat.mod_mul_right_div_self];change K%125/5=8;rw [k]
  have b : B%25=18 := by rw [← Nat.mod_mod_of_dvd B (by decide : 25∣125),m]
  have z : (4*(K/5)+2+16)%25=0 := by
    rw [show 4*(K/5)+2+16=4*(K/5)+18 by omega,Nat.add_mod,Nat.mul_mod,q] <;> decide
  have s := shift L _ B 25 16 h z
  rw [Nat.add_mod B,b] at s
  exact ⟨s,by omega⟩

private theorem finalResidue (K B L : Nat) (h : L+(4*(K/5)+6)=B)
    (k : K%25=9) (m : B%125=68) : L%5=3 := by
  have q : K/5%5=1 := by rw [← Nat.mod_mul_right_div_self];change K%25/5=1;rw [k]
  have b : B%5=3 := by rw [← Nat.mod_mod_of_dvd B (by decide : 5∣125),m]
  have z : (4*(K/5)+6+0)%5=0 := by rw [Nat.add_zero,Nat.add_mod,Nat.mul_mod,q] <;> decide
  simpa [b] using shift L _ B 5 0 h z

/-- Exact standardized eight-state table, physical A, all-zero two-way tape.
The four nontrivial rank clearings are executed, not supplied as premises. -/
theorem blank_halts : ∃ n z, StdSteps machine8 n stdBlank z ∧
    z.state=Q.Z ∧ stdHalted machine8 z := by
  obtain ⟨B0,bo0,p0,z0⟩ := firstStable
  let K0 := 26150883002
  let N0 := B0+1-K0
  have lo0 := bo0.1
  have m0 := even_stable bo0 p0
  have n0 : K0≤N0 := by dsimp [K0,N0];omega
  let K1 := stageK K0 N0 1
  obtain ⟨B1,bo1,p1,z1⟩ := stage2 K0 N0 (by decide) n0 (by decide)
  change GoodOut K1 B1 at bo1
  have hp1 : B1%2=0 := by dsimp [N0,K0] at p1;omega
  have m1 := even_stable bo1 hp1
  have lo1 := bo1.1
  have e1 : K1+20920706402=B0 := decomp 26150883002 B0 1 (by decide) lo0 (by decide) (by decide)
  have k1mod := baseResidue B0 K1 e1 m0 p0
  have k1 : 40≤K1 := by omega
  have r1 : K1%5=1 := by rw [← Nat.mod_mod_of_dvd K1 (by decide : 5∣125),k1mod.1]
  let N1 := B1+1-K1
  have n1 : K1≤N1 := by dsimp [N1]; omega
  let K2 := stageK K1 N1 2
  obtain ⟨B2,bo2,p2,z2⟩ := stage1 K1 N1 k1 n1 r1
  change GoodOut K2 B2 at bo2
  have hp2 : B2%2=0 := by dsimp [N1] at p2;omega
  have m2 := even_stable bo2 hp2
  have lo2 := bo2.1
  have e2 := decomp K1 B1 2 k1 lo1 (by decide) (by decide)
  rw [r1] at e2
  have k2mod := nextResidue K1 B1 K2 e2 k1mod.1 m1 hp1
  have k2 : 40≤K2 := by change 40≤N1+K1/5-2;omega
  have r2 : K2%5=4 := by rw [← Nat.mod_mod_of_dvd K2 (by decide : 5∣25),k2mod.1]
  let N2 := B2+1-K2
  have n2 : K2≤N2 := by dsimp [N2]; omega
  let K3 := stageK K2 N2 3
  obtain ⟨B3,bo3,p3,z3⟩ := stage4 K2 N2 k2 n2 r2
  change GoodOut K3 B3 at bo3
  have lo3 := bo3.1
  have e3 := decomp K2 B2 3 k2 lo2 (by decide) (by decide)
  rw [r2] at e3
  have k3 : 40≤K3 ∧ K3%5=3 := ⟨by change 40≤N2+K2/5-3;omega,finalResidue K2 B2 K3 e3 k2mod.1 m2⟩
  have zz := stage3 K3 (B3+1-K3) k3.1 (by omega) k3.2
  exact reachesZ_std (z0.trans (z1.trans (z2.trans z3))) zz

theorem stdLast {tm : TM} {n : Nat} {s z : StdCfg} (h : StdSteps tm n s z) :
    s=z ∨ ∃ m p, StdSteps tm m s p ∧ stdStep tm p=some z := by
  induction h with
  | refl => exact Or.inl rfl
  | @step k s u z step _ ih =>
    rcases ih with rfl | ⟨m,p,d,e⟩
    · exact Or.inr ⟨0,s,StdSteps.refl _,step⟩
    · exact Or.inr ⟨m+1,p,StdSteps.step step d,e⟩

private theorem enterZ {p z : StdCfg} (h : stdStep machine8 p=some z) (q : z.state=Q.Z) :
    p.state=Q.H ∧ p.tape p.head=b0 ∧ z.head=p.head+1 ∧ z.tape p.head=b1 := by
  rcases p with ⟨s,x,t⟩
  cases s <;> cases hs:t x <;> simp [stdStep,machine8,hs] at h <;> subst z <;>
    simp_all [b0,b1]

/-- The last physical write is included: H reads 0, writes 1 and moves right
into Z. The number n in this theorem counts ticks *before* that last tick. -/
theorem blank_executes_H0 : ∃ n p z,
    StdSteps machine8 n stdBlank p ∧ p.state=Q.H ∧ p.tape p.head=b0 ∧
    stdStep machine8 p=some z ∧ z.state=Q.Z ∧ z.head=p.head+1 ∧
    z.tape p.head=b1 ∧ stdHalted machine8 z := by
  obtain ⟨_,z,h,q,halted⟩ := blank_halts
  rcases stdLast h with rfl|⟨m,p,r,s⟩
  · cases q
  · obtain ⟨a,b,d,w⟩ := enterZ s q
    exact ⟨m,p,z,r,a,b,s,q,d,w,halted⟩
end BB8
