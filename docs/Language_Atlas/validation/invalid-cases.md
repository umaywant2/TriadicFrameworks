---
module: language-atlas
document: operator-invalid-cases
status: provisional
version: 0.1.0
canonical: false
---

# Language Atlas — Invalid Operator Cases

> **Status:** Provisional negative-validation cases.

This document defines behaviors that the Language Atlas validation system should reject or flag for review.

All scenarios are **synthetic validation cases**.

They are not claims about real human language, animal communication, programming languages, experiments, or observed behavior.

The cases serve two purposes:

1. identify structures that automated validation should reject where possible;
2. identify evidentiary or semantic violations that require grammar, evidence, domain, or canon review.

A structurally valid JSON artifact may still be analytically invalid.

---

# 1. Validation Classes

Invalid cases are classified by the layer expected to detect them.

## Schema

The artifact violates a machine-readable structural contract.

Examples:

- required field missing;
- invalid evidentiary-state value;
- unresolved property represented with an illegal value;
- malformed identifier;
- prohibited additional property.

## Grammar

The artifact violates the declared Language Atlas grammar.

Examples:

- Interpretation represented as Observation;
- CEU identification treated as proof of Meaning;
- derived value represented as direct Observation.

## Evidence

The artifact contains a claim that exceeds its supporting evidence.

Examples:

- temporal sequence presented as causation;
- behavioral response presented as semantic proof;
- communicative intent inferred without relevant evidence.

## Domain

The artifact applies the general grammar inappropriately within a particular domain.

Examples:

- requiring animal signals to translate into human sentences;
- treating formal code execution as evidence of programmer intention.

## Canon

The artifact conflicts with broader TriadicFrameworks terminology, invariants, or validated module relationships.

Not every invalid case can or should be detected by JSON Schema.

---

# 2. `observe`

Expected transition:

`Source --observe→ Observation`

## Invalid Case O-1 — Meaning introduced during Observation

**Input condition:**

The Source establishes only that an acoustic event occurred.

**Invalid output:**

`The animal produced a warning call meaning danger.`

**Violation:**

Meaning was introduced during Observation without supporting interpretive evidence.

**Expected detection:**

Grammar / Evidence

**Required boundary:**

`Observation ≠ Meaning`

---

## Invalid Case O-2 — Communicative intent introduced during Observation

**Invalid output:**

`The animal intentionally warned the nearby individual.`

when the Source establishes only an acoustic event and subsequent behavior.

**Violation:**

Communicative intent was introduced without evidence establishing intention.

**Expected detection:**

Grammar / Evidence

---

## Invalid Case O-3 — Interpretation embedded in Observation

**Invalid structure:**

An Observation contains a field representing semantic Interpretation as though it were part of the observed evidence.

**Violation:**

The `observe` operator has crossed into the responsibility of `interpret`.

**Expected detection:**

Schema where structurally prohibited; otherwise Grammar

---

## Invalid Case O-4 — Source provenance omitted

**Invalid structure:**

An Observation contains no traceable Source identifier.

**Violation:**

The Observation cannot be traced toward its provenance.

**Expected detection:**

Schema

---

## Invalid Case O-5 — Transformation hidden

**Scenario:**

A transcription is treated as though it were the original acoustic event.

**Violation:**

Known transformation from expression to representation has been concealed.

**Expected detection:**

Grammar / Evidence

---

# 3. `identify`

Expected transition:

`Observation --identify→ CEU`

## Invalid Case I-1 — Identification establishes Meaning

**Invalid output:**

A bounded acoustic event is identified as:

`meaning = "danger"`

without independent semantic evidence.

**Violation:**

Selecting an analytical unit has been treated as semantic interpretation.

**Expected detection:**

Grammar / Evidence

**Required boundary:**

`CEU ≠ Proven Meaning`

---

## Invalid Case I-2 — Identification establishes communicative intent

**Invalid output:**

`communicative_intent = true`

solely because an event was selected as a CEU.

**Violation:**

CEU qualification is methodological and does not establish intention.

**Expected detection:**

Grammar / Evidence

**Required boundary:**

`CEU ≠ Proven Communication`

---

## Invalid Case I-3 — CEU lacks supporting Observation

**Invalid structure:**

A CEU is created without any `source_observations`.

**Violation:**

The analytical unit is detached from the evidence from which it was identified.

**Expected detection:**

Schema

---

## Invalid Case I-4 — Representation treated as original expression

