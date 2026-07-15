/-!
Initial definitions for the Rule 30 time-shift separation problem.

This file intentionally does not contain, or claim, a proof of
`timeShiftSeparation`.
-/

namespace Rule30Proof

/-- A bi-infinite Boolean cellular-automaton configuration. -/
abbrev Config := Int → Bool

/-- Rule 30 in the algebraic form `left XOR (centre OR right)`. -/
def localRule (left centre right : Bool) : Bool :=
  left.xor (centre || right)

/-- The global Rule 30 map. -/
def step (x : Config) : Config := fun i =>
  localRule (x (i - 1)) (x i) (x (i + 1))

/-- Iterate the global map exactly `n` times. -/
def iterate : Nat → Config → Config
  | 0, x => x
  | n + 1, x => step (iterate n x)

/-- The centre cell at time `n`. -/
def centreTrace (x : Config) (n : Nat) : Bool :=
  iterate n x 0

/-- All one-cells lie in the integer interval `[-W,W]`. -/
def SupportedIn (x : Config) (W : Nat) : Prop :=
  ∀ i : Int, i < -(W : Int) ∨ (W : Int) < i → x i = false

/-- The configuration has finite support. -/
def FiniteSupport (x : Config) : Prop :=
  ∃ W : Nat, SupportedIn x W

/-- At least one cell is one. -/
def Nonzero (x : Config) : Prop :=
  ∃ i : Int, x i = true

/-- The conjectural statement attacked by the bounded computations. -/
def timeShiftSeparation : Prop :=
  ∀ x : Config, FiniteSupport x → Nonzero x →
    ∀ p : Nat, 1 ≤ p → ∃ s : Nat, centreTrace x s ≠ centreTrace x (s + p)

theorem localRule_false (centre right : Bool) :
    localRule false centre right = (centre || right) := by
  cases centre <;> cases right <;> decide

theorem localRule_true (centre right : Bool) :
    localRule true centre right = !(centre || right) := by
  cases centre <;> cases right <;> decide

theorem localRule_right_zero (left : Bool) :
    localRule left false false = left := by
  cases left <;> decide

theorem localRule_zero : localRule false false false = false := by
  decide

theorem iterate_zero (x : Config) : iterate 0 x = x := rfl

theorem iterate_succ (n : Nat) (x : Config) :
    iterate (n + 1) x = step (iterate n x) := rfl

theorem centreTrace_zero (x : Config) : centreTrace x 0 = x 0 := rfl

theorem step_congr {x y : Config} (h : ∀ i, x i = y i) : step x = step y := by
  funext i
  rw [show x (i - 1) = y (i - 1) from h (i - 1)]
  rw [show x i = y i from h i]
  rw [show x (i + 1) = y (i + 1) from h (i + 1)]

theorem iterate_congr {x y : Config} (h : ∀ i, x i = y i) :
    ∀ n, iterate n x = iterate n y := by
  intro n
  induction n with
  | zero => funext i; exact h i
  | succ n ih =>
      simp only [iterate]
      exact step_congr (fun i => congrFun ih i)

theorem centreTrace_congr {x y : Config} (h : ∀ i, x i = y i) (n : Nat) :
    centreTrace x n = centreTrace y n := by
  unfold centreTrace
  exact congrFun (iterate_congr h n) 0

theorem step_zero : step (fun _ => false) = (fun _ => false) := by
  funext i
  exact localRule_zero

theorem iterate_zero_config (n : Nat) :
    iterate n (fun _ => false) = (fun _ => false) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [iterate, ih]
      exact step_zero

theorem zero_has_finite_support : FiniteSupport (fun _ => false) := by
  refine ⟨0, ?_⟩
  intro i hi
  rfl

end Rule30Proof

