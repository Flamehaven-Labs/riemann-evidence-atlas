import Init.Data.Rat.Lemmas

namespace E2ASLocalFactorizationObstruction

theorem second_jet_mellin_factor :
    ((-5 / 2 : Rat) * (-5 / 2) - 1 / 4) = 6 := by
  decide +kernel

theorem no_factorization_of_nonzero_jet {X E K : Type} [OfNat K 0]
    (jet : X → K) (A : X → X) (T : E → X)
    (vanishing : ∀ e, jet (T e) = 0) (x : X) (witness : jet (A x) ≠ 0) :
    ¬ ∃ A₀ : X → E, A = T ∘ A₀ := by
  intro factorization
  cases factorization with
  | intro A₀ equality =>
    apply witness
    rw [equality]
    exact vanishing (A₀ x)

#print axioms second_jet_mellin_factor
#print axioms no_factorization_of_nonzero_jet

end E2ASLocalFactorizationObstruction
