import BB8.Lanes
namespace BB8
set_option maxRecDepth 16000
set_option maxHeartbeats 6000000

theorem iter_parity (f : Nat → Nat) (h : ∀ t, f t % 2 = (t+1)%2) (n x : Nat) :
    iter n f x % 2 = (x+n)%2 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [iter]; rw [h]; omega

/-- Depth j is required only for the toggle law, because subtraction saturates. -/
theorem UW_parity (j : Nat) :
    (∀ x, j ≤ x+2 → U j x % 2 = (x+1)%2) ∧ (∀ B, W j B % 2 = (B+j)%2) := by
  induction j with
  | zero =>
    constructor
    · intro x _; rw [U_zero]; omega
    · intro B; rfl
  | succ j ih =>
    constructor
    · intro x hx
      rw [U_succ]
      have w := ih.2 3
      have start := W_ge j 3
      have step (n : Nat) :
          iter n (U j) (W j 3) % 2 = (W j 3+n)%2 := by
        induction n with
        | zero => rfl
        | succ n h =>
          simp only [iter]
          rw [ih.1 _ (by have := iter_U_ge j n (W j 3); omega)]
          omega
      rw [step]; omega
    · intro B
      rw [W_succ,ih.1 _ (by have := W_ge j B; omega)]
      have := ih.2 B
      omega

theorem unitParity (j b v : Nat) (h : j ≤ b) :
    iter v (U j) b % 2 = (b+v)%2 := by
  induction v with
  | zero => rfl
  | succ v ih =>
    simp only [iter]
    rw [(UW_parity j).1 _ (by have := iter_U_ge j v b; omega)]
    omega

abbrev evenLane (p : Nat) (S : Side) := raw (ones p (zeros 4 S))

theorem evenUnit (p : Nat) (S : Side) (h : 1 ≤ p) :
    Reaches machine8 (evenLane p (b1 ▸ₛ b1 ▸ₛ S)) (evenLane (3*p+16) S) := by
  have a := raw23 0 p S (by omega)
  have b := MCS (p+5) 1 (gap S)
  rw [show 3*(p+5)+1=3*p+16 by omega] at b
  exact a.trans b

theorem evenUnits (p v : Nat) (S : Side) (h : 1 ≤ p) (hm : p%4=0) :
    ∃ p', 1 ≤ p' ∧ p'%4=0 ∧ Reaches machine8
      (evenLane p (ones (2*v) S)) (evenLane p' S) := by
  induction v generalizing p with
  | zero => exact ⟨p,h,hm,Reaches.refl _⟩
  | succ v ih =>
    rw [show 2*(v+1)=2+2*v by omega]
    unfold ones; rw [srep_add [b1] 2 (2*v)]
    obtain ⟨p',h',m',b⟩ := ih (3*p+16) (by omega) (by omega)
    exact ⟨p',h',m',(evenUnit p (ones (2*v) S) h).trans b⟩

theorem sweepPairs (t j b : Nat) (S : Side) (h : j ≤ b) : ∃ c, b+t ≤ c ∧ c%2=(b+t)%2 ∧
    Reaches machine8 (lane j b (srep pair t S)) (lane (j+t) c S) := by
  induction t generalizing j b with
  | zero => exact ⟨b,Nat.le_refl _,rfl,Reaches.refl _⟩
  | succ t ih =>
    have a := lane_unit j b (gap (srep pair t S)) h
    rw [lane_next] at a
    have u := U_ge j b
    have v := (UW_parity j).1 b (by omega)
    obtain ⟨c,lo,pa,z⟩ := ih (j+1) (U j b) (by omega)
    refine ⟨c,by omega,by omega,?_⟩
    rw [show j+(t+1)=j+1+t by omega]
    exact a.trans z

abbrev F43 : Nat := 78452649018
theorem F43eq : iter 21 (U 0) 3 = F43 := by decide

theorem raw23one (p : Nat) (S : Side) (hp : 3 ≤ p) :
    Reaches machine8 (raw (ones p (zeros 6 (b1 ▸ₛ b1 ▸ₛ S))))
      (KcWith (ones (p+3) (gap S)) [] 1 0) := by
  have c := raw23 1 p S (by omega)
  rw [show p+5-2*1=p+3 by omega] at c
  exact c

theorem prefix43 (S : Side) :
    Reaches machine8 (raw (srep pair 3 (b1 ▸ₛ b1 ▸ₛ S))) (lane 0 F43 (b1 ▸ₛ gap S)) := by
  have a := MCS 2 2 (gap (srep pair 1 (b1 ▸ₛ b1 ▸ₛ S)))
  have b := evenUnit 8 (gap (b1 ▸ₛ b1 ▸ₛ S)) (by decide)
  have c := raw23one 40 S (by decide)
  have d := R1ITER (ones 43 (gap S)) 1 [] 0
  have e := lane_units 21 0 3 (b1 ▸ₛ gap S) (by decide)
  have split : ones 43 (gap S) = ones (2*21) (b1 ▸ₛ gap S) := by
    unfold ones; rw [srep_succ_right [b1] 42]; rfl
  rw [F43eq,← split] at e
  exact (((a.trans b).trans c).trans d).trans e

theorem start43 (T : Side) :
    Reaches machine8 (raw (srep pair 5 T)) (lane 0 F43 ([b1,b0,b0,b0,b0,b1,b1,b0,b0] ++ₛ T)) :=
  prefix43 (gap (srep pair 1 T))

theorem postEvenZero (v : Nat) (T : Side) :
    Reaches machine8 (Ecfg 0 (ones (2*v+2) (gap (gap T))))
      (lane 1 (3*v+4) T) := by
  rw [show 2*v+2=2+2*v by omega]
  unfold ones
  rw [srep_add [b1] 2 (2*v)]
  have a := P2_zero (ones (2*v) (gap (gap T)))
  have b := MCS (2*v) 9 (gap (gap T))
  rw [lane_eq,show 2*(3*v+4)+1=3*(2*v)+9 by omega]
  exact a.trans b

def bridgeSeed := 3*(F43+2)+4

theorem seed43 (T : Side) :
    Reaches machine8 (raw (srep pair 5 T)) (lane 1 bridgeSeed T) := by
  have a := start43 T
  have b := laneFour 0 F43 (gap T) (by decide)
  have c := postEvenZero (F43+2) T
  exact a.trans (b.trans c)
end BB8
