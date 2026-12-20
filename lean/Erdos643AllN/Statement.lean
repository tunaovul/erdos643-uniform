import FormalConjectures.ErdosProblems.«643»

/-!
# The statement: the exact Füredi formula for every n (Erdős #643)

For every `t ≥ 4` and every `n ≥ 2t + 1`, the largest `t`-uniform family on `n` labelled vertices
with no two distinct disjoint pairs of edges having the same union has exactly
`C(n − 1, t − 1) + ⌊(n − 1)/t⌋` edges. formal-conjectures states this only for all sufficiently
large `n` (`erdos_643.variants.exact_t_ge_four`). Here it is for every `n ≥ 2t + 1`.

`Hypergraph.extremalNumber` and `Finset.HasRepeatedDisjointUnion` are imported from
formal-conjectures unchanged (`FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean` at
commit `54914c8e4fcb429392af49d784274db329ae9feb`). The right side has the shape of
`erdos_643.variants.exact_t_ge_four` in `FormalConjectures/ErdosProblems/643.lean`.

Edge cases: `n ≤ 2t` is excluded (the formula is not claimed there). `t ≤ 3` is excluded (for
`t = 3` the formula fails for infinitely many `n`). Natural subtraction is harmless since `n ≥ 9`
and `t ≥ 4`. Only the number is stated, not the classification of the extremal families.
-/

namespace Erdos643AllN

def statement : Prop :=
  ∀ t : ℕ, 4 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t

end Erdos643AllN
