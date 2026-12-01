import BB8.Raw
namespace BB8
set_option maxRecDepth 16000
set_option maxHeartbeats 4000000

abbrev lane (j b : Nat) (R : Side) := KcWith R (List.replicate j 0) 0 b
theorem lane_eq (j b : Nat) (R : Side) :
    lane j b R = raw (ones (2*b+1) (zeros (2*j+4) R)) := by
  have h := rgtWith_zeros R j []
  simp only [List.append_nil, rgtWith] at h
  unfold lane KcWith
  rw [h,show 2*j+4=4+2*j by omega]
  unfold zeros; rw [srep_add [b0] 4 (2*j)]
  rfl

theorem lane_next (j b : Nat) (R : Side) : lane j b (gap R) = lane (j+1) b R := by
  rw [lane_eq,lane_eq,show 2*(j+1)+4=(2*j+4)+2 by omega]
  unfold zeros; rw [srep_add [b0] (2*j+4) 2]; rfl

theorem lane_unit (j b : Nat) (R : Side) (hj : j ≤ b) :
    Reaches machine8 (lane j b (b1 ▸ₛ b1 ▸ₛ R)) (lane j (U j b) R) := by
  have A := R23_gen j b R hj
  have leq (s : Side) : lane j b s =
      raw (ones (2*b+1) (gap (gap (zeros (2*j) s)))) := by
    rw [lane_eq,show 2*j+4=4+2*j by omega]; unfold zeros
    rw [srep_add [b0] 4 (2*j)]; rfl
  rw [leq]
  apply A.trans
  cases j with
  | zero =>
    have h := MCS (2*(b+3-0)) 1 (gap R)
    rw [lane_eq,U_zero,show 3*(2*(b+3-0))+1=2*(3*b+9)+1 by omega] at *
    exact h
  | succ j =>
    let v := b+3-(j+1)
    let ds := List.replicate j 1 ++ [v]
    have h0 := R1ITER R 1 ds 0
    have hr := rgtWith_ones R j [v]
    have z : KcWith R ds 1 0 =
      raw (b1 ▸ₛ gap (srep pair (j+1) (ones (2*v) (gap R)))) := by
      unfold ds KcWith; rw [hr]; rfl
    change Reaches machine8 (raw (b1 ▸ₛ gap (srep pair (j+1) (ones (2*v) (gap R))))) _
    rw [← z]
    have h1 := CLW_gen R j (CDP_all R j) j 0 v [] 3 (by omega)
    simp only [List.replicate_zero,List.nil_append,List.append_nil,W_zero] at h1
    have hv : v = b+2-j := by dsimp [v]; omega
    rw [U_succ,← hv]
    exact h0.trans h1

theorem lane_units (n j b : Nat) (R : Side) (hj : j ≤ b) :
    Reaches machine8 (lane j b (ones (2*n) R)) (lane j (iter n (U j) b) R) := by
  induction n generalizing b with
  | zero => exact Reaches.refl _
  | succ n ih =>
    rw [show 2*(n+1) = 2+2*n by omega]
    unfold ones; rw [srep_add [b1] 2 (2*n)]
    have a := lane_unit j b (ones (2*n) R) hj
    rw [iter_succ']
    exact a.trans (ih (U j b) (by have := U_ge j b; omega))

theorem laneTwo (j b : Nat) (R : Side) (h : j ≤ b) :
    Reaches machine8 (lane j b ([b1,b0,b0,b1,b1] ++ₛ R))
      (port j (ones (2*b+8-2*j) (gap R))) := by
  rw [lane_eq]
  have a := foldTwo j (2*b-2*j) R
  rw [show 2*j+1+(2*b-2*j)=2*b+1 by omega,show 2*b-2*j+8=2*b+8-2*j by omega] at a
  exact a

theorem laneFour (j b : Nat) (R : Side) (h : j ≤ b) :
    Reaches machine8 (lane j b ([b1,b0,b0,b0,b0,b1,b1] ++ₛ R))
      (Ecfg j (ones (2*b+6-2*j) (gap R))) := by
  have a := M5_to_Ecfg j b h R
  rw [show 2*(b+3-j)=2*b+6-2*j by omega] at a
  exact a

theorem laneOdd (j b : Nat) (R : Side) (h : j+1 ≤ b) :
    Reaches machine8 (lane j b (b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ R))
      (raw (srep pair (j+1) (ones (2*b+5-2*j) (gap R)))) := by
  rw [lane_eq]
  have a := oddFold j (2*b-2*j-1) R
  rw [show 2*j+2+(2*b-2*j-1)=2*b+1 by omega,show 2*b-2*j-1+6=2*b+5-2*j by omega] at a
  have e : zeros (2*j+4) (b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ R) = zeros (2*j+5) (b1 ▸ₛ b1 ▸ₛ R) := by
    unfold zeros; rw [srep_succ_right [b0] (2*j+4)]; rfl
  rw [e]; exact a
end BB8
