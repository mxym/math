import BB8.Gaps
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000
abbrev sentinel := b1 ▸ₛ const0

theorem initialFeedback (q : Nat) : Reaches machine8 (wall 2 (q+1))
    (Kc (0 :: List.replicate q 1) 5 2) := by
  let r := srep pair q sentinel
  have a := P2_pos 1 (gap r)
  have b := MC 2 (ones 10 (gap (gap r)))
  have zz := rgtWith_ones sentinel q []
  simp only [List.append_nil, rgtWith] at zz
  change Reaches machine8 _ (raw (ones 5 (gap (ones 10 (gap (gap (rgtWith sentinel (List.replicate q 1))))))))
  rw [zz]
  exact a.trans b

def evalDigits (j b : Nat) : List Nat → Nat
  | [] => b
  | v::ds => evalDigits (j+1) (iter v (U j) b) ds

/-- Each positive digit pays the cost of raising the next depth. -/
theorem evalDigits_pos (tail : Side) (ds : List Nat) (j b : Nat)
    (h : j ≤ b) (hp : ∀ d ∈ ds, 1 ≤ d) :
    let e := evalDigits j b ds
    b + ds.length ≤ e ∧
    Reaches machine8 (KcWith tail (List.replicate j 0 ++ ds) 0 b)
      (KcWith tail (List.replicate (j+ds.length) 0) 0 e) := by
  induction ds generalizing j b with
  | nil => exact ⟨Nat.le_refl _,by simpa [evalDigits] using Reaches.refl _⟩
  | cons v ds ih =>
    have hv := hp v (by simp)
    have hds : ∀ d ∈ ds, 1 ≤ d := fun d hd => hp d (by simp [hd])
    have grow := iter_U_ge j v b
    have a := CDP tail j v ds b h
    obtain ⟨lo,z⟩ := ih (j+1) (iter v (U j) b) (by omega) hds
    simp only [evalDigits,List.length_cons]
    exact ⟨by omega, by simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using a.trans z⟩

theorem initialRank (q : Nat) : ∃ B, q+17 ≤ B ∧
    Reaches machine8 (wall 2 (q+1)) (wall (q+1) (B+1-(q+1))) := by
  let ds := List.replicate q 1
  have hpos : ∀ d ∈ ds, 1 ≤ d := by
    intro d hd
    have := (List.mem_replicate.mp hd).2
    omega
  have h0 := initialFeedback q
  have h1 := R1ITER sentinel 5 (0 :: ds) 2
  obtain ⟨lo,z⟩ := evalDigits_pos sentinel ds 1 17 (by decide) hpos
  have len : ds.length = q := List.length_replicate ..
  rw [len] at lo z
  let B := evalDigits 1 17 ds
  have b : q+17 ≤ B := by dsimp [B]; omega
  rw [Nat.add_comm 1 q] at z
  have endp := R4x (q+1) B (by omega)
  exact ⟨B,b,h0.trans (h1.trans (z.trans endp))⟩

theorem blank_first_large_clearing : ∃ B, 26150883018 ≤ B ∧
    Reaches machine8 blankCfg (wall 26150883002 (B+1-26150883002)) := by
  obtain ⟨B,lo,z⟩ := initialRank 26150883001
  exact ⟨B,lo,blank_to_wall2.trans z⟩
end BB8
