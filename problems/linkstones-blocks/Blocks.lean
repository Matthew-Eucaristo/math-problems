import Std

namespace LinkStones

-- own is the outgoing Boolean message. inside counts other contributors
-- of this block, outside counts other contributors from all other blocks.
theorem winning_opener (own inside outside : Nat)
    (bit : own ≤ 1) (recurrence : own = 1 ↔ outside = 0) :
    (inside + outside = 0 ↔ own = 1 ∧ inside + own = 1) := by omega

theorem marked_reply (own inside : Nat)
    (bit : own ≤ 1) (h : own + inside ≠ 1) :
    (inside > 0 ↔ own + inside ≥ 2) := by omega

-- Under a covering, the outgoing message is one exactly for private
-- incidences when each other block returns a reply iff it was selected.
theorem private_incidence (selected others replies : Nat)
    (bit : selected ≤ 1) (cover : 1 ≤ selected + others)
    (h : replies = 0 ↔ others = 0) :
    (replies = 0 ↔ selected = 1 ∧ selected + others = 1) := by omega

#print axioms winning_opener
#print axioms marked_reply
#print axioms private_incidence

end LinkStones
