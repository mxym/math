import BB8.Clearing
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000

theorem peel (n k : Nat) (R : Side) (h : k ≤ n) :
    ones n R = ones k (ones (n-k) R) := by
  conv => lhs; rw [show n=k+(n-k) by omega]
  exact srep_add [b1] k (n-k) R

theorem oddSplit (n : Nat) (R : Side) (h : n%2=1) :
    ones n R = ones (2*(n/2)) (b1 ▸ₛ R) := by
  conv => lhs; rw [show n=2*(n/2)+1 by omega]
  unfold ones; rw [srep_succ_right];rfl

theorem exit1_raw (t : Nat) (T : Side) :
    Reaches machine8 (G 1 (4*t+8) T) (raw (ones 31 (gap (ones (4*t+2) (gap T))))) := by
  have a := P4_pos 0 (ones (4*t+4) (gap T))
  have b := MCS 8 1 (b0 ▸ₛ ones (4*t+4) (gap T))
  have c := G3 25 (ones (4*t+2) (gap T))
  exact a.trans (b.trans c)

theorem exit2_raw (t : Nat) (T : Side) :
    ∃ a,1≤a ∧ a%2=1 ∧ Reaches machine8 (G 2 (4*t+8) T)
      (raw (ones 5 (gap (ones (2*a) (gap (ones (4*t+2) (gap T))))))) := by
  obtain ⟨d,lo,m,z⟩ := Bcore 0 (4*t) T
  have a := MC 2 (ones (2*(d/2)) (gap (ones (4*t+2) (gap T))))
  have e : ones d (gap (ones (4*t+2) (gap T))) =
      b1 ▸ₛ ones (2*(d/2)) (gap (ones (4*t+2) (gap T))) := by
    conv => lhs; rw [show d=1+2*(d/2) by omega]
    unfold ones; rw [srep_add [b1] 1];rfl
  conv at z => arg 3; rw [e]
  exact ⟨d/2,by omega,by omega,z.trans a⟩

theorem exit3_halts (t : Nat) (T : Side) : reachesZ (G 3 (4*t+8) T) := by
  obtain ⟨d,lo,m,z⟩ := Bcore 1 (4*t) T
  let R := gap (ones (4*t+2) (gap T))
  have a := MCS 2 2 (gap (ones d R))
  obtain ⟨p',lp,mp,b⟩ := evenUnits 8 (d/2) (b1 ▸ₛ R) (by decide) (by decide)
  rw [← oddSplit d R (by omega)] at b
  have h := foldTwo 0 (p'-1) (ones (4*t) (gap T))
  rw [show 2*0+1+(p'-1)=p' by omega] at h
  have tail := oddPortZero_halts ((p'+2)/2) (b0 ▸ₛ ones (4*t) (gap T))
  rw [show 2*((p'+2)/2)+5=p'-1+8 by omega] at tail
  exact z.andZ (a.andZ (b.andZ (h.andZ tail)))

theorem fourOnce (b : Nat) (R : Side) :
    Reaches machine8 (lane 0 b ([b1,b0,b0,b1,b1,b1,b1] ++ₛ R))
      (raw (ones (4*b+21) (gap R))) := by
  have z := laneTwo 0 b (b1 ▸ₛ b1 ▸ₛ R) (by omega)
  have c := evenPort0 (b+2) R
  rw [show 2*(b+2)+4=2*b+8-2*0 by omega,show 4*(b+2)+13=4*b+21 by omega] at c
  exact z.trans c

theorem finish4core (p S : Nat) (Y : Side) (lp : 1≤p) (mp : p%4=0) (ls : 6≤S) :
    ∃ b,5≤b ∧ b%2=0 ∧ Reaches machine8 (evenLane p (gap (ones S (gap Y))))
      (raw (ones (2*b+1) (gap (ones (S-6) (gap Y))))) := by
  let W := ones (S-2) (gap Y)
  have a := raw23one p W (by omega)
  have e0 : ones S (gap Y) = b1 ▸ₛ b1 ▸ₛ W := peel S 2 (gap Y) (by omega)
  have b := R1ITER (ones (p+3) (gap W)) 1 [] 0
  have c := lane_units ((p+3)/2) 0 3 (b1 ▸ₛ gap W) (by decide)
  rw [← oddSplit (p+3) (gap W) (by omega)] at c
  let f := iter ((p+3)/2) (U 0) 3
  have x := fourOnce f (ones (S-6) (gap Y))
  have e1 : W = ones 4 (ones (S-6) (gap Y)) := by
    dsimp [W]; rw [peel (S-2) 4 _ (by omega),show S-2-4=S-6 by omega] <;> rfl
  conv at c => arg 3; rw [e1]
  rw [e0]
  rw [show 4*f+21=2*(2*f+10)+1 by omega] at x
  exact ⟨2*f+10,by omega,by omega,a.trans (b.trans (c.trans x))⟩

private theorem fourAfter (f d t S : Nat) (Y : Side)
    (lo : 7≤d) (md : d%4=3) (ls : 16≤S) :
    let R := gap (ones (4*t+2) (gap (ones S (gap Y))))
    ∃ b,5≤b ∧ b%2=0 ∧ Reaches machine8 (lane 0 f (b1 ▸ₛ gap (ones (d-2) R)))
      (raw (ones (2*b+1) (gap (ones (S-6) (gap Y))))) := by
  intro R
  have e1 : ones (d-2) R = ones 4 (ones (d-6) R) := by
    conv => lhs; rw [peel (d-2) 4 _ (by omega),show d-2-4=d-6 by omega]
  rw [e1]
  have b := fourOnce f (ones (d-6) R)
  have c := MCS (d-6) (4*f+21) R
  let p := 3*(d-6)+(4*f+21)
  have p0 : 1≤p := by dsimp [p];omega
  have pm : p%4=0 := by dsimp [p];omega
  obtain ⟨p',lp,mp,q⟩ := evenUnits p (2*t+1) (gap (ones S (gap Y))) p0 pm
  rw [show 2*(2*t+1)=4*t+2 by omega] at q
  obtain ⟨v,lv,mv,h⟩ := finish4core p' S Y lp mp (by omega)
  exact ⟨v,lv,mv,b.trans (c.trans (q.trans h))⟩

theorem exit4_raw (t S : Nat) (Y : Side) (ls : 16≤S) :
    ∃ b,5≤b ∧ b%2=0 ∧ Reaches machine8 (G 4 (4*t+8) (ones S (gap Y)))
      (raw (ones (2*b+1) (gap (ones (S-6) (gap Y))))) := by
  let R := gap (ones (4*t+2) (gap (ones S (gap Y))))
  obtain ⟨d,lo,md,z⟩ := Bcore 2 (4*t) (ones S (gap Y))
  have a := prefix43 (ones (d-2) R)
  have e0 : ones d R = b1 ▸ₛ b1 ▸ₛ ones (d-2) R := peel d 2 R (by omega)
  change Reaches machine8 _ (raw (srep pair 3 (ones d R))) at z
  conv at z => arg 3; rw [e0]
  obtain ⟨v,lv,mv,h⟩ := fourAfter F43 d t S Y lo md ls
  exact ⟨v,lv,mv,z.trans (a.trans h)⟩
end BB8
