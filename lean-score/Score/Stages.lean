import Score.Bounds
namespace BB8
namespace Sharp
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

/-- Four base updates from register 3 give exactly 603; this fixed small selector
therefore opens with D=1211, not merely an unspecified 3 mod 4. -/
theorem twoExact (t : Nat) (T : Side) : Reaches machine8 (G 2 (4*t+8) T)
      (raw (ones 5 (gap (ones (2*605) (gap (ones (4*t+2) (gap T))))))) := by
  let X := b0 ▸ₛ ones (4*t+4) (gap T)
  have a := P4_pos 1 (ones (4*t+4) (gap T))
  have b := R1ITER (ones 8 X) 1 [] 0
  have h := lane_units 4 0 3 X (by decide)
  have u : iter 4 (U 0) 3 = 603 := by decide
  rw [u] at h
  have e := laneOdd 0 603 (ones (4*t+2) (gap T)) (by decide)
  have m := MC 2 (ones 1210 (gap (ones (4*t+2) (gap T))))
  have eq (R : Side) : ones 1211 R = b1 ▸ₛ ones 1210 R := by rfl
  change Reaches machine8 _ (raw (srep pair 1 (ones 1211 (gap (ones (4*t+2) (gap T)))))) at e
  conv at e => arg 3; rw [eq]
  exact a.trans (b.trans (h.trans (e.trans m)))

theorem firstSharp : ∃ B,StrongOut 26150883002 B ∧ B%2=0 ∧
  Reaches machine8 blankCfg (wall 26150883002 (B+1-26150883002)) := by
  have a := initialFeedback 26150883001
  have b := R1ITER sentinel 5 (0::List.replicate 26150883001 1) 2
  obtain ⟨B,bo,pa,z⟩ := fullStrong [] 26150883000 17 (by decide) (by simp) (by decide)
  exact ⟨B,bo,pa,blank_to_wall2.trans (a.trans (b.trans z))⟩

def stageK (K N e : Nat) := N+K/5-e

theorem oneSharp (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=1) :
    let L := stageK K N 2
    ∃ B,StrongOut L B ∧ B%2=(N+1)%2 ∧ Reaches machine8 (wall K N) (wall L (B+1-L)) := by
  intro L
  obtain ⟨P,V,ss,lp,mp,lv,mv,len,gs,st⟩ := stagePort K N (by omega) (by omega) (by omega)
  let t := (P-8)/4
  have pp : 4*t+8=P := by dsimp [t];omega
  have a := exit1_raw t (runs ss (baseTail (N-2) V))
  rw [pp] at a
  rw [r] at st
  obtain ⟨B,bo,pa,z⟩ := clearStrong 15 (2*t+1) ss V (N-2) (by omega) (goodValid gs) (by omega) (by omega) (by omega)
  have eq : ss.length+2+(N-2)=L := by dsimp [L,stageK];omega
  rw [eq] at bo z
  have h := halfEven gs
  change Reaches machine8 (raw (ones 31 (gap (ones (2*(2*t+1)) (gap (runs ss (baseTail (N-2) V))))))) _ at z
  rw [show 2*(2*t+1)=4*t+2 by omega] at z
  exact ⟨B,bo,by omega,st.trans (a.trans z)⟩

theorem twoSharp (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=2) :
    let L := stageK K N 1
    ∃ B,StrongOut L B ∧ B%2=(N+1)%2 ∧ Reaches machine8 (wall K N) (wall L (B+1-L)) := by
  intro L
  obtain ⟨P,V,ss,lp,mp,lv,mv,len,gs,st⟩ := stagePort K N (by omega) (by omega) (by omega)
  let t := (P-8)/4
  have pp : 4*t+8=P := by dsimp [t];omega
  let a := 605
  have la : 5≤a := by decide
  have ma : a%2=1 := by decide
  have z := twoExact t (runs ss (baseTail (N-2) V))
  rw [pp] at z
  rw [r] at st
  let us := (4*t+2)::ss
  have val : validStack us := by
    intro x h
    change x ∈ (4*t+2)::ss at h
    rcases List.mem_cons.mp h with h|h
    · subst x;exact ⟨by omega,by omega⟩
    · exact goodValid gs _ h
  obtain ⟨B,bo,pa,v⟩ := clearStrong 2 a us V (N-2) (by omega) val (by omega) (by omega) (by omega)
  have eq : us.length+2+(N-2)=L := by simp only [us,List.length_cons];dsimp [L,stageK];omega
  rw [eq] at bo v
  have h := halfEven gs
  have hs : (halves us).sum=(4*t+2)/2+(halves ss).sum := rfl
  rw [hs] at pa
  exact ⟨B,bo,by omega,st.trans (z.trans v)⟩

theorem fourSharp (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=4) :
    let L := stageK K N 3
    ∃ B,StrongOut L B ∧ B%2=N%2 ∧ Reaches machine8 (wall K N) (wall L (B+1-L)) := by
  intro L
  obtain ⟨P,V,ss,lp,mp,lv,mv,len,gs,st⟩ := stagePort K N (by omega) (by omega) (by omega)
  let t := (P-8)/4
  have pp : 4*t+8=P := by dsimp [t];omega
  rw [r] at st
  cases ss with
  | nil => simp only [List.length_nil] at len;omega
  | cons s ss =>
    have ⟨ls,ms⟩ := gs s (by simp)
    have rest : goodStack ss := fun x hx => gs x (by simp [hx])
    obtain ⟨b,lb,mb,z⟩ := exit4_raw t s (runs ss (baseTail (N-2) V)) ls
    rw [pp] at z
    obtain ⟨B,bo,pa,v⟩ := clearStrong b ((s-6)/2) ss V (N-2) (by omega) (goodValid rest) (by omega) (by omega) (by omega)
    have eq : ss.length+2+(N-2)=L := by simp only [List.length_cons] at len;dsimp [L,stageK];omega
    rw [eq] at bo v
    have h := halfEven rest
    change Reaches machine8 (raw (ones (2*b+1) (gap (ones (2*((s-6)/2)) (gap (runs ss (baseTail (N-2) V))))))) _ at v
    rw [show 2*((s-6)/2)=s-6 by omega] at v
    exact ⟨B,bo,by omega,st.trans (z.trans v)⟩

end Sharp
end BB8
