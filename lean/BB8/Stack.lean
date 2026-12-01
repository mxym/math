import BB8.Bridges
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000

def runs : List Nat → Side → Side
  | [], R => R
  | a::s, R => ones a (gap (runs s R))
theorem runs_append (s t : List Nat) (R : Side) :
    runs (s++t) R = runs s (runs t R) := by
  induction s with
  | nil => rfl
  | cons a s ih => simp only [List.cons_append,runs,ih]
def goodStack (s : List Nat) := ∀ x ∈ s, 16 ≤ x ∧ x%4=0

theorem descend (d r p : Nat) (Y : Side) (hr : 1 ≤ r) (hp : 100 ≤ p) (mp : p%4=0) :
    ∃ P ss, 100 ≤ P ∧ P%4=0 ∧ ss.length=d ∧ goodStack ss ∧
      Reaches machine8 (G (5*d+r) p Y) (G r P (runs ss Y)) := by
  induction d generalizing p Y with
  | zero => exact ⟨p,[],hp,mp,rfl,by simp [goodStack],by simpa [runs] using (Reaches.refl (tm:=machine8) (G r p Y))⟩
  | succ d ih =>
    obtain ⟨P,L,M,z⟩ := Bstep (5*d+r-1) (p-8) Y
    rw [show 5*d+r-1+6=5*(d+1)+r by omega,show p-8+8=p by omega,show 5*d+r-1+1=5*d+r by omega] at z
    obtain ⟨P',ss,l,m,len,g,z'⟩ := ih P (ones (p-8) (gap Y)) L M
    refine ⟨P',ss++[p-8],l,m,by simp [len],?_,?_⟩
    · intro x hx
      simp only [List.mem_append,List.mem_singleton] at hx
      rcases hx with h|rfl
      · exact g _ h
      · exact ⟨by omega,by omega⟩
    · rw [runs_append]; exact z.trans z'

abbrev baseTail (n v : Nat) := ones v (gap (gap (srep pair n sentinel)))

theorem preparePort (k n : Nat) :
    ∃ P V, 100 ≤ P ∧ P%4=0 ∧ 16 ≤ V ∧ V%4=2 ∧
      Reaches machine8 (wall (k+11) (n+2)) (G (k+1) P (baseTail n V)) := by
  let T := srep pair n sentinel
  have a := P2_pos (k+10) (gap (srep pair (n+1) sentinel))
  obtain ⟨W,lo,par,b⟩ := Afour (k+5) 2 (gap T)
  have c := P2_pos (k+5) (ones (W-2) (gap (gap T)))
  have eqW : ones W (gap (gap T)) = b1 ▸ₛ b1 ▸ₛ ones (W-2) (gap (gap T)) := by
    conv => lhs; rw [show W=2+(W-2) by omega]
    unfold ones; rw [srep_add [b1] 2 (W-2)]; rfl
  rw [← eqW] at c
  obtain ⟨P,l,m,e⟩ := Atwo k 2 (baseTail n (W-4))
  have eqW2 : ones (W-2) (gap (gap T)) = b1 ▸ₛ b1 ▸ₛ baseTail n (W-4) := by
    rw [show W-2=2+(W-4) by omega]; unfold ones
    rw [srep_add [b1] 2 (W-4)]; rfl
  conv at c => arg 3; rw [eqW2]
  exact ⟨P,W-4,l,m,by omega,by omega,a.trans (b.trans (c.trans e))⟩

theorem stagePort (K N : Nat) (hi : 20 ≤ K) (nn : 2 ≤ N) (nr : K%5≠0) :
    ∃ P V ss, 100 ≤ P ∧ P%4=0 ∧ 16≤V ∧ V%4=2 ∧ ss.length=K/5-2 ∧ goodStack ss ∧
      Reaches machine8 (wall K N) (G (K%5) P (runs ss (baseTail (N-2) V))) := by
  obtain ⟨p,V,l,m,lv,mv,h⟩ := preparePort (K-11) (N-2)
  rw [show K-11+11=K by omega,show N-2+2=N by omega] at h
  obtain ⟨P,s,lp,mp,ls,gs,z⟩ := descend (K/5-2) (K%5) p (baseTail (N-2) V) (by omega) l m
  rw [show 5*(K/5-2)+K%5=K-11+1 by omega] at z
  exact ⟨P,V,s,lp,mp,lv,mv,ls,gs,h.trans z⟩
end BB8
