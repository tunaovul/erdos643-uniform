import Erdos643AllN.Ge4
import FormalConjecturesForMathlib.Combinatorics.Hypergraph.Finite

-- Astra compiled these files with Lean's default options (auto-bound implicits on).
set_option autoImplicit true
set_option relaxedAutoImplicit true

/-! The bridge to the finite extremal number in the locked statement. -/
open Finset
namespace Furedi
variable {V : Type*} [DecidableEq V] {X : Finset V} {F : Finset (Finset V)} {k n : ℕ}

theorem no_repeat_iff (hk : 0 < k) (hu : F ⊆ X.powersetCard k) :
    ¬ F.HasRepeatedDisjointUnion ↔ Admissible F := by
  constructor
  · intro h A B C D ha hb hc hd hab hcd e
    by_contra! ne
    have disj_ne : ∀ ⦃P Q⦄, P ∈ F → Disjoint P Q → P ≠ Q := by
      intro P Q hp hpq he
      subst Q
      obtain ⟨i,hi⟩ := card_pos.mp (hk.trans_eq (mem_powersetCard.mp (hu hp)).2.symm)
      exact disjoint_left.mp hpq hi hi
    have hbc : B ≠ C := by
      rintro rfl
      exact ne.2 (partner_eq hab.symm hcd (by rw [union_comm B, e]))
    have hbd : B ≠ D := by
      rintro rfl
      exact ne.1 (partner_eq hab.symm hcd.symm (by rwa [union_comm B, union_comm B C]))
    exact h ⟨A,ha,B,hb,C,hc,D,hd,hab,hcd,e,disj_ne ha hab,disj_ne hc hcd,ne.1,ne.2,hbc,hbd⟩
  · rintro hf ⟨A,ha,B,hb,C,hc,D,hd,hab,hcd,e,_,_,nac,nad,_⟩
    exact (hf ha hb hc hd hab hcd e).elim nac nad

private lemma extremal_lower {P : Finset (Finset (Fin n)) → Prop}
    {H : Finset (Finset (Fin n))} (hu : H ⊆ univ.powersetCard k) (hp : P H) :
    H.card ≤ Hypergraph.extremalNumber n k P := by
  classical
  unfold Hypergraph.extremalNumber
  exact le_sup (f := card) (mem_filter.mpr ⟨mem_powerset.mpr hu,hp⟩)

private lemma extremal_upper {P : Finset (Finset (Fin n)) → Prop}
    (h : ∀ H ⊆ (univ : Finset (Fin n)).powersetCard k, P H → H.card ≤ bound n k) :
    Hypergraph.extremalNumber n k P ≤ bound n k := by
  classical
  unfold Hypergraph.extremalNumber
  exact Finset.sup_le fun H hh => h H (mem_powerset.mp (mem_filter.mp hh).1) (mem_filter.mp hh).2

lemma lower_witness {F : Finset (Finset (Fin n))} (hk : 0 < k) (hu : F ⊆ (univ : Finset (Fin n)).powersetCard k)
    (hf : Admissible F) :
    F.card ≤ Hypergraph.extremalNumber n k (fun H ↦ ¬ H.HasRepeatedDisjointUnion) := by
  exact extremal_lower hu ((no_repeat_iff hk hu).mpr hf)

theorem extremal_lower_one (hk : 0 < k) (hn : 0 < n) :
    bound n k ≤ Hypergraph.extremalNumber n k (fun H ↦ ¬ H.HasRepeatedDisjointUnion) := by
  have c : (univ : Finset (Fin n)).card = n := by simp
  obtain ⟨F,hu,hf,hc⟩ := lower (univ : Finset (Fin n)) hk (by rwa [c])
  rw [c] at hc
  exact hc.symm.le.trans (lower_witness hk hu hf)

theorem extremal_lower_two (hk : 2 ≤ k) (hn : 2*k+1 ≤ n) (hd : k ∣ n) :
    bound n k ≤ Hypergraph.extremalNumber n k (fun H ↦ ¬ H.HasRepeatedDisjointUnion) := by
  have c : (univ : Finset (Fin n)).card = n := by simp
  obtain ⟨x,_,H,Y,a,hu,hf,hc⟩ := lower_typeTwo (univ : Finset (Fin n)) hk
    (by rwa [c]) (by rwa [c])
  rw [c] at hc
  exact hc.symm.le.trans (lower_witness (by omega) hu hf)

theorem extremal_formula (hk : 2 ≤ k) (hn : 2*k+1 ≤ n)
    (h : Upper (univ : Finset (Fin n)) k) :
    Hypergraph.extremalNumber n k (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n-1).choose (k-1) + (n-1)/k := by
  apply le_antisymm
  · apply extremal_upper
    intro F hu ha
    simpa only [bound,card_univ,Fintype.card_fin] using
      h F hu ((no_repeat_iff (by omega) hu).mp ha)
  · by_cases hd : k ∣ n
    · exact extremal_lower_two hk hn hd
    · exact extremal_lower_one (by omega) (by omega)

end Furedi

theorem erdos643_ge_32 : ∀ t : ℕ, 32 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_32 ht (by simpa using hn))

#print axioms erdos643_ge_32

theorem erdos643_ge_10 : ∀ t : ℕ, 10 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_10 ht (by simpa using hn))

#print axioms erdos643_ge_10

theorem erdos643_ge_9 : ∀ t : ℕ, 9 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_9 ht (by simpa using hn))

#print axioms erdos643_ge_9

theorem erdos643_ge_8 : ∀ t : ℕ, 8 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_8 ht (by simpa using hn))

#print axioms erdos643_ge_8

theorem erdos643_ge_7 : ∀ t : ℕ, 7 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_7 ht (by simpa using hn))

#print axioms erdos643_ge_7

theorem erdos643_ge_6 : ∀ t : ℕ, 6 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_6 ht (by simpa using hn))

#print axioms erdos643_ge_6

theorem erdos643_ge_5 : ∀ t : ℕ, 5 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_5 ht (by simpa using hn))

#print axioms erdos643_ge_5

theorem erdos643_all_n : ∀ t : ℕ, 4 ≤ t → ∀ n : ℕ, 2 * t + 1 ≤ n →
    Hypergraph.extremalNumber n t (fun H ↦ ¬ H.HasRepeatedDisjointUnion) =
      (n - 1).choose (t - 1) + (n - 1) / t := by
  intro t ht n hn
  exact Furedi.extremal_formula (by omega) hn
    (Furedi.upper_ge_4 ht (by simpa using hn))

#print axioms erdos643_all_n
