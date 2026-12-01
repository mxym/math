import BB8.Entrance
import BB8.OddCore
namespace BB8
set_option maxRecDepth 16000
set_option maxHeartbeats 2000000

theorem pumpStrip (L R : Side) : Reaches machine8
  ⟨Q.E,[b1,b0,b1,b0] ++ₛ L,b0,[] ++ₛ R⟩
  ⟨Q.E,[] ++ₛ L,b0,[b1,b1,b0,b0] ++ₛ R⟩ := winRun_reaches machine8 8 ⟨Q.E,[b1,b0,b1,b0],b0,[]⟩ ⟨Q.E,[],b0,[b1,b1,b0,b0]⟩ (by rfl) L R

theorem P2entryPos (L R : Side) : Reaches machine8
  ⟨Q.A,[b1,b0,b0,b1,b1,b0,b1,b0] ++ₛ L,b1,[b1,b0,b0,b1,b1] ++ₛ R⟩
  ⟨Q.E,[] ++ₛ L,b0,[b1,b1,b1,b1,b1,b1,b1,b1,b1,b1,b1,b0,b0] ++ₛ R⟩ := winRun_reaches machine8 62 ⟨Q.A,[b1,b0,b0,b1,b1,b0,b1,b0],b1,[b1,b0,b0,b1,b1]⟩ ⟨Q.E,[],b0,[b1,b1,b1,b1,b1,b1,b1,b1,b1,b1,b1,b0,b0]⟩ (by rfl) L R

theorem P2zero (L R : Side) : Reaches machine8
  ⟨Q.A,[b1,b0,b0,b1,b0,b0] ++ₛ L,b1,[b1,b0,b0,b1,b1] ++ₛ R⟩
  ⟨Q.E,[] ++ₛ L,b0,[b1,b1,b1,b1,b1,b1,b1,b1,b1,b0,b0] ++ₛ R⟩ := winRun_reaches machine8 56 ⟨Q.A,[b1,b0,b0,b1,b0,b0],b1,[b1,b0,b0,b1,b1]⟩ ⟨Q.E,[],b0,[b1,b1,b1,b1,b1,b1,b1,b1,b1,b0,b0]⟩ (by rfl) L R

theorem P4entryPos (L R : Side) : Reaches machine8
  ⟨Q.A,[b1,b0,b0,b1,b1,b0] ++ₛ L,b1,[b1,b1,b1] ++ₛ R⟩
  ⟨Q.E,[] ++ₛ L,b0,[b1,b1,b1,b1,b1,b1,b1,b1,b0] ++ₛ R⟩ := winRun_reaches machine8 20 ⟨Q.A,[b1,b0,b0,b1,b1,b0],b1,[b1,b1,b1]⟩ ⟨Q.E,[],b0,[b1,b1,b1,b1,b1,b1,b1,b1,b0]⟩ (by rfl) L R

theorem P4finish (L R : Side) : Reaches machine8
  ⟨Q.E,[b1,b0,b0] ++ₛ L,b0,[] ++ₛ R⟩
  ⟨Q.E,[] ++ₛ L,b0,[b1,b0,b0] ++ₛ R⟩ := winRun_reaches machine8 7 ⟨Q.E,[b1,b0,b0],b0,[]⟩ ⟨Q.E,[],b0,[b1,b0,b0]⟩ (by rfl) L R

theorem P4zero (L R : Side) : Reaches machine8
  ⟨Q.A,[b1,b0,b0,b1,b0] ++ₛ L,b1,[b1,b1,b1] ++ₛ R⟩
  ⟨Q.E,[] ++ₛ L,b0,[b1,b1,b1,b1,b1,b1,b1,b0] ++ₛ R⟩ := winRun_reaches machine8 19 ⟨Q.A,[b1,b0,b0,b1,b0],b1,[b1,b1,b1]⟩ ⟨Q.E,[],b0,[b1,b1,b1,b1,b1,b1,b1,b0]⟩ (by rfl) L R

abbrev raw (r : Side) : Cfg := ⟨Q.E,const0,b0,r⟩
abbrev lr := [b1,b0,b1,b0]
abbrev pair := [b1,b1,b0,b0]
abbrev ones (n : Nat) (r : Side) := srep [b1] n r
abbrev gap (r : Side) := b0 ▸ₛ b0 ▸ₛ r
abbrev port (k : Nat) (r : Side) : Cfg :=
  cfgR Q.A ([b1,b0,b0,b1] ++ₛ srep lr k const0) r

theorem pumpBlocks (s : Nat) (L R : Side) :
    Reaches machine8 ⟨Q.E,srep lr s L,b0,R⟩ ⟨Q.E,L,b0,srep pair s R⟩ := by
  induction s generalizing R with
  | zero => exact Reaches.refl _
  | succ s ih =>
    have a := pumpStrip (srep lr s L) R
    have b := ih (pair ++ₛ R)
    rw [srep_succ_right pair]; exact a.trans b

theorem P2_pos (s : Nat) (Z : Side) :
    Reaches machine8 (Ecfg (s+1) (b1 ▸ₛ b1 ▸ₛ Z))
      (raw (srep pair s (ones 11 (gap Z)))) := by
  exact (P2entryPos (srep lr s const0) Z).trans
    (pumpBlocks s const0 (ones 11 (gap Z)))

theorem P2_zero (Z : Side) :
    Reaches machine8 (Ecfg 0 (b1 ▸ₛ b1 ▸ₛ Z)) (raw (ones 9 (gap Z))) := by
  have h := P2zero const0 Z
  change Reaches machine8 (cfgR Q.A ([b1,b0,b0,b1] ++ₛ (List.replicate 2 b0 ++ₛ const0))
    (pair ++ₛ b1 ▸ₛ b1 ▸ₛ Z)) _ at h
  rw [← const0_eq_sapp_replicate] at h
  exact h

private theorem lr_swap (s : Nat) (L : Side) :
    [b1,b0] ++ₛ srep lr s L = srep lr s ([b1,b0] ++ₛ L) := by
  induction s with
  | zero => rfl
  | succ s ih =>
    rw [srep_succ, srep_succ]
    change lr ++ₛ ([b1,b0] ++ₛ srep lr s L) = lr ++ₛ srep lr s ([b1,b0] ++ₛ L)
    rw [ih]

theorem P4_pos (s : Nat) (Z : Side) :
    Reaches machine8 (port (s+1) ([b1,b1,b1,b1] ++ₛ Z))
      (raw ([b1,b0,b0] ++ₛ srep pair s (ones 8 (b0 ▸ₛ Z)))) := by
  have a := P4entryPos ([b1,b0] ++ₛ srep lr s const0) Z
  have b := pumpBlocks s ([b1,b0] ++ₛ const0) (ones 8 (b0 ▸ₛ Z))
  have c := P4finish const0 (srep pair s (ones 8 (b0 ▸ₛ Z)))
  change Reaches machine8 ⟨Q.E,[b1,b0] ++ₛ b0 ▸ₛ const0,b0,_⟩ _ at c
  rw [← const0_unfold] at c
  apply a.trans
  rw [← lr_swap] at b
  exact b.trans c

theorem P4_zero (Z : Side) :
    Reaches machine8 (port 0 ([b1,b1,b1,b1] ++ₛ Z)) (raw (ones 7 (b0 ▸ₛ Z))) := by
  have h := P4zero const0 Z
  change Reaches machine8 (cfgR Q.A ([b1,b0,b0,b1] ++ₛ b0 ▸ₛ const0) ([b1,b1,b1,b1] ++ₛ Z)) _ at h
  rw [← const0_unfold] at h
  exact h
end BB8
