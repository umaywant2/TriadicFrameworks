---
module: language-atlas
document: operator-invalid-cases
status: provisional
version: 0.1.0
canonical: false
---

# Language Atlas — Invalid Operator Cases

These cases define behaviors that operator validation should reject.

All scenarios are synthetic validation examples.

## `observe`

**Invalid:** An observation records that a signal "means danger" when the source only establishes that a signal occurred.

**Violation:** Meaning was introduced during observation.

---

## `identify`

**Invalid:** Selecting an acoustic signal as a CEU automatically labels it an intentional warning call.

**Violation:** Unit identification introduced communicative intent and semantic interpretation.

---

## `contextualize`

**Invalid:** An unknown recipient is silently assigned because a nearby individual was present.

**Violation:** Inferred context was represented as observed context.

---

## `profile`

**Invalid:** Unknown Being, Knowing, or Meaning values are populated merely so that all nine axes contain values.

**Violation:** The profile manufactured unsupported annotations.

---

## `interpret`

**Invalid:** A behavioral response following a signal is recorded as proof of the signal's semantic meaning.

**Violation:** Observed response was converted into established meaning without sufficient evidence.

---

## `compare`

**Invalid:** Two expressions with similar temporal structures are declared semantically equivalent.

**Violation:** Structural similarity was treated as semantic equivalence without declared supporting evidence.

---

## `revise`

**Invalid:** A revised interpretation overwrites the original observation or changes an inferred annotation to `observed` without new observational evidence.

**Violation:** Revision erased lineage or changed evidentiary status without support.

---

# Expected Validation Rule

For every operator:

1. Inputs must satisfy the operator's declared preconditions.
2. Outputs must retain relevant provenance.
3. Outputs must retain relevant uncertainty.
4. Newly introduced information must be identifiable.
5. Observation and interpretation must remain distinguishable.
6. Unknown values must not be fabricated merely to complete a structure.
7. Invalid transitions must fail validation rather than being silently normalized.