**Scenario:**

A textual description of an acoustic event is recorded as though the text were the original acoustic expression.

**Violation:**

Expression and Representation have been collapsed.

**Expected detection:**

Grammar / Evidence

**Required boundary:**

`Expression ≠ Representation`

---

## Invalid Case I-5 — Unstable CEU identity

**Scenario:**

The same CEU receives unrelated identifiers merely because its Interpretation changes.

**Violation:**

Analytical revision has destroyed continuity of CEU identity.

**Expected detection:**

Grammar / Review

---

# 4. `contextualize`

Expected transition:

`Observation + CEU --contextualize→ Context Envelope`

## Invalid Case C-1 — Inferred recipient represented as observed

**Scenario:**

A nearby individual is present when a signal occurs.

**Invalid output:**

The nearby individual is recorded as the observed intended recipient.

**Violation:**

Presence has been converted into recipient status without evidence.

**Expected detection:**

Evidence / Grammar

---

## Invalid Case C-2 — Inferred context placed under observed context

**Invalid output:**

A statement derived through hypothesis appears in `observed_context`.

**Violation:**

Inferred context has been promoted to observed context.

**Expected detection:**

Grammar / Evidence

---

## Invalid Case C-3 — Unknown context fabricated

**Scenario:**

Species is unknown.

**Invalid output:**

A species is supplied merely to complete the Context Envelope.

**Violation:**

Unknown information has been manufactured.

**Expected detection:**

Evidence / Domain

---

## Invalid Case C-4 — Context detached from CEU or Observation

**Invalid structure:**

The Context Envelope does not identify the Observation or CEU to which it applies.

**Violation:**

Context scope cannot be traced.

**Expected detection:**

Schema

---

## Invalid Case C-5 — Unknown encoded as a literal value

**Invalid pattern:**

`"value": "unknown"`

together with:

`"status": "unknown"`

where the schema requires a null value for an epistemically unknown property.

**Violation:**

Knowledge state has been encoded as though it were the property value.

**Expected detection:**

Schema

**Expected valid pattern:**

`value = null`

`status = unknown`

---

# 5. `profile`

Expected transition:

`CEU + Context Envelope + Evidence --profile→ Structural Profile`

## Invalid Case P-1 — Forced nine-axis completion

**Scenario:**

Meaning, Knowing, Noise, and Resonance have not been evaluated.

**Invalid behavior:**

Values are invented merely so all nine axes appear substantive.

**Violation:**

Profile completeness has been prioritized over evidentiary integrity.

**Expected detection:**

Grammar / Evidence

**Required principle:**

`Incomplete but explicit > complete but fabricated`

---

## Invalid Case P-2 — Derived value presented as observed

**Invalid output:**

A calculated interaction result has:

`status = observed`

**Violation:**

Derived information has been presented as direct observation.

**Expected detection:**

Grammar / Evidence

---

## Invalid Case P-3 — Numerical score without scale

**Invalid output:**

`Meaning = 0.82`

with no scale or method.

**Violation:**

A number has been presented without an operational definition.

**Expected detection:**

Schema where the value is numerical; otherwise Rubric Review

**Required principle:**

`No score without a defined scale.`

---

## Invalid Case P-4 — Unknown represented as zero

**Invalid output:**

`Meaning = 0`

when Meaning was not established.

**Violation:**

Unknown has been silently converted into a quantitative value.

**Expected detection:**

Grammar / Rubric Review

**Required boundary:**

`Unknown ≠ Zero`

---

## Invalid Case P-5 — Meaning inferred from response alone

**Scenario:**

An acoustic event is followed by an orientation change.

**Invalid profile:**

`Meaning = warning`

**Violation:**

Observed response has been converted directly into semantic Meaning.

**Expected detection:**

Evidence / Domain

---

## Invalid Case P-6 — Resonance without declared relationship

**Invalid output:**

`Resonance = high`

with no indication of what relationship is being evaluated.

**Violation:**

Resonance has become an undefined quality measure.

**Expected detection:**

Schema for substantive Resonance annotations

---

## Invalid Case P-7 — Resonance used as Meaning

**Invalid behavior:**

A repeated behavioral response is treated as proof that the signal's meaning has been understood.

**Violation:**

A candidate Resonance relationship has been silently converted into semantic proof.

**Expected detection:**

Grammar / Evidence / Domain

---

# 6. `interpret`

Expected transition:

