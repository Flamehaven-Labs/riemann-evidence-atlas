import RiemannMasullo.Ch12_TraceGeometric.Sec4_Isolated

/- The weight measure and the analytic Paley–Wiener evaluation hypotheses
   are inputs. The conclusion concerns only the fixed local compression. -/

open Filter MeasureTheory RiemannMasullo
open scoped ENNReal InnerProductSpace Topology

namespace Atlas

local notation "Ray" => Set.Ioi (0 : ℝ)

local instance : LocallyCompactSpace Ray :=
  isOpen_Ioi.locallyCompactSpace

variable {μ : Measure Ray} [IsFiniteMeasureOnCompacts μ] [Measure.InnerRegular μ]

local notation "H" => Lp ℂ 2 μ

theorem realProjectedCutoffKernel
    (V : Submodule ℂ H) [CompleteSpace V]
    (e : Ray → V) (he : Continuous e) (bound : ℝ) (hbound : ∀ r, ‖e r‖ ≤ bound)
    (hrep : ∀ f : V, (fun r ↦ ⟪e r, f⟫_ℂ) =ᵐ[μ] ((f : H) : Ray → ℂ))
    (c : Ray → ℝ) (hc : Continuous c) (hc₂ : MemLp c 2 μ)
    (M : H →L[ℂ] H) (hM : ∀ f : H, ∀ᵐ r ∂μ, M f r = c r ^ 2 • f r)
    (D : H →L[ℂ] H) (hD : ∀ f ∈ V, D f ∈ V) :
    let j := V.subtypeL
    let q := V.orthogonalProjectionOnto
    let p := j.comp q
    let d := (D.comp j).codRestrict V (fun f ↦ hD f f.property)
    let T := p.comp (M.comp (D.comp p))
    let K (r : Ray × Ray) := ∫ z,
      (c z ^ 2 : ℝ) • (⟪e r.1, e z⟫_ℂ * ⟪e z, d (e r.2)⟫_ℂ) ∂μ
    ∃ hT : IsNuclearOperator T,
      Continuous K ∧ Integrable (fun r ↦ K (r, r)) μ ∧
        hilbertTrace ⟨T, hT⟩ = ∫ r, K (r, r) ∂μ := by
  intro j q p d T K
  have hT_eq : j.comp ((q.comp (M.comp (j.comp d))).comp q) = T := by
    apply ContinuousLinearMap.ext
    intro f
    rfl
  obtain ⟨hT', _, hK, _, hdiag, htrace, _⟩ :=
    Isolated.sLocalTrace_projectedCutoffKernel V e he bound hbound hrep
      c hc hc₂ M hM d
  have hT : IsNuclearOperator T := hT_eq ▸ hT'
  refine ⟨hT, hK, hdiag, ?_⟩
  have hT_subtype :
      (⟨j.comp ((q.comp (M.comp (j.comp d))).comp q), hT'⟩ :
        nuclearEndomorphisms H) = ⟨T, hT⟩ :=
    Subtype.ext hT_eq
  rw [← hT_subtype]
  exact htrace

#print axioms RiemannMasullo.Isolated.sLocalTrace_projectedCutoffKernel
#print axioms realProjectedCutoffKernel

end Atlas
