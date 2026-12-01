import BB8.InitialRank
namespace BB8
set_option maxRecDepth 12000
set_option maxHeartbeats 8000000
private theorem G3film (x : Nat) (L Z : Side) :
    Reaches machine8 (cfgR Q.E (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgL Q.E (b0 ▸ₛ L) (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))))))) := by
  have s0 : Reaches machine8 (cfgR Q.E (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgL Q.F (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))) := Reaches.single (by rfl)
  have s1 : Reaches machine8 (cfgL Q.F (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgR Q.B (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))) := Reaches.single (by rfl)
  have s2 : Reaches machine8 (cfgR Q.B (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgR Q.C (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))) (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))) := Reaches.single (by rfl)
  have s3 : Reaches machine8 (cfgR Q.C (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))) (ones x (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))
      (cfgR Q.C (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))) (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))) := crA x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))) (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))
  have s4 : Reaches machine8 (cfgR Q.C (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))) (b0 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))
      (cfgR Q.A (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))) := Reaches.single (by rfl)
  have s5 : Reaches machine8 (cfgR Q.A (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))
      (cfgR Q.D (b0 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))) := Reaches.single (by rfl)
  have s6 : Reaches machine8 (cfgR Q.D (b0 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))
      (cfgL Q.E (b0 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))) := Reaches.single (by rfl)
  have s7 : Reaches machine8 (cfgL Q.E (b0 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))
      (cfgL Q.F (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))) := Reaches.single (by rfl)
  have s8 : Reaches machine8 (cfgL Q.F (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))
      (cfgL Q.F (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))) := Reaches.single (by rfl)
  have s9 : Reaches machine8 (cfgL Q.F (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))
      (cfgL Q.F (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))) := crF x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))
  have s10 : Reaches machine8 (cfgL Q.F (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))
      (cfgL Q.F (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))) := Reaches.single (by rfl)
  have s11 : Reaches machine8 (cfgL Q.F (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ L))) (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgL Q.F (b0 ▸ₛ (b0 ▸ₛ L)) (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))) := Reaches.single (by rfl)
  have s12 : Reaches machine8 (cfgL Q.F (b0 ▸ₛ (b0 ▸ₛ L)) (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))))
      (cfgR Q.B (b1 ▸ₛ (b0 ▸ₛ L)) (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))) := Reaches.single (by rfl)
  have s13 : Reaches machine8 (cfgR Q.B (b1 ▸ₛ (b0 ▸ₛ L)) (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))))
      (cfgR Q.G (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))) := Reaches.single (by rfl)
  have s14 : Reaches machine8 (cfgR Q.G (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b1 ▸ₛ (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgR Q.C (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))) := Reaches.single (by rfl)
  have s15 : Reaches machine8 (cfgR Q.C (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))))
      (cfgR Q.C (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))) := crA x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))
  have s16 : Reaches machine8 (cfgR Q.C (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))))
      (cfgR Q.C (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))) := Reaches.single (by rfl)
  have s17 : Reaches machine8 (cfgR Q.C (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))))
      (cfgR Q.A (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z)))) := Reaches.single (by rfl)
  have s18 : Reaches machine8 (cfgR Q.A (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ Z))))
      (cfgR Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b1 ▸ₛ (b1 ▸ₛ Z))) := Reaches.single (by rfl)
  have s19 : Reaches machine8 (cfgR Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b1 ▸ₛ (b1 ▸ₛ Z)))
      (cfgL Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b0 ▸ₛ (b1 ▸ₛ Z))) := Reaches.single (by rfl)
  have s20 : Reaches machine8 (cfgL Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b0 ▸ₛ (b1 ▸ₛ Z)))
      (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))) := Reaches.single (by rfl)
  have s21 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))
      (cfgL Q.E (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))) := Reaches.single (by rfl)
  have s22 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))
      (cfgL Q.E (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))) := Reaches.single (by rfl)
  have s23 : Reaches machine8 (cfgL Q.E (ones x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))))
      (cfgL Q.E (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))))) := crE x (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))
  have s24 : Reaches machine8 (cfgL Q.E (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))))
      (cfgL Q.F (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))))) := Reaches.single (by rfl)
  have s25 : Reaches machine8 (cfgL Q.F (b0 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgR Q.B (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))))) := Reaches.single (by rfl)
  have s26 : Reaches machine8 (cfgR Q.B (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b0 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))))))
      (cfgR Q.C (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))))) := Reaches.single (by rfl)
  have s27 : Reaches machine8 (cfgR Q.C (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))))
      (cfgR Q.C (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))) := crA x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))
  have s28 : Reaches machine8 (cfgR Q.C (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))))
      (cfgR Q.C (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))) := Reaches.single (by rfl)
  have s29 : Reaches machine8 (cfgR Q.C (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))))
      (cfgR Q.C (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z)))) := Reaches.single (by rfl)
  have s30 : Reaches machine8 (cfgR Q.C (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b0 ▸ₛ (b0 ▸ₛ (b1 ▸ₛ Z))))
      (cfgR Q.A (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b0 ▸ₛ (b1 ▸ₛ Z))) := Reaches.single (by rfl)
  have s31 : Reaches machine8 (cfgR Q.A (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b0 ▸ₛ (b1 ▸ₛ Z)))
      (cfgR Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))))) (b1 ▸ₛ Z)) := Reaches.single (by rfl)
  have s32 : Reaches machine8 (cfgR Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))))) (b1 ▸ₛ Z))
      (cfgL Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))))) (b0 ▸ₛ Z)) := Reaches.single (by rfl)
  have s33 : Reaches machine8 (cfgL Q.D (b0 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))))) (b0 ▸ₛ Z))
      (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b0 ▸ₛ (b0 ▸ₛ Z))) := Reaches.single (by rfl)
  have s34 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))))) (b0 ▸ₛ (b0 ▸ₛ Z)))
      (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))) := Reaches.single (by rfl)
  have s35 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))))) (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z))))
      (cfgL Q.E (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z))))) := Reaches.single (by rfl)
  have s36 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))))) (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))
      (cfgL Q.E (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))) := Reaches.single (by rfl)
  have s37 : Reaches machine8 (cfgL Q.E (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))))) (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z))))))
      (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z))))))) := crE x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))
  have s38 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L)))) (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))))
      (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))))) := Reaches.single (by rfl)
  have s39 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ L))) (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z))))))))
      (cfgL Q.E (b1 ▸ₛ (b0 ▸ₛ L)) (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z))))))))) := Reaches.single (by rfl)
  have s40 : Reaches machine8 (cfgL Q.E (b1 ▸ₛ (b0 ▸ₛ L)) (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))))))
      (cfgL Q.E (b0 ▸ₛ L) (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (ones x (b1 ▸ₛ (b1 ▸ₛ (b1 ▸ₛ (b0 ▸ₛ (b0 ▸ₛ Z)))))))))) := Reaches.single (by rfl)
  exact s0.trans (s1.trans (s2.trans (s3.trans (s4.trans (s5.trans (s6.trans (s7.trans (s8.trans (s9.trans (s10.trans (s11.trans (s12.trans (s13.trans (s14.trans (s15.trans (s16.trans (s17.trans (s18.trans (s19.trans (s20.trans (s21.trans (s22.trans (s23.trans (s24.trans (s25.trans (s26.trans (s27.trans (s28.trans (s29.trans (s30.trans (s31.trans (s32.trans (s33.trans (s34.trans (s35.trans (s36.trans (s37.trans (s38.trans (s39.trans (s40))))))))))))))))))))))))))))))))))))))))

