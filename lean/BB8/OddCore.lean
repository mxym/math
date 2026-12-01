import BB8.CoreRules
namespace BB8
theorem EAT_1 (L : Side) (n : Nat) (R : Side) :
    Reaches machine8
      (cfgL Q.F (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) (srep [b1] (n + 2) (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ R)))
      (cfgL Q.F (b0 ▸ₛ b1 ▸ₛ L) (srep [b1] (n + 5) (b0 ▸ₛ b0 ▸ₛ R))) := by
  have hsplit : srep [b1] (n + 2) (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ R) =
      b1 ▸ₛ b1 ▸ₛ srep [b1] n (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ R) := by
    rw [show n + 2 = 2 + n by omega, srep_add]; rfl
  rw [hsplit]
  have h1 := win_F011_left (b0 ▸ₛ b1 ▸ₛ L) (srep [b1] n (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ R))
  have h2 := crA n (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ R)
  have h3 := win_A001_right (srep [b1] n (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L)) (b0 ▸ₛ R)
  have h4 := crE (n + 1) (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)
  have h5 : Reaches machine8
      (cfgL Q.E (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) (srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)))
      (cfgR Q.C (b1 ▸ₛ b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) (srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R))) := by
    have s1 : step machine8 ⟨Q.E, b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L, b0, srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)⟩ =
              some ⟨Q.F, b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L, b0, b0 ▸ₛ srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)⟩ := rfl
    have s2 : step machine8 ⟨Q.F, b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L, b0, b0 ▸ₛ srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)⟩ =
              some ⟨Q.B, b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L, b0, srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)⟩ := rfl
    have s3 : step machine8 ⟨Q.B, b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L, b0, srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)⟩ =
              some (cfgR Q.C (b1 ▸ₛ b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) (srep [b1] (n + 1) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R))) := rfl
    exact (Reaches.single s1).trans ((Reaches.single s2).trans (Reaches.single s3))
  have h6 := crA (n + 1) (b1 ▸ₛ b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ R)
  have h7 := win_A000_right (srep [b1] (n + 1) (b1 ▸ₛ b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L)) R
  have heq_l : b1 ▸ₛ srep [b1] (n + 1) (b1 ▸ₛ b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ L) =
               srep [b1] (n + 5) (b0 ▸ₛ b1 ▸ₛ L) := by
    have hs1 : ∀ s, srep [b1] (n + 1) (b1 ▸ₛ s) = b1 ▸ₛ srep [b1] (n + 1) s := fun s => by
      simpa using align_srep b1 [] (n + 1) s
    rw [hs1, hs1, hs1]
    rw [show n + 5 = 4 + (n + 1) by omega, srep_add [b1] 4 (n + 1)]
    rfl
  rw [heq_l] at h7
  have h8 := crF (n + 5) (b0 ▸ₛ b1 ▸ₛ L) (b0 ▸ₛ b0 ▸ₛ R)
  exact h1.trans (h2.trans (h3.trans (h4.trans (h5.trans (h6.trans (h7.trans h8))))))

/-- Core odd-turn shared by L3.3, L3.4, StepDown, m=1, and m=2! -/
theorem TURN_ODD_core (L : Side) (n : Nat) (Z : Side) :
    Reaches machine8
      (cfgL Q.F (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ L)
        (srep [b1] (n + 2) (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z)))
      (cfgL Q.F (b1 ▸ₛ L)
        (b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ srep [b1] (n + 5) (b0 ▸ₛ b0 ▸ₛ Z))) := by
  have h1 := EAT_1 L n (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z)
  have h2 := FWS 3 (b1 ▸ₛ L) (n + 1) (b1 ▸ₛ b1 ▸ₛ Z)
  rw [show 3 + (n + 1 + 1) = n + 5 by omega] at h2
  have hz5 : srep [b0] (3 + 2) (b1 ▸ₛ b1 ▸ₛ Z) =
             b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z := rfl
  rw [hz5] at h2
  have h3 := TURN (b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ L) n Z
  have h4 := BW (b1 ▸ₛ L) (srep [b1] (5 + n) (b0 ▸ₛ b0 ▸ₛ Z))
  rw [show 5 + n = n + 5 by omega] at h3 h4
  have hl2 : b0 ▸ₛ srep [b0, b1] 3 (b1 ▸ₛ L) =
             b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ L := rfl
  rw [hl2] at h2
  exact h1.trans (h2.trans (h3.trans h4))

theorem TURN_ODD_to_Ecfg (m n : Nat) (Z : Side) :
    Reaches machine8
      (cfgL Q.F (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ srep [b0, b1] (2 * m) const0)
        (srep [b1] (n + 2) (b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z)))
      (Ecfg m (srep [b1] (n + 5) (b0 ▸ₛ b0 ▸ₛ Z))) := by
  have h1 := TURN_ODD_core (srep [b0, b1] (2 * m) const0) n Z
  have hL : srep [b0, b1] (2 * m) const0 = b0 ▸ₛ srep [b1, b0, b1, b0] m const0 := by
    rw [srep_double [b0, b1] m const0]
    simp only [List.cons_append, List.nil_append]
    rw [align_srep_const0 [b1, b0, b1] m]
    rfl
  conv at h1 => arg 3; rw [hL]
  have h2 := FIN (srep [b1, b0, b1, b0] m const0)
                 (b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ srep [b1] (n + 5) (b0 ▸ₛ b0 ▸ₛ Z))
  exact h1.trans h2


theorem M5_to_Ecfg (m B : Nat) (hB : m ≤ B) (Z : Side) :
    Reaches machine8
      (KcWith (b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z) (List.replicate m 0) 0 B)
      (Ecfg m (srep [b1] (2 * (B + 3 - m)) (b0 ▸ₛ b0 ▸ₛ Z))) := by
  unfold KcWith
  have hz := rgtWith_zeros (b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z) m []
  simp only [List.append_nil, rgtWith] at hz
  rw [hz]
  simp only [Nat.mul_zero, srep_zero]
  have h1 := START (2 * B + 1) (b0 ▸ₛ srep [b0] (2 * m) (b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z))
  have heq1 : 3 + (2 * B + 1) = (2 * m + 1) + ((2 * B + 2 - 2 * m) + 1) := by omega
  have hz3 : b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ srep [b0] (2 * m) (b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z) =
             srep [b0] ((2 * m + 1) + 2) (b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z) := by
    rw [show (2 * m + 1) + 2 = 3 + 2 * m by omega, srep_add]; rfl
  rw [heq1, hz3] at h1
  have h2 := FWS (2 * m + 1) const0 (2 * B + 2 - 2 * m) (b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ b1 ▸ₛ Z)
  have heq2 : (2 * B + 2 - 2 * m) + 1 = (2 * B + 1 - 2 * m) + 2 := by omega
  have hl2 : b0 ▸ₛ srep [b0, b1] (2 * m + 1) const0 =
             b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ srep [b0, b1] (2 * m) const0 := by
    rw [show 2 * m + 1 = 1 + 2 * m by omega, srep_add]; rfl
  rw [heq2, hl2] at h2
  rw [heq2] at h1
  have h3 := TURN_ODD_to_Ecfg m (2 * B + 1 - 2 * m) Z
  rw [show (2 * B + 1 - 2 * m) + 5 = 2 * (B + 3 - m) by omega] at h3
  exact h1.trans (h2.trans h3)


end BB8
