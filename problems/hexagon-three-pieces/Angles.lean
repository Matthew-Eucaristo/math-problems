import Belt

namespace Hive.Quad

def angle (n u v : ℤ) : Box := ⟨u,n,-n+max 0 v,n-max 0 u,-n,-v⟩
def phi (n u v : ℤ) := 2*(n-u)*(n-v) - (min u 0)^2 - (min v 0)^2

variable {n u v x y : ℤ} {s : Finset Box} {a b c d e f : Box}

theorem angle_good (hn : 2 ≤ n) (hu : mark n u) (hv : mark n v) :
    Good n (angle n u v) := by
  simp only [angle,Good,Box.tight,Box.inside,mark,mid] at hu hv ⊢
  omega

theorem angle_has (n u v : ℤ) (p : Cell) (t : Unit p) (h : (hex n).has p) :
    (angle n u v).has p ↔ u ≤ p.x ∧ p.z < -v := by
  simp only [angle,Box.has,hex,Unit] at t h ⊢
  omega

theorem angle_area (hn : 2 ≤ n) (hu : mark n u) (hv : mark n v) :
    (angle n u v).area = phi n u v := by
  rw [area_formula _ (angle_good hn hu hv).1]
  simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,angle,phi]
  rcases le_total 0 u with p|p <;> rcases le_total 0 v with q|q <;>
    simp only [max_eq_left,max_eq_right,min_eq_left,min_eq_right,p,q] <;> ring

theorem angle_swap (n u v : ℤ) : (angle n u v).sig = (angle n v u).sig := by
  have e : angle n v u = (angle n u v).negate.mirror.spin := by
    ext <;> simp only [angle,Box.negate,Box.mirror,Box.spin] <;> omega
  rw [e,sig_spin,sig_mirror,sig_negate]

structure Pattern (n : ℤ) (a : Box) (u v : ℤ) : Prop where
  left : mark n u
  right : mark n v
  area : a.area = phi n u v
  shape : a.sig = (angle n u v).sig

theorem Pattern.swap (t : Pattern n a u v) : Pattern n a v u :=
  ⟨t.right,t.left,by rw [t.area,phi,phi]; ring,t.shape.trans (angle_swap n u v)⟩

theorem mark_neg (h : mark n u) : mark n (-u) := by unfold mark at *; omega

theorem Belt.primary (r : Belt n s a a c d e f) : Pattern n a a.xl (-a.zh) := by
  obtain ⟨p,q,t⟩ := r.env.pair r.ma r.pa r.pb
  have g := angle_good r.env.side p (mark_neg q)
  have eq := identify (r.env.good a r.ma) g (fun x u h => by
    rw [t x u h,angle_has _ _ _ _ u h,neg_neg])
  exact ⟨p,mark_neg q,(congrArg Box.area eq).trans
    (angle_area r.env.side p (mark_neg q)),congrArg Box.sig eq⟩

theorem Pattern.origin (g : Good n a) (t : Pattern n (rot a) u v) : Pattern n a u v :=
  ⟨t.left,t.right,(rotate.size _ g.1).symm.trans t.area,(rotate.shape a).symm.trans t.shape⟩

theorem Belt.next (r : Belt n s a b c c e f) : Pattern n c c.yl (-c.xh) := by
  have p := (r.step.step.primary.origin (r.step.env.good _ r.step.mb)).origin (r.env.good _ r.mc)
  simpa [rot,Box.spin,Box.negate] using p

theorem Belt.across (r : Belt n s a b c d d f) : Pattern n d d.zl (-d.xh) := by
  have p := ((r.step.step.step.primary.origin (r.step.step.env.good _ r.step.step.mb)).origin
    (r.step.env.good _ r.step.mc)).origin (r.env.good _ r.md)
  simpa [rot,Box.spin,Box.negate] using p.swap

theorem Belt.last (r : Belt n s a b c d e e) : Pattern n e e.zl (-e.yh) := by
  have p := (r.step.step.next.origin (r.step.env.good _ r.step.md)).origin (r.env.good _ r.me)
  simpa [rot,Box.spin,Box.negate] using p

theorem slope (p : mark n x) (q : mark n y) (h : x < u) :
    2*(n-y+min x 0) ≤ phi n x y - phi n u y := by
  have k : 0 < n-y+min x 0 := by simp only [mark,mid] at p q; omega
  have m : (min x 0)^2 - (min u 0)^2 ≤ -2*min x 0*(u-x) := by
    rcases le_total x 0 with r|r
    · rw [min_eq_left r]
      rcases le_total u 0 with t|t
      · rw [min_eq_left t]
        nlinarith [sq_nonneg (u-x)]
      rw [min_eq_right t]
      nlinarith [mul_nonpos_of_nonpos_of_nonneg r t]
    rw [min_eq_right r,min_eq_right (show 0 ≤ u by omega)]
    simp
  unfold phi
  nlinarith [mul_nonneg (show 0 ≤ u-x-1 by omega) k.le]

theorem phi_comm (n u v : ℤ) : phi n u v = phi n v u := by unfold phi; ring

theorem rise (p : mark n x) (q : mark n y) (r : mark n u) (h : x < u) (k : y < v) :
    n ≤ phi n x y - phi n u v := by
  have a := slope p q h
  have b := slope q r k
  rw [phi_comm n y u,phi_comm n v u] at b
  simp only [mark,mid] at p q r
  omega

theorem Near.compare (env : Near n s) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b)
    (p : Pattern n a u v) (q : Pattern n b x y) :
    ¬(u < x ∧ v < y) ∧ ¬(x < u ∧ y < v) ∧ ¬(u = x ∧ v = y) := by
  have d := env.close a ha b hb
  have e := env.close b hb a ha
  rw [p.area,q.area] at d e
  refine ⟨fun h => d.not_ge (rise p.left p.right q.left h.1 h.2),
    fun h => e.not_ge (rise q.left q.right p.left h.1 h.2),?_⟩
  rintro ⟨rfl,rfl⟩
  exact env.shape a ha b hb ne (p.shape.trans q.shape.symm)

theorem Near.axis (env : Near n s) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b)
    (p : Pattern n a u 0) (q : Pattern n b x 0) : False := by
  rcases lt_trichotomy u x with t|t|t
  · have d := env.close a ha b hb
    rw [p.area,q.area] at d
    have le := slope p.left p.right t
    have m := p.left
    simp only [mark,mid] at m
    omega
  · exact (env.compare ha hb ne p q).2.2 ⟨t,rfl⟩
  · have d := env.close b hb a ha
    rw [p.area,q.area] at d
    have le := slope q.left q.right t
    have m := q.left
    simp only [mark,mid] at m
    omega

end Hive.Quad