theorem raw23 (k p : Nat) (Z : Side) (hk : 2*k+1 ≤ p) :
    Reaches machine8
      (cfgR Q.E const0 (b0 ▸ₛ srep [b1] (p)
        (b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ srep [b0] (2 * k) (b1 ▸ₛ b1 ▸ₛ Z))))
      (cfgR Q.E const0 (b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ b0 ▸ₛ srep [b1, b1, b0, b0] k
        (srep [b1] (p + 5 - 2*k) (b0 ▸ₛ b0 ▸ₛ Z)))) := by
  have h1 := START (p) (b0 ▸ₛ srep [b0] (2 * k) (b1 ▸ₛ b1 ▸ₛ Z))
  have heq1 : 3 + (p) = (2 * k + 1) + ((p + 1 - 2 * k) + 1) := by omega
  have hz3 : b0 ▸ₛ b0 ▸ₛ b0 ▸ₛ srep [b0] (2 * k) (b1 ▸ₛ b1 ▸ₛ Z) =
             srep [b0] ((2 * k + 1) + 2) (b1 ▸ₛ b1 ▸ₛ Z) := by
    rw [show (2 * k + 1) + 2 = 3 + 2 * k by omega, srep_add]; rfl
  rw [heq1, hz3] at h1
  have h2 := FWS (2 * k + 1) const0 (p + 1 - 2 * k) (b1 ▸ₛ b1 ▸ₛ Z)
  have heq2 : (p + 1 - 2 * k) + 1 = (p - 2 * k) + 2 := by omega
  have hl2 : b0 ▸ₛ srep [b0, b1] (2 * k + 1) const0 =
             b0 ▸ₛ b0 ▸ₛ b1 ▸ₛ srep [b0, b1] (2 * k) const0 := by
    rw [show 2 * k + 1 = 1 + 2 * k by omega, srep_add]; rfl
  rw [heq2, hl2] at h2
  rw [heq2] at h1
  have h3 := TURN (srep [b0, b1] (2 * k) const0) (p - 2 * k) Z
  rw [srep_double [b0, b1] k const0] at h2 h3
  simp only [List.cons_append, List.nil_append] at h2 h3
  have h4 := BWS k const0 (srep [b1] (5 + (p - 2 * k)) (b0 ▸ₛ b0 ▸ₛ Z))
  have h5 := FINB (srep [b1, b1, b0, b0] k (srep [b1] (5 + (p - 2 * k)) (b0 ▸ₛ b0 ▸ₛ Z)))
  have heq5 : 5 + (p - 2 * k) = p + 5 - 2*k := by omega
  rw [heq5] at h3 h4 h5
  exact h1.trans (h2.trans (h3.trans (h4.trans h5)))



