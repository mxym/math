import BB8.CoreRules
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000

/-- Minimal native blank window during startup has coordinates [-9,10].
No bounded simulator is trusted: winRun_sound replays it into primitive Steps. -/
theorem startup211 : Steps machine8 211 blankCfg (Kc [1,1] 1 0) := by
  let ws : WinCfg := ⟨Q.A, List.replicate 9 b0, b0, List.replicate 10 b0⟩
  let bits := [b1,b0,b0,b1,b1,b0,b0,b1,b1,b0,b0,b1,b1,b0,b0,b1]
  let we : WinCfg := ⟨Q.E, [], b0, bits ++ List.replicate 3 b0⟩
  have h := winRun_sound machine8 211 ws we (by rfl) const0 const0
  change Steps machine8 211 ⟨Q.A, List.replicate 9 b0 ++ₛ const0, b0, List.replicate 10 b0 ++ₛ const0⟩
    ⟨Q.E, const0, b0, (bits ++ List.replicate 3 b0) ++ₛ const0⟩ at h
  rw [← const0_eq_sapp_replicate 9, ← const0_eq_sapp_replicate 10, sapp_append,
    ← const0_eq_sapp_replicate 3] at h
  exact h

abbrev wall (k N : Nat) := Ecfg k (srep [b1,b1,b0,b0] N (b1 ▸ₛ const0))

theorem blank_to_wall2 : Reaches machine8 blankCfg (wall 2 26150883002) := by
  have h0 : Reaches machine8 blankCfg (Kc [1,1] 1 0) := ⟨211,startup211⟩
  have h1 := R1ITER (b1 ▸ₛ const0) 1 [1,1] 0
  have h2 := CDP (b1 ▸ₛ const0) 0 1 [1] 3 (by decide)
  have h3 := CDP (b1 ▸ₛ const0) 1 1 [] 18 (by decide)
  have h4 := R4x 2 26150883003 (by decide)
  have h2' : Reaches machine8 (Kc [1,1] 0 3) (Kc [0,1] 0 18) := h2
  have hv : iter 1 (U 1) 18 = 26150883003 := by decide
  rw [hv] at h3
  exact h0.trans (h1.trans (h2'.trans (h3.trans h4)))

theorem textbook_blank_to_wall2 :
    ∃ n h, StdSteps machine8 n stdBlank (toStd h (wall 2 26150883002)) := by
  obtain ⟨n, hs⟩ := blank_to_wall2
  obtain ⟨h, hh⟩ := steps_toStd machine8 n 0 _ _ hs
  exact ⟨n,h,toStd_blank ▸ hh⟩
end BB8
