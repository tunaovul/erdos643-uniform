# Lean 4 proof of the formula for every n

This folder proves, in Lean 4 with Mathlib, that for every $`t\ge4`$ and every $`n\ge2t+1`$ the largest
$`t`$-uniform family on $`n`$ labelled vertices in which all unions of disjoint pairs of members are
distinct has exactly

```math
\binom{n-1}{t-1}+\left\lfloor\frac{n-1}{t}\right\rfloor
```

members. Here $`t`$ is the uniformity that the rest of the repository calls $`k`$. Only the number is
proved. The uniqueness of the extremal families is not part of this proof.

## The statement

[Erdos643AllN/Statement.lean](Erdos643AllN/Statement.lean) states it with the definitions of
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures), imported unchanged at
commit `54914c8e4fcb429392af49d784274db329ae9feb`:

```lean
def statement : Prop :=
  ∀ t : ℕ, 4 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t
```

formal-conjectures has the same formula for all sufficiently large $`n`$, as
`erdos_643.variants.exact_t_ge_four` in `FormalConjectures/ErdosProblems/643.lean`.

## Building and checking

```bash
cd lean
lake exe cache get
lake build
lake env lean Check.lean
```

The last command restates the formula in full and prints the axioms of its proof:

```
'check' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The proof uses no `sorry`, no new axioms and no `native_decide`. Finite cases are settled by
certificates that the Lean kernel checks.

## Files

- `Erdos643AllN/Statement.lean`: the statement.
- `Erdos643AllN/Main.lean`: `Erdos643AllN.main : statement`.
- `Erdos643AllN/Bridge.lean`: `erdos643_all_n`, the link from the combinatorial core to the
  formal-conjectures definitions.
- The other 435 files in `Erdos643AllN/` are the proof, written by GPT-6.3 Astra. They follow
  [PROOF.md](../PROOF.md), [EXTENSION.md](../EXTENSION.md) and [EXTENSION_K4.md](../EXTENSION_K4.md),
  with weighted column estimates in place of a random-partition argument. Each starts with
  `set_option autoImplicit true` because it was first compiled with Lean's default options. The
  option only lets free variable names bind as implicit arguments and does not change what is proved.

Toolchain: Lean `v4.33.1` (see `lean-toolchain`). Building from scratch takes a while because of the
number of files. `lake exe cache get` fetches Mathlib's compiled files first.