`Observation + CEU + Context Envelope + Profile --interpret→ Interpretation`

## Invalid Case T-1 — Interpretation represented as Observation

**Invalid output:**

An interpretive claim has:

`status = observed`

solely because the `interpret` operator produced it.

**Violation:**

Interpretation has been promoted to Observation.

**Expected detection:**

Schema for epistemic Meaning/intent claims; Grammar elsewhere

**Required boundary:**

`Interpretation ≠ Observation`

---

## Invalid Case T-2 — Behavioral response proves Meaning

**Invalid claim:**

`The signal means danger because another individual changed orientation after hearing it.`

when no additional evidence is available.

**Violation:**

Observed response has been converted into established semantic Meaning.

**Expected detection:**

Evidence / Domain

---

## Invalid Case T-3 — Communicative intent assumed

**Invalid claim:**

`The signal was intentionally directed at the nearby individual.`

when the evidence establishes only temporal proximity.

**Violation:**

Intent exceeds the available evidence.

**Expected detection:**

Evidence

---

## Invalid Case T-4 — Supporting Observation omitted

**Invalid structure:**

An Interpretation contains no supporting Observation reference.

**Violation:**

The analytical claim cannot be traced toward evidence.

**Expected detection:**

Schema

---

## Invalid Case T-5 — Context omitted

**Invalid structure:**

An Interpretation is made without identifying the Context Envelope under which it applies.

**Violation:**

The Interpretation has been detached from its analytical scope.

**Expected detection:**

Schema

---

## Invalid Case T-6 — Alternative explanation suppressed

**Scenario:**

Available evidence supports multiple plausible explanations.

**Invalid behavior:**

One explanation is presented as settled without identifying the unresolved alternatives or evidentiary limitations.

**Violation:**

Uncertainty has been suppressed.

**Expected detection:**

Evidence / Domain Review

---

# 7. `compare`

Expected transition:

`Compatible Artifacts + Alignment Criteria --compare→ Comparison`

## Invalid Case M-1 — No alignment criteria

**Invalid structure:**

Two CEUs are compared without declared alignment criteria.

**Violation:**

The basis of comparison is undefined.

**Expected detection:**

Schema

**Required principle:**

`No comparison without declared alignment criteria.`

---

## Invalid Case M-2 — Structural similarity establishes semantic equivalence

**Scenario:**

Two CEUs share acoustic modality.

**Invalid conclusion:**

`semantic_equivalence = established`

based only on shared modality.

**Violation:**

Structural similarity has been converted into semantic equivalence.

**Expected detection:**

Evidence / Grammar

**Required boundary:**

`Structural Similarity ≠ Semantic Equivalence`

---

## Invalid Case M-3 — Structural difference establishes semantic difference

**Scenario:**

Two CEUs have different temporal patterns.

**Invalid conclusion:**

Their meanings must therefore differ.

**Violation:**

Structural difference has been converted into semantic difference without evidence.

**Expected detection:**

Evidence / Grammar

---

## Invalid Case M-4 — Missing values fabricated for symmetry

**Scenario:**

One compared CEU has no Meaning annotation.

**Invalid behavior:**

A Meaning value is assigned so both sides of the comparison contain matching fields.

**Violation:**

Comparison has manufactured missing information.

**Expected detection:**

Grammar / Evidence

---

## Invalid Case M-5 — Non-comparable properties forced into alignment

**Scenario:**

Properties are based on incompatible definitions or contexts.

**Invalid behavior:**

The properties are treated as directly comparable without documenting the incompatibility.

**Violation:**

Declared structural similarity is unsupported by alignment.

**Expected detection:**

Evidence / Domain Review

---

## Invalid Case M-6 — Compared artifacts omitted

**Invalid structure:**

A Comparison states similarities and differences but does not identify what artifacts were compared.

**Violation:**

The comparison lacks traceability.

**Expected detection:**

Schema

---

# 8. `revise`

Expected transition:

`Existing Analytical Artifact + Evidence --revise→ Revised Artifact + Lineage`

## Invalid Case R-1 — Previous state erased

**Invalid behavior:**

A revised Interpretation replaces the previous Interpretation with no retained lineage.

**Violation:**

Revision has become destructive editing.

**Expected detection:**

Schema / Grammar

**Required boundary:**

`Revision ≠ Erasure`

---

## Invalid Case R-2 — Reason for change omitted

**Invalid structure:**

A revised artifact contains a new value but no reason for the change.

**Violation:**

