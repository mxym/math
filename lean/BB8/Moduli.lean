import BB8.Seeds
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000

theorem U1form (x : Nat) : 2*U 1 x+9=15*3^(x+2) := by
  rw [U_succ,W_zero,Nat.sub_zero,iter_U_zero_3adic]
  omega

theorem powPeriod (x : Nat) : 3^(x+2)%200=3^(x%20+2)%200 := by
  have h : x+2 = 20*(x/20)+(x%20+2) := by omega
  rw [h,Nat.pow_add,Nat.pow_mul,Nat.mul_mod]
  have per : (3^20:Nat)%200=1 := by decide
  have po : ((3^20)^(x/20):Nat)%200 = 1 := by
    rw [Nat.pow_mod,per]; simp
  rw [po,Nat.one_mul,Nat.mod_mod]

theorem U1period (x : Nat) : U 1 x%500 = U 1 (x%20)%500 := by
  have a := U1form x
  have b := U1form (x%20)
  have c := powPeriod x
  omega

private theorem u1small : ∀ i : Fin 20,
    U 1 i.val % 20 = (if U 1 i.val % 2 = 0 then 18 else 3) := by decide

theorem U1lane (x : Nat) : U 1 x%20 = (if U 1 x%2=0 then 18 else 3) := by
  have h := U1period x
  have h0 := u1small ⟨x%20,by omega⟩
  change U 1 (x%20)%20 = (if U 1 (x%20)%2=0 then 18 else 3) at h0
  have e : U 1 x%2=U 1 (x%20)%2 := by omega
  rw [e,← h0]
  omega

def stable (B : Nat) := B%125 = if B%2=0 then 68 else 3

theorem U1twice_stable (x : Nat) : stable (U 1 (U 1 x)) := by
  let y := U 1 x
  have a := U1period y
  have b := U1lane x
  change y%20=_ at b
  have ev : U 1 18%500=3 := by decide
  have od : U 1 3%500=318 := by decide
  change stable (U 1 y)
  unfold stable
  split at b <;> rw [b] at a <;> split <;> omega

theorem U_finalPair (i : Nat) : ∀ x, i+5 ≤ x → ∃ y, U (i+2) x = U 1 (U 1 y) := by
  induction i with
  | zero =>
    intro x hx
    rw [U_succ]
    rw [show x+2-1=(x-1)+2 by omega]
    exact ⟨_,rfl⟩
  | succ i ih =>
    intro x hx
    rw [U_succ (i+2)]
    let t := x+2-(i+2)-1
    have e : x+2-(i+2)=t+1 := by dsimp [t];omega
    rw [e,iter]
    apply ih
    have a := W_ge (i+2) 3
    have b := iter_U_ge (i+2) t (W (i+2) 3)
    omega

theorem stable_large (j x : Nat) (hj : 2≤j) (hx : j+3≤x) : stable (U j x) := by
  obtain ⟨y,e⟩ := U_finalPair (j-2) x (by omega)
  rw [show j-2+2=j by omega] at e
  rw [e]; exact U1twice_stable y

theorem pow3linear (n : Nat) : 10*(n+1) ≤ 3^(n+3) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [show (n+1)+3=(n+3)+1 by omega,Nat.pow_succ];omega

theorem large_margin (j x : Nat) (hj : 2≤j) (hx : j+3≤x) : 2*(j+1)+100 ≤ U j x := by
  obtain ⟨m,hm,e⟩ := U_pos_3adic j (by omega) x (by omega)
  have p := pow3linear (m-2)
  rw [show (m-2)+3=m+1 by omega] at p
  omega
end BB8
