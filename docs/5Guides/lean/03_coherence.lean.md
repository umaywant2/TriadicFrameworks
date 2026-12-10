<img width="1024" height="682" alt="5Guides_lean_03_coherence lean_" src="https://github.com/user-attachments/assets/4f3b1d16-9aa3-4db4-9ec9-73ae5d55f2e4" />

```lean
/-
AACCC Lean Lab 3: Coherence
Question: Does the claim follow from the definitions and hypotheses?
-/

namespace AACCC.Coherence

/-- The transformation used in this guide. -/
def double (n : Nat) : Nat := n + n

/--
This claim is coherent: after using `h`, both sides reduce to the same
expression supported by the definition of `double`.
-/
theorem supported_claim
    (a b : Nat)
    (h : a = b) :
    double a = b + b := by
  rw [h]
  rfl

/--
A tempting but unsupported target would be:

  double a = b + b + 1

The extra `+ 1` is not supplied by the definition or by `h`, so that
statement is intentionally not asserted as a theorem in this file.
-/

theorem no_unstated_extra
    (a b : Nat)
    (h : a = b) :
    double a = b + b := by
  simpa [double] using congrArg (fun n : Nat => n + n) h

end AACCC.Coherence
```
