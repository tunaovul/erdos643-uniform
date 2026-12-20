import Erdos643AllN.Main

/-! Run `lake env lean Check.lean`. The statement is written out here in full, with the
formal-conjectures definitions, and the axioms of the proof are printed. -/

theorem check : ∀ t : ℕ, 4 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t :=
  Erdos643AllN.main

#print axioms check
