import Score.Side
namespace BB8
namespace Sharp
set_option maxRecDepth 12000
set_option maxHeartbeats 5000000

/-- Stronger fourfold bound for this same table (not a new or fifth round). -/
def J : Nat → Nat
  | 0 => 26150883002
  | k+1 => arrow (J k - 1) 3 18

theorem Jstep (i : Nat) : J (i+1)=arrow (J i-1) 3 18 := rfl

def oldJ : Nat → Nat
  | 0 => 26150883001
  | k+1 => arrow (oldJ k - 1) 3 5

theorem old_pos (n : Nat) : 2 ≤ oldJ n := by
  cases n with
  | zero => decide
  | succ n => exact Nat.le_trans (by decide : 2≤5) (arrow_id (a:=3) (k:=oldJ n-1) (by decide))

theorem improves (n : Nat) : oldJ n < J n := by
  induction n with
  | zero => decide
  | succ n ih =>
    have p := old_pos n
    have a := arrow_succ3 (k:=oldJ n-1) (by omega) 5
    change 3*arrow (oldJ n-1) 3 5 ≤ arrow (oldJ n-1) 3 6 at a
    have b := arrow_mono (a:=3) (k:=oldJ n-1) (by decide) (by decide : 6≤18)
    have c := arrow_level_le (a:=3) (x:=18) (by decide) (show oldJ n-1≤J n-1 by omega)
    have e := arrow_id (a:=3) (k:=oldJ n-1) (x:=5) (by decide)
    change arrow (oldJ n-1) 3 5 < arrow (J n-1) 3 18
    omega

private theorem triple (k B j : Nat) (hk : 40≤k) (bo : StrongOut k B) (h : j≤k) :
    3*arrow (j-1) 3 18 ≤ B := by
  have a := arrow_level_le (a:=3) (x:=18) (by decide) (show j-1≤k-1 by omega)
  have b := arrow_succ3 (k:=k-1) (by omega) 18
  change 3*arrow (k-1) 3 18≤arrow (k-1) 3 19 at b
  have c := bo.2
  omega

private theorem transferLower (k B j e : Nat) (hk : 40≤k) (bo : StrongOut k B) (h : j≤k) (he : e≤3) :
    arrow (j-1) 3 18 ≤ stageK k (B+1-k) e := by
  have m := triple k B j hk bo h
  have lo := bo.1.1
  unfold stageK;omega

private theorem finalLower (k B j : Nat) (hk : 40≤k) (bo : StrongOut k B) (h : j≤k) :
    arrow (j-1) 3 18+1 ≤ B+1-k-2 := by
  have m := triple k B j hk bo h
  have lo := bo.1.1
  omega

private theorem transferJ (i k B e : Nat) (hk : 40≤k) (bo : StrongOut k B) (h : J i≤k) (he : e≤3) :
    J (i+1) ≤ stageK k (B+1-k) e := transferLower k B (J i) e hk bo h he

private theorem finalJ (i k B : Nat) (hk : 40≤k) (bo : StrongOut k B) (h : J i≤k) :
    J (i+1)+1 ≤ B+1-k-2 := finalLower k B (J i) hk bo h

private theorem shift (l a b m c : Nat) (h : l+a=b) (z : (a+c)%m=0) :
    l%m=(b+c)%m := by
  rw [← h,Nat.add_assoc,Nat.add_mod l (a+c),z,Nat.add_zero,Nat.mod_mod]

private theorem decomp (k b e : Nat) (hk : 40≤k) (hb : 2*k+100≤b) (he : 1≤e) (hh : e≤3) :
  stageK k (b+1-k) e + (4*(k/5)+(k%5+e-1)) = b := by
  unfold stageK;omega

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

private theorem succStrict {a n : Nat} (h : a+1≤n) : a<n := by omega

