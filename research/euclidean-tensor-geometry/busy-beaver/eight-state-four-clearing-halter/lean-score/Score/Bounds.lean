import BB8.Halt
namespace BB8
namespace Sharp
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000
def StrongOut (K b : Nat) := GoodOut K b ∧ arrow (K-1) 3 19 ≤ b
theorem fullStrong (ds : List Nat) (t b : Nat) (hb : 17≤b) (hp : ∀ v ∈ ds, 1≤v)
    (hk : 2 ≤ ds.length+1+t) :
    let k := ds.length+1+t+1
    ∃ B, StrongOut k B ∧ B%2=(b+ds.sum+t+1)%2 ∧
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
  have sharp : arrow j 3 19 ≤ U j x := Nat.le_trans (arrow_mono (a:=3) (k:=j) (by decide) (by dsimp [j];omega : 19≤x+3-j)) (U_lower j x)
  refine ⟨U j x,⟨⟨large_margin j x hk jx,stable_large j x hk jx⟩,sharp⟩,by omega,?_⟩
  rw [rs]
  exact z1.trans (z2.trans (z3.trans h))

theorem clearStrong (b a : Nat) (ss : List Nat) (v n : Nat)
    (hb : 17≤b+3*a) (hs : validStack ss) (lv : 2≤v) (mv : v%2=0) (hn : 1≤n) :
    let k := ss.length+2+n
    ∃ B, StrongOut k B ∧ B%2=(b+3*a+(halves ss).sum+v/2+n)%2 ∧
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
  obtain ⟨B,bo,pa,z⟩ := fullStrong ds (n-1) (b+3*a) hb hp (by omega)
  have hK : ds.length+1+(n-1)+1=k := by dsimp [k];omega
  rw [hK,show n-1+1=n by omega] at z
  rw [hK] at bo
  have sumd : ds.sum=(halves ss).sum+v/2 := by simp [ds]
  rw [sumd] at pa
  have go := R1ITER sentinel a (halves ss ++ [v/2,0] ++ List.replicate n 1) b
  rw [rawK b a ss v n hs mv]
  exact ⟨B,bo,by omega,go.trans (by simpa [ds,List.append_assoc] using z)⟩
end Sharp
end BB8
