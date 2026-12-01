import BB8.Stack
import BB8.Moduli
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

def GoodOut (k b : Nat) := 2*k+100 ≤ b ∧ stable b

theorem prefixKeep (ds : List Nat) (j b : Nat) (tail : List Nat) (h : j≤b) (hp : ∀ v ∈ ds, 1≤v) :
    let e := evalDigits j b ds
    b+ds.length ≤ e ∧ e%2=(b+ds.sum)%2 ∧
    Reaches machine8 (Kc (List.replicate j 0 ++ ds ++ tail) 0 b)
      (Kc (List.replicate (j+ds.length) 0 ++ tail) 0 e) := by
  induction ds generalizing j b with
  | nil => exact ⟨Nat.le_refl _,rfl,by simpa [evalDigits] using Reaches.refl _⟩
  | cons v ds ih =>
    have hv := hp v (by simp)
    have hds : ∀ d ∈ ds, 1 ≤ d := fun d hd => hp d (by simp [hd])
    have grow := iter_U_ge j v b
    have par := unitParity j b v h
    have a := CDP sentinel j v (ds++tail) b h
    obtain ⟨lo,m,z⟩ := ih (j+1) (iter v (U j) b) (by omega) hds
    rw [List.append_assoc] at z
    simp only [evalDigits,List.length_cons,List.sum_cons]
    refine ⟨by omega,by omega,?_⟩
    rw [List.append_assoc,List.cons_append,show j+(ds.length+1)=j+1+ds.length by omega]
    exact a.trans z

/-- The only skipped digit is the one explicitly zero. The last positive
digit is physically evaluated at full depth, so the final 5-adic law applies. -/
theorem fullDigits (ds : List Nat) (t b : Nat) (hb : 5≤b) (hp : ∀ v ∈ ds, 1≤v)
    (hk : 2 ≤ ds.length+1+t) :
    let k := ds.length+1+t+1
    ∃ B, GoodOut k B ∧ B%2=(b+ds.sum+t+1)%2 ∧
      Reaches machine8 (Kc (ds++0::List.replicate (t+1) 1) 0 b) (wall k (B+1-k)) := by
  intro k
  have hp1 : ∀ v ∈ List.replicate t 1, 1≤v := by
    intro v h; rw [(List.mem_replicate.mp h).2] <;> omega
  obtain ⟨l1,m1,z1⟩ := prefixKeep ds 0 b (0::List.replicate (t+1) 1) (by omega) hp
  let b1 := evalDigits 0 b ds
  change b+ds.length≤b1 at l1
  change b1%2=_ at m1
  obtain ⟨l2,m2,z2⟩ := prefixKeep (List.replicate t 1) (ds.length+1) b1 [1] (by omega) hp1
  let j := ds.length+1+t
  let x := evalDigits (ds.length+1) b1 (List.replicate t 1)
  simp only [List.replicate_zero,List.nil_append,Nat.zero_add] at z1
  rw [replicate_snoc] at z1
  have rs : List.replicate (t+1) 1 = List.replicate t 1 ++ [1] := by
    simpa using (replicate_snoc 1 t []).symm
  rw [rs] at z1
  rw [List.append_assoc] at z2
  simp only [List.length_replicate] at l2 z2
  change b1+t≤x at l2
  have onesSum : (List.replicate t 1).sum=t := by simp
  rw [onesSum] at m2
  change x%2=(b1+t)%2 at m2
  have jx : j+3 ≤ x := by dsimp [j];omega
  have z3 := CDP sentinel j 1 [] x (by omega)
  simp only [List.append_nil,iter] at z3
  have h := R4x k (U j x) (by have := U_ge j x; dsimp [k,j] at *; omega)
  have p := (UW_parity j).1 x (by omega)
  refine ⟨U j x,⟨large_margin j x hk jx,stable_large j x hk jx⟩,by omega,?_⟩
  rw [rs]
  exact z1.trans (z2.trans (z3.trans h))

abbrev Kraw (b a : Nat) (ss : List Nat) (v n : Nat) :=
    raw (ones (2*b+1) (gap (ones (2*a) (gap (runs ss (baseTail n v))))))
abbrev halves (ss : List Nat) := ss.map (· /2)
def validStack (ss : List Nat) := ∀ x ∈ ss, 2≤x ∧ x%2=0

theorem goodValid {s : List Nat} (h : goodStack s) : validStack s := by
  intro x hx; have ⟨a,b⟩ := h x hx; exact ⟨by omega,by omega⟩

theorem halfEven {s : List Nat} (h : goodStack s) : (halves s).sum%2=0 := by
  induction s with
  | nil => rfl
  | cons a s ih =>
    have ⟨_,m⟩ := h a (by simp)
    have k := ih (fun x hx => h x (by simp [hx]))
    change ((a/2)+(halves s).sum)%2=0
    omega

theorem rawK (b a : Nat) (ss : List Nat) (v n : Nat)
    (hs : validStack ss) (mv : v%2=0) :
    Kraw b a ss v n = Kc (halves ss ++ [v/2,0] ++ List.replicate n 1) a b := by
  have z : rgtWith sentinel (halves ss ++ [v/2,0] ++ List.replicate n 1) =
      runs ss (baseTail n v) := by
    induction ss with
    | nil =>
      have h := rgtWith_ones sentinel n []
      simp only [List.append_nil,rgtWith] at h
      simp only [halves,List.map_nil,List.nil_append,List.cons_append,rgtWith,Nat.mul_zero,srep_zero,runs]
      rw [h,show 2*(v/2)=v by omega] <;> rfl
    | cons t ss ih =>
      obtain ⟨_,mt⟩ := hs t (by simp)
      have rest := ih (fun x hx => hs x (by simp [hx]))
      change ones (2*(t/2)) (gap (rgtWith sentinel (halves ss ++ [v/2,0] ++ List.replicate n 1))) = ones t _
      rw [rest,show 2*(t/2)=t by omega]
  unfold Kraw Kc KcWith
  rw [z];rfl

theorem clearRaw (b a : Nat) (ss : List Nat) (v n : Nat)
    (hb : 5≤b+3*a) (hs : validStack ss) (lv : 2≤v) (mv : v%2=0) (hn : 1≤n) :
    let k := ss.length+2+n
    ∃ B, GoodOut k B ∧ B%2=(b+3*a+(halves ss).sum+v/2+n)%2 ∧
      Reaches machine8 (Kraw b a ss v n) (wall k (B+1-k)) := by
  intro k
  let ds := halves ss ++ [v/2]
  have hp : ∀ x ∈ ds, 1≤x := by
    intro x hx
    simp only [ds,halves,List.mem_append,List.mem_map,List.mem_singleton] at hx
    rcases hx with ⟨z,hz,rfl⟩|rfl
    · have := (hs _ hz).1;omega
    · omega
  have dl : ds.length=ss.length+1 := by simp [ds,halves]
  obtain ⟨B,bo,pa,z⟩ := fullDigits ds (n-1) (b+3*a) hb hp (by omega)
  have hK : ds.length+1+(n-1)+1=k := by dsimp [k];omega
  rw [hK,show n-1+1=n by omega] at z
  rw [hK] at bo
  have sumd : ds.sum=(halves ss).sum+v/2 := by simp [ds]
  rw [sumd] at pa
  have go := R1ITER sentinel a (halves ss ++ [v/2,0] ++ List.replicate n 1) b
  rw [rawK b a ss v n hs mv]
  exact ⟨B,bo,by omega,go.trans (by simpa [ds,List.append_assoc] using z)⟩
end BB8
