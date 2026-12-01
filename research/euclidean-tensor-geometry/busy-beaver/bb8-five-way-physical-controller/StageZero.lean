import BB8.Stages
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 4500000

theorem fiveHead (f d : Nat) (R : Side) (hd : 3 ≤ d) :
    Reaches machine8 (lane 0 f (b1 ▸ₛ gap (gap (ones d R))))
      (lane 0 (3*f+10) (ones (d-2) R)) := by
  let Z := ones (d-2) R
  have aa := laneFour 0 f Z (by omega)
  have e : ones d R = b1 ▸ₛ b1 ▸ₛ Z := peel d 2 R (by omega)
  rw [e]
  change Reaches machine8 (lane 0 f ([b1,b0,b0,b0,b0,b1,b1] ++ₛ Z))
      (lane 0 (3*f+10) Z)
  have bb := P2_zero (ones (2*f+4) (gap Z))
  have se : ones (2*f+6-2*0) (gap Z) = b1 ▸ₛ b1 ▸ₛ ones (2*f+4) (gap Z) := by
    rw [peel (2*f+6-2*0) 2 (gap Z) (by omega),show 2*f+6-2*0-2=2*f+4 by omega]
    rfl
  rw [se] at aa
  have cc := MCS (2*f+4) 9 (gap Z)
  have endp : lane 0 (3*f+10) Z = raw (ones (3*(2*f+4)+9) (gap (gap Z))) := by
    rw [lane_eq,show 2*(3*f+10)+1=3*(2*f+4)+9 by omega]
    rfl
  rw [endp]
  exact aa.trans (bb.trans cc)

theorem exit5_native (t : Nat) (ht : 1≤t) (T : Side) :
    ∃ b, 5≤b ∧ b%2=0 ∧ Reaches machine8 (G 5 (4*t+8) T)
      (raw (ones (2*b+1) (gap (ones (4*t-2) (gap T))))) := by
  let R := gap (ones (4*t+2) (gap T))
  obtain ⟨d,lo,md,z⟩ := Bcore 3 (4*t) T
  have a := prefix43 (gap (ones d R))
  have b := fiveHead F43 d R (by omega)
  let v := (d-3)/2
  let f := iter v (U 0) (3*F43+10)
  have c := lane_units v 0 (3*F43+10) (b1 ▸ₛ R) (by omega)
  have sd : ones (d-2) R = ones (2*v) (b1 ▸ₛ R) := by
    have eq : d-2=2*v+1 := by dsimp [v];omega
    unfold ones
    rw [eq,srep_succ_right]
    rfl
  rw [sd] at b
  have E := laneTwo 0 f (ones (4*t) (gap T)) (by omega)
  have fr : b1 ▸ₛ R = [b1,b0,b0,b1,b1] ++ₛ ones (4*t) (gap T) := by
    rfl
  rw [fr] at c
  have post := evenPort0 (f+2) (ones (4*t-2) (gap T))
  have et : ones (4*t) (gap T) = b1 ▸ₛ b1 ▸ₛ ones (4*t-2) (gap T) :=
    peel (4*t) 2 _ (by omega)
  conv at E => arg 3; rw [et,show 2*f+8-2*0=2*(f+2)+4 by omega]
  refine ⟨2*f+10,by omega,by omega,?_⟩
  rw [show 2*(2*f+10)+1=4*(f+2)+13 by omega]
  exact z.trans (a.trans (b.trans (c.trans (E.trans post))))

theorem stage0_native (K N : Nat) (hk : 20≤K) (hn : K≤N) (r : K%5=0) :
    let L := stageK K N 3
    ∃ B, GoodOut L B ∧ B%2=N%2 ∧ Reaches machine8 (wall K N) (wall L (B+1-L)) := by
  intro L
  obtain ⟨p,V,l,m,lv,mv,h⟩ := preparePort (K-11) (N-2)
  rw [show K-11+11=K by omega,show N-2+2=N by omega] at h
  obtain ⟨P,ss,lp,mp,ls,gs,z⟩ := descend (K/5-3) 5 p (baseTail (N-2) V) (by decide) l m
  rw [show 5*(K/5-3)+5=K-11+1 by omega] at z
  let t := (P-8)/4
  have pp : 4*t+8=P := by dsimp [t];omega
  obtain ⟨b,lb,pb,e⟩ := exit5_native t (by dsimp [t];omega) (runs ss (baseTail (N-2) V))
  rw [pp] at e
  obtain ⟨B,bo,pa,w⟩ := clearRaw b (2*t-1) ss V (N-2) (by omega) (goodValid gs) (by omega) (by omega) (by omega)
  have n : ss.length+2+(N-2)=L := by dsimp [L,stageK];omega
  rw [n] at bo w
  have sm := halfEven gs
  change Reaches machine8 (raw (ones (2*b+1) (gap (ones (2*(2*t-1)) (gap (runs ss (baseTail (N-2) V))))))) _ at w
  have ht : 1≤t := by dsimp [t];omega
  rw [show 2*(2*t-1)=4*t-2 by omega] at w
  exact ⟨B,bo,by omega,h.trans (z.trans (e.trans w))⟩
/-- One complete native branch at every residue, for a prepared large wall.
A returned wall can of course halt in a later round. -/
def fiveWayStep (K N : Nat) : Prop :=
  let r := K%5
  if r=3 then reachesZ (wall K N) else
    let L := stageK K N (if r=1 then 2 else if r=2 then 1 else 3)
    ∃ B, GoodOut L B ∧ B%2=(if r=1 ∨ r=2 then (N+1)%2 else N%2) ∧
      Reaches machine8 (wall K N) (wall L (B+1-L))

theorem fiveWay_native (K N : Nat) (hk : 40≤K) (hn : K≤N) : fiveWayStep K N := by
  have h : K%5=0 ∨ K%5=1 ∨ K%5=2 ∨ K%5=3 ∨ K%5=4 := by omega
  rcases h with h|h|h|h|h
  · simpa [fiveWayStep,h] using stage0_native K N (by omega) hn h
  · simpa [fiveWayStep,h] using stage1 K N hk hn h
  · simpa [fiveWayStep,h] using stage2 K N hk hn h
  · simpa [fiveWayStep,h] using stage3 K N hk hn h
  · simpa [fiveWayStep,h] using stage4 K N hk hn h

#print axioms exit5_native
#print axioms stage0_native
#print axioms fiveWay_native
end BB8
