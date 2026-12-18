module

public import Mathlib

-- SPDX-License-Identifier: Apache-2.0
-- Original statement copyright The Formal Conjectures Authors.
-- Adapted for this project by requiring a finite index type and spelling out
-- the cover conditions directly. See NOTICE for the original source.

/-!
# A disk cover for polynomial lemniscates

This is the finite form of Erdős problem 509. The centers and radii are
indexed by a finite type. Summability and the bound use the same real
series as the catalogued statement. No connectedness assumption is made.
-/

public section

/-- Erdős problem 509. For a complex polynomial of positive degree with
leading coefficient one, the whole closed unit sublevel admits a finite
cover by closed disks with positive radii whose sum is at most two. -/
theorem Erdos509.disk_cover :
    ∀ f : Polynomial ℂ, f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type) (c : ι → ℂ) (r : ι → ℝ), Finite ι ∧ (∀ i, 0 < r i) ∧
      {z : ℂ | ‖f.eval z‖ ≤ 1} ⊆ ⋃ i, Metric.closedBall (c i) (r i) ∧
      Summable r ∧ (∑' i, r i) ≤ 2 := by
  sorry