The analytical transition cannot be evaluated.

**Expected detection:**

Schema

---

## Invalid Case R-3 — Revision evidence omitted

**Invalid structure:**

A Revision changes an analytical result without identifying supporting evidence.

**Violation:**

The change lacks evidentiary traceability.

**Expected detection:**

Schema

---

## Invalid Case R-4 — Inference silently promoted to Observation

**Scenario:**

An annotation changes from:

`status = inferred`

to:

`status = observed`

without new observational evidence.

**Violation:**

Evidentiary status has been strengthened without support.

**Expected detection:**

Schema requires evidence for promotion to observed; Evidence Review determines adequacy.

**Required principle:**

`No inference silently promoted to observation.`

---

## Invalid Case R-5 — Original Observation rewritten

**Invalid behavior:**

New evidence causes the historical Observation record to be rewritten so that it appears the later information had originally been observed.

**Violation:**

Revision has altered historical evidence rather than revising analysis.

**Expected detection:**

Grammar / Provenance Review

---

## Invalid Case R-6 — Uncertainty silently removed

**Scenario:**

Previous state contains unresolved uncertainty.

**Invalid revised state:**

The uncertainty disappears without new evidence or stated rationale.

**Violation:**

Revision has increased apparent certainty without an identifiable basis.

**Expected detection:**

Evidence / Grammar Review

---

# 9. Cross-Operator Invalid Cases

Some violations occur across operator boundaries rather than inside one operator.

## X-1 — Provenance chain broken

Desired chain:

`Interpretation → Profile → Context → CEU → Observation → Source`

**Invalid behavior:**

A downstream artifact cannot be traced toward its supporting evidence and does not explicitly disclose the break.

**Expected detection:**

Grammar / Provenance Review

---

## X-2 — Uncertainty disappears through processing

**Invalid sequence:**

`uncertain Observation → certain Profile → certain Interpretation`

with no new evidence explaining the change.

**Violation:**

Analytical processing has been mistaken for evidence.

**Expected detection:**

Grammar / Evidence Review

---

## X-3 — Representation replaces Source Expression

**Invalid behavior:**

A transcription, translation, recording, or symbolic encoding is treated as identical to the source Expression.

**Violation:**

Transformation history has been erased.

**Expected detection:**

Grammar / Domain Review

---

## X-4 — Schema pass treated as truth

**Invalid conclusion:**

`The JSON validates, therefore the interpretation is scientifically correct.`

**Violation:**

Structural validation has been mistaken for evidentiary or scientific validation.

**Expected detection:**

Validation Review

**Required boundaries:**

`Schema Conformance ≠ Evidentiary Adequacy`

`Structural Validation ≠ Scientific Validation`

---

# 10. Animal Communication Invalid Cases

## A-1 — Forced human translation

**Invalid behavior:**

An animal vocalization must be translated into a human sentence before it can be represented.

**Violation:**

The grammar has collapsed animal communication into human lexical structure.

**Required boundary:**

`Observed Signal ≠ Human Translation`

---

## A-2 — Anthropomorphic Interpretation recorded as Observation

**Invalid output:**

`The animal was angry and told the other animal to leave.`

when the observation establishes only posture, vocalization, movement, or response.

**Violation:**

Human interpretation has been represented as direct Observation.

**Expected detection:**

Evidence / Domain Review

---

## A-3 — Human experience projected onto animal experience

**Invalid conclusion:**

A human interpretation is represented as though it describes the animal's subjective experience.

**Violation:**

The framework exceeds its observational evidence.

**Required boundary:**

`Human Interpretation ≠ Animal Experience`

---

## A-4 — Conditioning ignored

**Scenario:**

A response may be influenced by training or conditioning.

**Invalid conclusion:**

The response is treated as direct evidence of natural semantic Meaning without considering the known conditioning context.

**Violation:**

Relevant Context has been discarded.

**Expected detection:**

Domain / Evidence Review

---

# 11. Human-Language Invalid Cases

## H-1 — Translation treated as source identity

**Invalid behavior:**

A translated sentence is represented as identical to the source Expression.

**Required boundary:**

`Source Expression ≠ Translation`

---

## H-2 — Transcription treated as source identity

**Invalid behavior:**

Written transcription is represented as though it contains every property of the spoken or signed source.

**Required boundary:**

`Source Expression ≠ Transcription`

---

## H-3 — Conventional Meaning proves pragmatic intent

**Scenario:**

