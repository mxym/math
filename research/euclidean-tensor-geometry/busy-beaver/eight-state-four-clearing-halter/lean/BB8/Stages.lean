import BB8.Exits
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

theorem firstStable : ∃ B,GoodOut 26150883002 B ∧ B%2=0 ∧
  Reaches machine8 blankCfg (wall 26150883002 (B+1-26150883002)) := by
  have a := initialFeedback 26150883001
  have b := R1ITER sentinel 5 (0::List.replicate 26150883001 1) 2
  obtain ⟨B,bo,pa,z⟩ := fullDigits [] 26150883000 17 (by decide) (by simp) (by decide)
  exact ⟨B,bo,pa,blank_to_wall2.trans (a.trans (b.trans z))⟩

def stageK (K N e : Nat) := N+K/5-e

theorem stage1 (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=1) :
    let L := stageK K N 2
    ∃ B,GoodOut L B ∧ B%2=(N+1)%2 ∧ Reaches machine8 (wall K N) (wall L (B+1-L)) := by
  intro L
  obtain ⟨P,V,ss,lp,mp,lv,mv,len,gs,st⟩ := stagePort K N (by omega) (by omega) (by omega)
  let t := (P-8)/4
  have pp : 4*t+8=P := by dsimp [t];omega
  have a := exit1_raw t (runs ss (baseTail (N-2) V))
  rw [pp] at a
  rw [r] at st
  obtain ⟨B,bo,pa,z⟩ := clearRaw 15 (2*t+1) ss V (N-2) (by omega) (goodValid gs) (by omega) (by omega) (by omega)
  have eq : ss.length+2+(N-2)=L := by dsimp [L,stageK];omega
  rw [eq] at bo z
  have h := halfEven gs
  change Reaches machine8 (raw (ones 31 (gap (ones (2*(2*t+1)) (gap (runs ss (baseTail (N-2) V))))))) _ at z
  rw [show 2*(2*t+1)=4*t+2 by omega] at z
  exact ⟨B,bo,by omega,st.trans (a.trans z)⟩

theorem stage2 (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=2) :
    let L := stageK K N 1
    ∃ B,GoodOut L B ∧ B%2=(N+1)%2 ∧ Reaches machine8 (wall K N) (wall L (B+1-L)) := by
  intro L
  obtain ⟨P,V,ss,lp,mp,lv,mv,len,gs,st⟩ := stagePort K N (by omega) (by omega) (by omega)
  let t := (P-8)/4
  have pp : 4*t+8=P := by dsimp [t];omega
  obtain ⟨a,la,ma,z⟩ := exit2_raw t (runs ss (baseTail (N-2) V))
  rw [pp] at z
  rw [r] at st
  let us := (4*t+2)::ss
  have val : validStack us := by
    intro x h
    change x ∈ (4*t+2)::ss at h
    rcases List.mem_cons.mp h with h|h
    · subst x;exact ⟨by omega,by omega⟩
    · exact goodValid gs _ h
  obtain ⟨B,bo,pa,v⟩ := clearRaw 2 a us V (N-2) (by omega) val (by omega) (by omega) (by omega)
  have eq : us.length+2+(N-2)=L := by simp only [us,List.length_cons];dsimp [L,stageK];omega
  rw [eq] at bo v
  have h := halfEven gs
  have hs : (halves us).sum=(4*t+2)/2+(halves ss).sum := rfl
  rw [hs] at pa
  exact ⟨B,bo,by omega,st.trans (z.trans v)⟩

theorem stage4 (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=4) :
    let L := stageK K N 3
    ∃ B,GoodOut L B ∧ B%2=N%2 ∧ Reaches machine8 (wall K N) (wall L (B+1-L)) := by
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
    obtain ⟨B,bo,pa,v⟩ := clearRaw b ((s-6)/2) ss V (N-2) (by omega) (goodValid rest) (by omega) (by omega) (by omega)
    have eq : ss.length+2+(N-2)=L := by simp only [List.length_cons] at len;dsimp [L,stageK];omega
    rw [eq] at bo v
    have h := halfEven rest
    change Reaches machine8 (raw (ones (2*b+1) (gap (ones (2*((s-6)/2)) (gap (runs ss (baseTail (N-2) V))))))) _ at v
    rw [show 2*((s-6)/2)=s-6 by omega] at v
    exact ⟨B,bo,by omega,st.trans (z.trans v)⟩

theorem stage3 (K N : Nat) (hk : 40≤K) (hn : K≤N) (r : K%5=3) : reachesZ (wall K N) := by
  obtain ⟨P,V,ss,lp,mp,lv,mv,len,gs,st⟩ := stagePort K N (by omega) (by omega) (by omega)
  rw [r] at st
  have z := exit3_halts ((P-8)/4) (runs ss (baseTail (N-2) V))
  rw [show 4*((P-8)/4)+8=P by omega] at z
  exact st.andZ z
end BB8
