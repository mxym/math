import BB8.Seeds
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
abbrev G (k p : Nat) (S : Side) := port k (ones p (gap S))

theorem Acore (t d : Nat) (S : Side) :
    ∃ b, t+301 ≤ b ∧ b%2=(t+1)%2 ∧ Reaches machine8
      (raw (srep pair (t+5) (ones (4*d+3) S)))
      (lane (t+1) b (b1 ▸ₛ S)) := by
  have h := seed43 (srep pair t (ones (4*d+3) S))
  obtain ⟨c,lc,pc,q⟩ := sweepPairs t 1 bridgeSeed (ones (4*d+3) S) (by decide)
  have se : bridgeSeed%2=0 := by decide
  have sl : 301 ≤ bridgeSeed := by decide
  let a := iter (2*d+1) (U (t+1)) c
  have lc' : t+1 ≤ c := by omega
  have p := unitParity (t+1) c (2*d+1) lc'
  have m := iter_U_ge (t+1) (2*d+1) c
  have cstep := lane_units (2*d+1) (t+1) c (b1 ▸ₛ S) lc'
  have zz : ones (4*d+3) S = ones (2*(2*d+1)) (b1 ▸ₛ S) := by
    rw [show 4*d+3=2*(2*d+1)+1 by omega]
    unfold ones; rw [srep_succ_right]; rfl
  rw [Nat.add_comm 1 t] at q
  have w := h.trans q
  conv at w => arg 3; rw [zz]
  rw [show t+5=5+t by omega,srep_add pair 5 t]
  exact ⟨a,by dsimp [a];omega,by dsimp [a];omega,w.trans cstep⟩

theorem Atwo (t d : Nat) (Z : Side) :
    ∃ P, 100 ≤ P ∧ P%4=0 ∧ Reaches machine8
      (raw (srep pair (t+5) (ones (4*d+3) (gap (b1 ▸ₛ b1 ▸ₛ Z))))) (G (t+1) P Z) := by
  obtain ⟨b,l,p,a⟩ := Acore t d (gap (b1 ▸ₛ b1 ▸ₛ Z))
  have c := laneTwo (t+1) b Z (by omega)
  exact ⟨_,by omega,by omega,a.trans c⟩

theorem Afour (t d : Nat) (Z : Side) :
    ∃ P, 100 ≤ P ∧ P%4=2 ∧ Reaches machine8
      (raw (srep pair (t+5) (ones (4*d+3) (gap (gap (b1 ▸ₛ b1 ▸ₛ Z))))))
      (Ecfg (t+1) (ones P (gap Z))) := by
  obtain ⟨b,l,p,a⟩ := Acore t d (gap (gap (b1 ▸ₛ b1 ▸ₛ Z)))
  have c := laneFour (t+1) b Z (by omega)
  exact ⟨_,by omega,by omega,a.trans c⟩

theorem Bcore (j p : Nat) (T : Side) :
    ∃ D, 7 ≤ D ∧ D%4=3 ∧ Reaches machine8 (G (j+2) (p+8) T)
      (raw (srep pair (j+1) (ones D (gap (ones (p+2) (gap T)))))) := by
  let X := (b0 ▸ₛ ones (p+4) (gap T))
  let Y := ones 8 X
  have a := P4_pos (j+1) (ones (p+4) (gap T))
  have b := R1ITER (srep pair j Y) 1 [] 0
  obtain ⟨c,lo,pa,z⟩ := sweepPairs j 0 3 Y (by decide)
  rw [Nat.zero_add] at z
  let b' := iter 4 (U j) c
  have h := lane_units 4 j c X (by omega)
  have up := iter_U_ge j 4 c
  have mo := unitParity j c 4 (by omega)
  have e := laneOdd j b' (ones (p+2) (gap T)) (by dsimp [b']; omega)
  have xo : X = b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ ones (p+2) (gap T) := by
    dsimp [X] <;> rfl
  rw [xo] at h
  refine ⟨2*b'+5-2*j,by dsimp [b'];omega,by dsimp [b'];omega,?_⟩
  exact a.trans (b.trans (z.trans (h.trans e)))

theorem Bstep (k p : Nat) (Z : Side) :
    ∃ P, 100 ≤ P ∧ P%4=0 ∧ Reaches machine8 (G (k+6) (p+8) Z)
      (G (k+1) P (ones p (gap Z))) := by
  obtain ⟨D,l,m,z⟩ := Bcore (k+4) p Z
  obtain ⟨P,L,M,Q⟩ := Atwo k (D/4) (ones p (gap Z))
  rw [show 4*(D/4)+3=D by omega] at Q
  exact ⟨P,L,M,z.trans Q⟩
end BB8