private theorem scoreRoute (a0 a1 a2 a3 a4 : Nat) (seed : a0≤26150883002)
    (h1 : a1=arrow (a0-1) 3 18) (h2 : a2=arrow (a1-1) 3 18)
    (h3 : a3=arrow (a2-1) 3 18) (h4 : a4=arrow (a3-1) 3 18) : ∃ n z, StdSteps machine8 n stdBlank z ∧
    z.state=Q.Z ∧ stdHalted machine8 z ∧ HasAtLeastOnes z.tape (a4 + 1) ∧ a4+1 ≤ n := by
  obtain ⟨B0,bo0,p0,z0⟩ := firstSharp
  let K0 := 26150883002
  let N0 := B0+1-K0
  have lo0 := bo0.1.1
  have m0 := even_stable bo0.1 p0
  have n0 : K0≤N0 := by dsimp [K0,N0];omega
  let K1 := stageK K0 N0 1
  obtain ⟨B1,bo1,p1,z1⟩ := twoSharp K0 N0 (by decide) n0 (by decide)
  change StrongOut K1 B1 at bo1
  have hp1 : B1%2=0 := by dsimp [N0,K0] at p1;omega
  have m1 := even_stable bo1.1 hp1
  have lo1 := bo1.1.1
  have e1 : K1+20920706402=B0 := decomp 26150883002 B0 1 (by decide) lo0 (by decide) (by decide)
  have k1mod := baseResidue B0 K1 e1 m0 p0
  have k1 : 40≤K1 := by omega
  have r1 : K1%5=1 := by rw [← Nat.mod_mod_of_dvd K1 (by decide : 5∣125),k1mod.1]
  have le1 : a1≤K1 := h1 ▸ transferLower K0 B0 a0 1 (by decide) bo0 seed (by decide)
  let N1 := B1+1-K1
  have n1 : K1≤N1 := by dsimp [N1]; omega
  let K2 := stageK K1 N1 2
  obtain ⟨B2,bo2,p2,z2⟩ := oneSharp K1 N1 k1 n1 r1
  change StrongOut K2 B2 at bo2
  have hp2 : B2%2=0 := by dsimp [N1] at p2;omega
  have m2 := even_stable bo2.1 hp2
  have lo2 := bo2.1.1
  have e2 := decomp K1 B1 2 k1 lo1 (by decide) (by decide)
  rw [r1] at e2
  have k2mod := nextResidue K1 B1 K2 e2 k1mod.1 m1 hp1
  have k2 : 40≤K2 := by change 40≤N1+K1/5-2;omega
  have r2 : K2%5=4 := by rw [← Nat.mod_mod_of_dvd K2 (by decide : 5∣25),k2mod.1]
  have le2 : a2≤K2 := h2 ▸ transferLower K1 B1 a1 2 k1 bo1 le1 (by decide)
  let N2 := B2+1-K2
  have n2 : K2≤N2 := by dsimp [N2]; omega
  let K3 := stageK K2 N2 3
  obtain ⟨B3,bo3,p3,z3⟩ := fourSharp K2 N2 k2 n2 r2
  change StrongOut K3 B3 at bo3
  have lo3 := bo3.1.1
  have e3 := decomp K2 B2 3 k2 lo2 (by decide) (by decide)
  rw [r2] at e3
  have k3 : 40≤K3 ∧ K3%5=3 := ⟨by change 40≤N2+K2/5-3;omega,finalResidue K2 B2 K3 e3 k2mod.1 m2⟩
  have le3 : a3≤K3 := h3 ▸ transferLower K2 B2 a2 3 k2 bo2 le2 (by decide)
  have zz := threeScore K3 (B3+1-K3) k3.1 (by omega) k3.2
  have need : a4+1≤B3+1-K3-2 := h4 ▸ finalLower K3 B3 a3 k3.1 bo3 le3
  obtain ⟨z,steps,hz,marks⟩ := zz
  have ss : Zscore (a4+1) (wall K3 (B3+1-K3)) := ⟨z,steps,hz,marks.mono need⟩
  obtain ⟨n,w,chain,qq,term,ones,count⟩ := textbookScore (z0.trans (z1.trans (z2.trans z3))) ss
  exact ⟨n,w,chain,qq,term,ones,count⟩

/-- A strict inequality is written as successor ≤ to avoid evaluating the four
enormous constants during conversion. Each bound is about the actual halted run. -/
theorem blank_score_strict : ∃ n z, StdSteps machine8 n stdBlank z ∧
  z.state=Q.Z ∧ stdHalted machine8 z ∧ HasAtLeastOnes z.tape (J 4+1) ∧ J 4+1≤n :=
  scoreRoute (J 0) (J 1) (J 2) (J 3) (J 4) (Nat.le_refl _) (Jstep 0) (Jstep 1) (Jstep 2) (Jstep 3)

end Sharp
end BB8
