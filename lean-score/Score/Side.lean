import Score.Stages
namespace BB8
namespace Sharp
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

def Zscore (m : Nat) (c : Cfg) : Prop := ∃ z, Reaches machine8 c z ∧ z.state=Q.Z ∧ SideHasOnes z.right m

theorem keepRep (w : List Sym) (n : Nat) (R : Side) {m : Nat} (h : SideHasOnes R m) :
    SideHasOnes (srep w n R) m := by
  induction n with
  | zero => exact h
  | succ n ih => exact ih.sapp w

theorem keepRuns (s : List Nat) (R : Side) {m : Nat} (h : SideHasOnes R m) :
    SideHasOnes (runs s R) m := by
  induction s with
  | nil => exact h
  | cons x s ih => exact keepRep [b1] x _ (ih.sapp [b0,b0])

private theorem rawStart (R : Side) : Reaches machine8 (raw R) (cfgR Q.C (ones 2 const0) R) := by
  have a : step machine8 (raw R) = some ⟨Q.F,const0,b0,b0 ▸ₛ R⟩ := rfl
  have b : step machine8 ⟨Q.F,const0,b0,b0 ▸ₛ R⟩ = some ⟨Q.B,b1 ▸ₛ const0,b0,R⟩ := rfl
  have c : step machine8 ⟨Q.B,b1 ▸ₛ const0,b0,R⟩ = some (cfgR Q.C (ones 2 const0) R) := rfl
  exact (Reaches.single a).trans ((Reaches.single b).trans (Reaches.single c))
theorem G1endS (x : Nat) (Z : Side) {m : Nat} (hZ : SideHasOnes (stail Z) m) : Zscore m (raw (ones x ([b0,b1,b0] ++ₛ Z))) := by
  have a := rawStart (ones x ([b0,b1,b0] ++ₛ Z))
  have b := crA x (ones 2 const0) ([b0,b1,b0] ++ₛ Z)
  have c := turn_halt (ones x (ones 2 const0)) Z
  exact ⟨_,a.trans (b.trans c),rfl,hZ⟩

theorem passS {m : Nat} {a b : Cfg} (h : Reaches machine8 a b) (z : Zscore m b) : Zscore m a := by
  obtain ⟨c,r,hc⟩ := z
  exact ⟨c,h.trans r,hc⟩

theorem oddGapS (j x : Nat) (Z : Side) {m : Nat} (hZ : SideHasOnes (stail Z) m) :
    Zscore m (raw (ones x (b0 ▸ₛ ones (2*j+1) (b0 ▸ₛ Z)))) := by
  induction j generalizing x with
  | zero => exact G1endS x Z hZ
  | succ j ih =>
    rw [show 2*(j+1)+1 = 2+(2*j+1) by omega]
    unfold ones
    rw [srep_add [b1] 2 (2*j+1)]
    exact passS (G1pair x (ones (2*j+1) (b0 ▸ₛ Z))) (ih (x+4))

/-- The complete final port is proved for unbounded odd fronts and arbitrary
unread right exterior. This statement alone does not assert its reachability from blank. -/
theorem oddPortZero_score (j : Nat) (Z : Side) {m : Nat} (hZ : SideHasOnes (stail Z) m) :
    Zscore m (port 0 (ones (2*j+5) (b0 ▸ₛ Z))) := by
  rw [show 2*j+5 = 4+(2*j+1) by omega]
  unfold ones
  rw [srep_add [b1] 4 (2*j+1)]
  exact passS (P4_zero _) (oddGapS j 7 Z hZ)


theorem exit3_score (t : Nat) (T : Side) {m : Nat} (hT : SideHasOnes T m) : Zscore m (G 3 (4*t+8) T) := by
  obtain ⟨d,lo,md,z⟩ := Bcore 1 (4*t) T
  let R := gap (ones (4*t+2) (gap T))
  have a := MCS 2 2 (gap (ones d R))
  obtain ⟨p',lp,mp,b⟩ := evenUnits 8 (d/2) (b1 ▸ₛ R) (by decide) (by decide)
  rw [← oddSplit d R (by omega)] at b
  have h := foldTwo 0 (p'-1) (ones (4*t) (gap T))
  rw [show 2*0+1+(p'-1)=p' by omega] at h
  have kept : SideHasOnes (ones (4*t) (gap T)) m := keepRep _ _ _ (hT.sapp [b0,b0])
  have tail := oddPortZero_score ((p'+2)/2) (b0 ▸ₛ ones (4*t) (gap T)) kept
  rw [show 2*((p'+2)/2)+5=p'-1+8 by omega] at tail
  exact passS z (passS a (passS b (passS h tail)))


theorem threeScore (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=3) : Zscore (N-2) (wall K N) := by
  obtain ⟨P,V,ss,lp,mp,lv,mv,len,gs,st⟩ := stagePort K N (by omega) (by omega) (by omega)
  rw [r] at st
  have suffix := SideHasOnes.srep_1100 (N-2) sentinel
  have keep : SideHasOnes (runs ss (baseTail (N-2) V)) (N-2) :=
    keepRuns _ _ (keepRep [b1] V _ (suffix.sapp [b0,b0,b0,b0]))
  have z := exit3_score ((P-8)/4) (runs ss (baseTail (N-2) V)) keep
  rw [show 4*((P-8)/4)+8=P by omega] at z
  exact passS st z

theorem textbookScore {c : Cfg} {m : Nat} (s : Reaches machine8 blankCfg c) (h : Zscore m c) :
    ∃ n z, StdSteps machine8 n stdBlank z ∧ z.state=Q.Z ∧ stdHalted machine8 z ∧
      HasAtLeastOnes z.tape m ∧ m≤n := by
  obtain ⟨z,⟨n,zs⟩,q,hs⟩ := passS s h
  obtain ⟨x,hx⟩ := steps_toStd machine8 n 0 _ _ zs
  rw [toStd_blank] at hx
  have term : isHalted machine8 z := by simp [isHalted,step,machine8,q]
  have marks := hs.toStdRight x z
  exact ⟨n,toStd x z,hx,q,halted_toStd _ _ _ term,marks,stdSteps_ge_of_hasAtLeastOnes _ n m _ hx marks⟩
end Sharp
end BB8