abbrev zeros (n : Nat) (R : Side) := srep [b0] n R
abbrev oz := [b0,b1]

theorem G3 (x : Nat) (Z : Side) :
    Reaches machine8 (raw (ones x ([b0,b0,b0,b1,b1] ++ₛ Z))) (raw (ones (x+6) (gap Z))) := by
  have a := G3film x const0 Z
  change Reaches machine8 (cfgR Q.E (List.replicate 3 b0 ++ₛ const0) _) (raw (ones 3 (ones x (ones 3 (gap Z))))) at a
  rw [← const0_eq_sapp_replicate] at a
  rw [show x+6 = (3+x)+3 by omega]
  unfold ones
  rw [srep_add [b1] (3+x) 3, srep_add [b1] 3 x]
  exact a

theorem pairsGap (n x : Nat) (Z : Side) :
    Reaches machine8 (raw (ones x (b0 ▸ₛ ones (2*n) Z)))
      (raw (ones (x+4*n) (b0 ▸ₛ Z))) := by
  induction n generalizing x with
  | zero => exact Reaches.refl _
  | succ n ih =>
    rw [show 2*(n+1) = 2+(2*n) by omega]
    unfold ones
    rw [srep_add [b1] 2 (2*n)]
    have h := (G1pair x (ones (2*n) Z)).trans (ih (x+4))
    rw [show x+4+4*n = x+4*(n+1) by omega] at h
    exact h

theorem evenPort0 (n : Nat) (Z : Side) :
  Reaches machine8 (port 0 (ones (2*n+4) (gap (b1 ▸ₛ b1 ▸ₛ Z))))
    (raw (ones (4*n+13) (gap Z))) := by
  rw [show 2*n+4=4+2*n by omega]
  unfold ones
  rw [srep_add [b1] 4 (2*n)]
  have a := P4_zero (ones (2*n) (gap (b1 ▸ₛ b1 ▸ₛ Z)))
  have b := pairsGap n 7 (gap (b1 ▸ₛ b1 ▸ₛ Z))
  have c := G3 (7+4*n) Z
  rw [show 7+4*n+6=4*n+13 by omega] at c
  exact a.trans (b.trans c)

