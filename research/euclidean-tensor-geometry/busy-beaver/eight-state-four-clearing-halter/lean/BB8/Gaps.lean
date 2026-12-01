import BB8.Selectors
namespace BB8
set_option maxHeartbeats 2000000

private theorem raw_start (R : Side) : Reaches machine8 (raw R)
    (cfgR Q.C (ones 2 const0) R) := by
  let s : Cfg := ⟨Q.E,const0,b0,R⟩
  let t : Cfg := ⟨Q.F,const0,b0,b0 ▸ₛ R⟩
  let u : Cfg := ⟨Q.B,b1 ▸ₛ const0,b0,R⟩
  have h1 : step machine8 s = some t := rfl
  have h2 : step machine8 t = some u := rfl
  have h3 : step machine8 u = some (cfgR Q.C (ones 2 const0) R) := rfl
  exact (Reaches.single h1).trans ((Reaches.single h2).trans (Reaches.single h3))

theorem turn_pair (L Z : Side) :
    Reaches machine8 (cfgR Q.C L ([b0,b1,b1] ++ₛ Z))
      (cfgL Q.E (ones 2 L) (b0 ▸ₛ Z)) := by
  exact winRun_reaches machine8 3 ⟨Q.C,[],b0,[b1,b1]⟩ ⟨Q.E,[b1],b1,[b0]⟩ rfl L Z

theorem turn_halt (L Z : Side) :
    Reaches machine8 (cfgR Q.C L ([b0,b1,b0] ++ₛ Z))
      (cfgR Q.Z (ones 3 L) Z) := by
  have h1 : step machine8 (cfgR Q.C L ([b0,b1,b0] ++ₛ Z)) =
      some (cfgR Q.A (b1 ▸ₛ L) ([b1,b0] ++ₛ Z)) := rfl
  have h2 : step machine8 (cfgR Q.A (b1 ▸ₛ L) ([b1,b0] ++ₛ Z)) =
      some (cfgR Q.H (ones 2 L) (b0 ▸ₛ Z)) := rfl
  have h3 : step machine8 (cfgR Q.H (ones 2 L) (b0 ▸ₛ Z)) =
      some (cfgR Q.Z (ones 3 L) Z) := rfl
  exact (Reaches.single h1).trans ((Reaches.single h2).trans (Reaches.single h3))

theorem G1pair (x : Nat) (Z : Side) :
    Reaches machine8 (raw (ones x ([b0,b1,b1] ++ₛ Z)))
      (raw (ones (x+4) (b0 ▸ₛ Z))) := by
  have a := raw_start (ones x ([b0,b1,b1] ++ₛ Z))
  have b := crA x (ones 2 const0) ([b0,b1,b1] ++ₛ Z)
  have c := turn_pair (ones x (ones 2 const0)) Z
  have d := crE (x+4) const0 (b0 ▸ₛ Z)
  have heq : ones 2 (ones x (ones 2 const0)) = ones (x+4) const0 := by
    unfold ones
    rw [← srep_add, ← srep_add, show 2+x+2=x+4 by omega]
  rw [heq] at c
  exact a.trans (b.trans (c.trans d))

def reachesZ (c : Cfg) : Prop := ∃ z, Reaches machine8 c z ∧ z.state = Q.Z

theorem G1end (x : Nat) (Z : Side) : reachesZ (raw (ones x ([b0,b1,b0] ++ₛ Z))) := by
  have a := raw_start (ones x ([b0,b1,b0] ++ₛ Z))
  have b := crA x (ones 2 const0) ([b0,b1,b0] ++ₛ Z)
  have c := turn_halt (ones x (ones 2 const0)) Z
  exact ⟨_,a.trans (b.trans c),rfl⟩

theorem Reaches.andZ {a b : Cfg} (h : Reaches machine8 a b) (z : reachesZ b) : reachesZ a := by
  obtain ⟨c,r,hc⟩ := z
  exact ⟨c,h.trans r,hc⟩

theorem oddGap (j x : Nat) (Z : Side) :
    reachesZ (raw (ones x (b0 ▸ₛ ones (2*j+1) (b0 ▸ₛ Z)))) := by
  induction j generalizing x with
  | zero => exact G1end x Z
  | succ j ih =>
    rw [show 2*(j+1)+1 = 2+(2*j+1) by omega]
    unfold ones
    rw [srep_add [b1] 2 (2*j+1)]
    exact (G1pair x (ones (2*j+1) (b0 ▸ₛ Z))).andZ (ih (x+4))

/-- The complete final port is proved for unbounded odd fronts and arbitrary
unread right exterior. This statement alone does not assert its reachability from blank. -/
theorem oddPortZero_halts (j : Nat) (Z : Side) :
    reachesZ (port 0 (ones (2*j+5) (b0 ▸ₛ Z))) := by
  rw [show 2*j+5 = 4+(2*j+1) by omega]
  unfold ones
  rw [srep_add [b1] 4 (2*j+1)]
  exact (P4_zero _).andZ (oddGap j 7 Z)

theorem reachesZ_std {c : Cfg} (h : Reaches machine8 blankCfg c) (hc : reachesZ c) :
    ∃ n z, StdSteps machine8 n stdBlank z ∧ z.state = Q.Z ∧ stdHalted machine8 z := by
  obtain ⟨z, hz, q⟩ := h.andZ hc
  obtain ⟨n, hn⟩ := hz
  obtain ⟨x,hx⟩ := steps_toStd machine8 n 0 _ _ hn
  have hh : isHalted machine8 z := by simp [isHalted, step, q, machine8]
  exact ⟨n,toStd x z,toStd_blank ▸ hx,q,halted_toStd _ _ _ hh⟩
end BB8
