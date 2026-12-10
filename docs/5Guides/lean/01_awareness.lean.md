<img width="1024" height="682" alt="5Guides_lean_01_awareness lean_" src="https://github.com/user-attachments/assets/a1801b0d-91a3-4fd8-91f9-1f68e6e4766f" />

```text
/-
AACCC Lean Lab 1: Awareness
Question: What is actually given, and what must be proved?
-/

namespace AACCC.Awareness

/-- `double n` records the transformation we will inspect across the lab. -/
def double (n : Nat) : Nat := n + n

/--
Awareness exercise:
- Input: `n : Nat`
- Goal: `double n = n + n`
- No extra hypothesis is available or needed.
-/
theorem double_observed (n : Nat) : double n = n + n := by
  rfl

/-- A concrete check that exposes the computed value. -/
example : double 4 = 8 := by
  decide

end AACCC.Awareness
```