theorem preTurn (g n : Nat) (Y : Side) :
    Reaches machine8 (raw (ones (g+n) (zeros (g+3) Y)))
      (cfgL Q.F (b0 ▸ₛ srep oz g const0) (ones (n+3) (gap Y))) := by
  have a := START (g+n) (zeros g Y)
  have b := FWS g const0 (n+2) Y
  rw [show 3+(g+n) = g+((n+2)+1) by omega] at a
  have az : b0 ▸ₛ b0 ▸ₛ zeros g Y = zeros (g+2) Y := by
    rw [show g+2=2+g by omega]; exact (srep_add [b0] 2 g Y).symm
  rw [az] at a
  rw [show g+3=3+g by omega]; unfold zeros; rw [srep_add [b0] 3 g]
  exact a.trans b

theorem align02 (j : Nat) :
    srep oz (2*j) const0 = b0 ▸ₛ srep lr j const0 := by
  rw [srep_double]
  exact align_srep_const0 [b1,b0,b1] j

theorem foldTwo (j u : Nat) (Z : Side) :
    Reaches machine8 (raw (ones (2*j+1+u) (zeros (2*j+4) ([b1,b0,b0,b1,b1] ++ₛ Z))))
      (port j (ones (u+8) (gap Z))) := by
  let L := srep oz (2*j) const0
  have a := preTurn (2*j+1) u ([b1,b0,b0,b1,b1] ++ₛ Z)
  have b := EAT_1 L (u+1) ([b0,b1,b1] ++ₛ Z)
  have c := FW (b1 ▸ₛ L) (u+4) (b1 ▸ₛ b1 ▸ₛ Z)
  have d := TURN (b1 ▸ₛ L) (u+3) Z
  rw [show 5+(u+3)=u+8 by omega] at d
  have e := FIN (srep lr j const0) (ones (u+7) (gap Z))
  have e0 : ones (u+8) (gap Z) = b1 ▸ₛ ones (u+7) (gap Z) := rfl
  have L0 : L = b0 ▸ₛ srep lr j const0 := align02 j
  conv at d => arg 3; rw [L0]
  exact a.trans (b.trans (c.trans (d.trans e)))

private theorem edge01 (T : Side) :
    Reaches machine8 (cfgL Q.F (b0 ▸ₛ b1 ▸ₛ const0) (b1 ▸ₛ b0 ▸ₛ T))
      (raw (pair ++ₛ T)) := by
  have a := winRun_reaches machine8 6
    ⟨Q.F,[b1,b0],b0,[b1,b0]⟩ ⟨Q.E,[],b0,[b1,b1,b0,b0]⟩ (by rfl) const0 T
  change Reaches machine8 (cfgL Q.F (b0 ▸ₛ b1 ▸ₛ b0 ▸ₛ const0) _) _ at a
  rw [← const0_unfold] at a
  exact a

theorem oddFold (j n : Nat) (Z : Side) :
    Reaches machine8 (raw (ones (2*j+2+n) (zeros (2*j+5) (b1 ▸ₛ b1 ▸ₛ Z))))
      (raw (srep pair (j+1) (ones (n+6) (gap Z)))) := by
  have a := preTurn (2*j+2) n (b1 ▸ₛ b1 ▸ₛ Z)
  have b := TURN (srep oz (2*j+1) const0) (n+1) Z
  have hc : srep oz (2*j+1) const0 = srep [b0,b1,b0,b1] j (oz ++ₛ const0) := by
    rw [srep_succ_right oz, srep_double]
    rfl
  conv at b => arg 3; rw [hc]
  rw [show 5+(n+1)=n+6 by omega] at b
  have c := BWS j (oz ++ₛ const0) (ones (n+6) (gap Z))
  have d := edge01 (srep pair j (ones (n+6) (gap Z)))
  exact a.trans (b.trans (c.trans d))
end BB8
