import New.Main
import RiemannMasullo.Ch13_ZerosHecke.RationalExteriorZeros

/- The target is written in terms of the norm section, zero divisor, and
Mellin test. It is independent of the type inferred from the application
of the upstream theorem. This file requires a shared source build. -/

open NumberField RiemannMasullo
open scoped NNReal NumberField.AdeleRing

local notation "Cℚ" => IdeleClassGroup (𝓞 ℚ) ℚ

local notation "normModulation" =>
  (⟨ideleClassNorm ℚ, (isProperMap_ideleClassNorm ℚ).continuous⟩ : Cℚ →ₜ* ℝ≥0ˣ)

local notation "zeroOrder(" χ ", " s ")" =>
  MeromorphicOn.divisor (continuedCompletedHeckeL (F := ℚ) χ) Set.univ s

local notation "ExteriorIndex(" τ ", " α ")" =>
  { z : { χ : PontryaginDual Cℚ // ∀ t : ℝ≥0ˣ, χ (τ t) = 1 } × ℂ //
    0 < zeroOrder(z.1.val, z.2) ∧ α ≤ |z.2.re - 1 / 2| }

theorem atlas_exterior_zeros_of_compact_proof
    (τ : ℝ≥0ˣ →ₜ* Cℚ) (hτ : Function.RightInverse τ (ideleClassNorm ℚ))
    (φ : BruhatCompactSupport Cℚ)
    (hφ : ∀ g : (ideleClassNorm ℚ).ker, φ.val g = 0)
    {α : ℝ} (hα : 0 < α) :
    HasSum (fun z : ExteriorIndex(τ, α) =>
      ((zeroOrder(z.val.1.val, z.val.2) : ℤ) : ℂ) *
        modulatedFourierMellin normModulation Set.univ
          ⟨isProperMap_ideleClassNorm ℚ, ideleClassNorm_ne_one (F := ℚ)⟩
          (ideleClassTamagawaMeasure ℚ) φ.val
          (ideleClassNormTwist (F := ℚ) z.val.1.val (z.val.2 - 1 / 2))) 0 :=
  traceFormula_exteriorZeros_rat_of_dirichletGRH New.grh τ hτ φ hφ hα

#check atlas_exterior_zeros_of_compact_proof
#print axioms atlas_exterior_zeros_of_compact_proof