A declarative sentence has a conventional propositional interpretation.

**Invalid conclusion:**

The speaker's unique intended speech act is considered established solely from the sentence form.

**Violation:**

Conventional semantics has been converted into proven pragmatic intent.

**Expected detection:**

Evidence / Linguistic Review

---

# 12. Programming and Symbolic-System Invalid Cases

## PGM-1 — Execution behavior establishes programmer intent

**Invalid conclusion:**

A program performs an operation, therefore the programmer's human intention is known.

**Required boundary:**

`Execution Behavior ≠ Human Intent`

---

## PGM-2 — Surface syntax guarantees identical semantics

**Scenario:**

Two programming languages use visually similar syntax.

**Invalid conclusion:**

The expressions must have identical formal semantics.

**Violation:**

Representation has been substituted for declared formal semantics.

---

## PGM-3 — Information structure implies machine consciousness

**Invalid conclusion:**

A system participates in a Knowing annotation, therefore the machine possesses subjective awareness or belief.

**Violation:**

The Language Atlas Knowing axis has been expanded beyond its defined evidentiary scope.

---

# 13. Derived Interaction Invalid Cases

## D-1 — 27 cells described as 27 observed dimensions

**Invalid claim:**

The existence of:

`3 × 3 × 3 = 27`

possible interaction cells proves a 27-dimensional observed language space.

**Violation:**

Derived combinatorial structure has been represented as independent observation.

**Required boundary:**

`27 Interaction Cells ≠ 27 Observed Dimensions`

---

## D-2 — Interaction operation invented ad hoc

**Invalid behavior:**

Primary axis values are multiplied, averaged, or otherwise combined without a declared and justified interaction operation.

**Violation:**

The derived layer has manufactured semantics.

**Expected detection:**

Grammar / Rubric Review

---

## D-3 — Derived uncertainty discarded

**Invalid behavior:**

An interaction cell derived from uncertain primary annotations is presented as certain without justification.

**Violation:**

Relevant source uncertainty has been erased during derivation.

---

# 14. Validator Invalid Behavior

The validator itself is part of the validation surface.

A validator should not silently:

- invent missing values;
- assign Meaning;
- infer communicative intent;
- change evidentiary state;
- discard uncertainty;
- create comparison criteria;
- rewrite provenance;
- promote inferred Context to observed Context;
- replace invalid input with repaired input without reporting the failure.

## V-1 — Silent repair

**Invalid behavior:**

An invalid artifact is modified automatically and reported only as valid.

**Violation:**

The original validation failure has been hidden.

A repair may be proposed separately.

The original failure should remain visible.

---

# 15. Expected Validation Rule

Across all operators:

1. Inputs must satisfy the operator's declared preconditions.
2. Outputs must conform to applicable structural schemas.
3. Relevant provenance must be retained.
4. Relevant uncertainty must be retained or explicitly transformed.
5. Newly introduced information must be identifiable.
6. Observation and Interpretation must remain distinguishable.
7. Unknown values must not be fabricated merely to complete a structure.
8. Derived information must remain distinguishable from direct Observation.
9. Invalid transitions must fail validation rather than being silently normalized.
10. Schema conformance must not be represented as proof of evidentiary or scientific validity.

---

# 16. Negative-Test Requirement

For every operator, the validation set should eventually contain machine-readable negative fixtures in addition to this human-readable catalog.

At minimum, future automated negative tests should exercise:

- missing required fields;
- invalid evidentiary states;
- unknown values encoded incorrectly;
- missing provenance;
- invalid operator output structures;
- missing alignment criteria;
- unsupported evidentiary-state promotion;
- malformed identifiers;
- prohibited additional properties.

Semantic and evidentiary invalid cases that cannot be determined by JSON Schema should remain part of explicit review rather than being falsely automated.

---

# 17. Current Status

This invalid-case catalog is provisional.

It documents the failure boundaries implied by the current:

- `grammar.md`,
- `scoring-rubric.md`,
- operator schemas,
- Context Envelope schema,
- CEU schema,
- validation checklist.

During the full review cycle, each invalid case should be checked against the implementation.

Cases that cannot actually be rejected should be classified as:

- schema gap,
- validator gap,
- grammar gap,
- evidentiary-review requirement,
- domain-review requirement,
- or intentional non-automation.

A recurring legitimate case that the grammar rejects should not automatically be treated as bad data.

It may indicate that the grammar itself needs revision.
