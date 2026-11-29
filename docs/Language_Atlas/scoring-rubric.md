---
module: language-atlas
document: scoring-rubric
status: provisional
version: 0.1.0
canonical: false
---

# Language Atlas — Scoring and Annotation Rubric

> **Status:** Provisional rubric under validation and canon review.

The Language Atlas uses **annotation** as its primary evaluation mechanism.

Scoring is a permitted form of annotation when a justified scale exists. Numerical scoring is not required and must not be introduced merely to make an expression appear measurable.

This rubric defines how the nine provisional Structural Profile axes may be evaluated while preserving:

- context,
- provenance,
- evidentiary status,
- uncertainty,
- missing information,
- domain differences,
- the distinction between observation and interpretation.

The rubric does not establish a universal measurement system for language or communication.

---

# 1. Core Rule

Every annotation must answer four questions:

1. **What is being annotated?**
2. **In what context is it being annotated?**
3. **What evidence supports the annotation?**
4. **What is the evidentiary status of the value?**

An annotation lacking these foundations should not be treated as a valid Structural Profile value.

The governing principle is:

**No annotation or score without context.**

---

# 2. Annotation Record

A complete annotation should preserve, where applicable:

- CEU identifier,
- Context Envelope identifier,
- axis,
- value,
- evidentiary state,
- basis or rationale,
- supporting source or observation,
- uncertainty,
- annotation method,
- revision information.

A minimal conceptual record is:

`CEU + Context + Axis + Value + Status + Evidence`

A richer record may add:

`Uncertainty + Method + Provenance + Revision`

The value alone is insufficient.

---

# 3. Evidentiary States

Every axis annotation should identify its evidentiary state.

The current states are:

## Observed

The value is directly supported by recorded observation or measurement.

Example:

An acoustic signal was recorded.

This may support an observed annotation concerning its mode of Expression.

It does not automatically support an observed Meaning annotation.

## Assigned

A value was applied through a declared classification rule or rubric.

Example:

A representation may be classified as `spectrogram` according to its documented representational type.

The assignment should identify its classification basis.

## Inferred

The value results from interpretation rather than direct observation.

Example:

A repeated response pattern might support an inferred relationship.

The inference must remain distinguishable from the observed events supporting it.

## Derived

The value was produced by an explicit operation over other values.

Derived values must retain their inputs and derivation method.

## Unknown

The property may be relevant, but the available evidence does not establish its value.

Unknown is a valid result.

## Not Applicable

The axis or property does not meaningfully apply within the declared analytical scope.

## Not Evaluated

The property may apply, but no evaluation has yet been performed.

---

# 4. Missing-State Rules

The following states must remain distinct:

`Unknown ≠ Absent ≠ Zero ≠ Not Applicable ≠ Not Evaluated`

## Unknown

Insufficient evidence exists to determine the value.

## Absent

Available evidence supports absence within the declared scope.

## Zero

A defined quantitative scale exists and the assessed value is zero.

Zero must not be used as shorthand for unknown or absent.

## Not Applicable

The evaluated property does not meaningfully apply.

## Not Evaluated

Evaluation has not occurred.

No missing-state category should be substituted merely to satisfy a schema or complete a profile.

---

# 5. Structural Profile

The provisional Structural Profile contains nine primary axes arranged in three triads.

## Semantic Orientation

- Being
- Knowing
- Meaning

## Realization Structure

- Expression
- Representation
- Relation

## Signal Condition

- Clarity
- Noise
- Resonance

These are **annotation axes**, not automatically numerical dimensions.

Each axis may require different evidence and may use different value types.

---

# 6. Being

**Being** concerns identity, existence, presence, state, or condition represented or distinguished within the analytical context.

## Questions

An annotator may ask:

- What entity, state, property, or condition is identifiable?
- Is something being distinguished as present or absent?
- Does the expression establish or modify an identifiable state?
- Is the apparent referent supported by evidence or introduced through interpretation?

## Appropriate values

Values may be:

- descriptive,
- categorical,
- unknown,
- not applicable.

A domain-specific quantitative measure may be used only when explicitly defined.

## Evidence requirement

A Being annotation should identify the evidence supporting the claimed entity, state, or distinction.

## Boundary

A Being annotation must not manufacture an entity merely because an interpretation would be easier if one existed.

## Example

`value: "observable acoustic event"`

`status: "observed"`

is structurally different from:

`value: "warning"`

`status: "inferred"`

The latter contains an interpretive function and should not be treated as direct evidence of Being.

---

# 7. Knowing

**Knowing** concerns information, distinction, recognition, evidence, or epistemic relationship.

## Questions

An annotator may ask:

- What information is available in the observed structure?
- What distinction appears to be represented?
- What may reasonably be inferred?
- Is the assignment describing available information or claiming mental knowledge?

## Appropriate values

Values may describe:

- informational distinction,
- discriminability,
- known pattern,
- inferred informational relationship,
- unknown state.

## Boundary

A Knowing annotation must not automatically imply:

- consciousness,
- subjective awareness,
- belief,
- understanding,
- comprehension.

Those are separate claims requiring independent support.

## Example

A subject behaving differently after two distinguishable signals may support an annotation that the signals participate in a discriminable relationship.

It does not by itself establish a claim about subjective knowledge.

---

# 8. Meaning

**Meaning** concerns what a CEU may signify within a declared context.

Meaning receives the strongest evidentiary caution in the rubric.

## Questions

An annotator may ask:

- Is the meaning conventional or formally defined?
- Is the proposed meaning inferred from behavior or context?
- Is more than one interpretation plausible?
- Is the meaning known, disputed, or unresolved?
- What evidence connects the expression to the proposed meaning?

## Possible value classes

### Conventional

Meaning established through a documented communication convention.

### Formal

Meaning established by an explicit formal system.

### Contextual

Meaning dependent on the declared context.

### Inferred

Meaning proposed from evidence rather than directly established.

### Disputed

Multiple sufficiently supported interpretations remain.

### Unknown

Available evidence does not establish meaning.

## Boundary

**Observed Response ≠ Proven Meaning**

**Translation ≠ Complete Semantic Equivalence**

**Correlation ≠ Proven Meaning**

A Meaning annotation must not exceed its supporting evidence.

---

# 9. Expression

**Expression** concerns how a CEU is realized.

## Questions

An annotator may ask:

- Through what modality is the CEU expressed?
- What observable form does it take?
- Is the form unimodal or multimodal?
- Which properties belong to the original expression rather than its representation?

## Example categories

- acoustic,
- spoken,
- signed,
- gestural,
- postural,
- visual,
- written,
- chemical,
- tactile,
- symbolic,
- computational,
- multimodal.

These categories are illustrative, not exhaustive.

## Boundary

Expression describes realization.

It does not establish meaning.

---

# 10. Representation

**Representation** concerns how an Expression is recorded, encoded, transcribed, translated, symbolized, or otherwise presented for analysis.

## Questions

An annotator may ask:

- Is this the original expression or a representation?
- What transformation produced this representation?
- What information may have been lost or introduced?
- Is translation involved?
- Can the representation be traced to its source?

## Example categories

- transcription,
- written record,
- audio recording,
- video recording,
- spectrogram,
- behavioral notation,
- translation,
- symbolic encoding,
- source code,
- machine-readable record.

## Boundary

**Expression ≠ Representation**

**Representation ≠ Meaning**

A high-quality representation is still not the original event.

---

# 11. Relation

**Relation** concerns structural connections between a CEU and surrounding units, events, sequences, rules, or systems.

## Questions

An annotator may ask:

- Does the unit occur in a sequence?
- Does it depend on another unit?
- Is a temporal relationship observable?
- Does the system define a syntactic relationship?
- Is an observed response associated with the unit?
- Is the relationship observed or inferred?

## Example relationship classes

- adjacency,
- ordering,
- dependency,
- grammatical relation,
- syntax,
- repetition,
- temporal relation,
- response relation,
- structural constraint.

## Boundary

Structural Relation does not automatically establish semantic relationship.

Observed sequence does not automatically establish grammar.

---

# 12. Clarity

**Clarity** concerns how discernible an expression, distinction, representation, or analytical relationship is within the declared context.

Clarity must always specify what is being evaluated.

Examples:

- signal clarity,
- representational clarity,
- distinction clarity,
- interpretive clarity.

## Questions

An annotator may ask:

- Is the relevant signal distinguishable?
- Is the representation sufficiently legible or measurable?
- Is ambiguity present?
- Is the proposed distinction supported clearly by evidence?
- Does the available context constrain interpretation?

## Value styles

Clarity may be recorded descriptively:

- clear,
- partially clear,
- ambiguous,
- indeterminate.

A quantitative clarity scale may be used only when that scale has an explicit operational definition.

## Boundary

Clarity does not establish correctness.

A clearly observed signal may still have unknown meaning.

---

# 13. Noise

**Noise** concerns interference, ambiguity, distortion, loss, uncertainty, or competing information affecting observation or analysis.

Every Noise annotation should identify the layer at which noise occurs.

## Noise layers

Possible layers include:

- physical,
- environmental,
- observational,
- instrumental,
- representational,
- transcriptional,
- translational,
- interpretive.

## Questions

An annotator may ask:

- What interferes with observation?
- What information may have been lost?
- Has representation introduced distortion?
- Are multiple interpretations competing?
- Is uncertainty caused by the source, the observation process, or later analysis?

## Boundary

Noise does not automatically imply absence of communication.

Low noise does not prove correct interpretation.

---

# 14. Resonance

**Resonance** is the most provisional axis in the current rubric.

A Resonance annotation is invalid unless the annotation declares **what form of relationship is being evaluated**.

## Candidate relationship classes

Provisional classes include:

- structural correspondence,
- temporal coordination,
- repeated response,
- behavioral response,
- pattern reinforcement,
- contextual correspondence.

These classes are not assumed to represent the same phenomenon.

## Required declaration

A Resonance annotation should state conceptually:

`Resonance of X with Y under Context Z`

rather than merely:

`Resonance = high`

## Questions

An annotator may ask:

- What two or more things are being related?
- What evidence demonstrates the relationship?
- Is the relationship repeatable?
- Is it observed, inferred, or derived?
- Could another explanation account for the apparent correspondence?

## Boundary

Resonance is not automatically equivalent to:

- emotional impact,
- importance,
- agreement,
- popularity,
- meaning,
- repetition,
- synchronization,
- successful communication.

Until a more precise operational model survives review, Resonance should generally favor descriptive annotation over numerical scoring.

---

# 15. Uncertainty

Uncertainty is part of the annotation, not an embarrassment to be hidden.

An annotation may include uncertainty concerning:

- observation,
- identification,
- classification,
- context,
- interpretation,
- comparison,
- derived value.

## Uncertainty principle

A downstream operation must not silently become more certain than its supporting evidence.

Conceptually:

`Uncertain Input → Derived Result carrying relevant uncertainty`

Additional evidence may legitimately alter uncertainty.

The reason for that change should be identifiable.

---

# 16. Confidence

Confidence may be recorded when a domain-specific method defines what confidence means.

Confidence must not substitute for evidence.

An annotator saying:

> confidence: high

does not make the annotation well supported unless the basis for that confidence is known.

Where used, confidence should identify:

- what is being estimated,
- method,
- basis,
- applicable scale.

---

# 17. Numerical Scoring

Numerical scoring is optional.

A numerical score may be used only when:

1. the property being scored is explicitly defined;
2. the scale is documented;
3. the endpoints or categories have operational meaning;
4. the scoring method is declared;
5. the relevant Context Envelope is identified;
6. uncertainty can be represented where necessary.

The Language Atlas does not currently define a universal numeric scale for the nine primary axes.

Therefore, a record such as:

`Meaning = 0.82`

is not interpretable under the base grammar unless a specific scoring system defines what `0.82` means.

## Scoring invariant

**Number ≠ Measurement merely because it has decimals.**

False precision should be avoided.

---

# 18. Domain-Specific Rubrics

Individual domains may define specialized scoring or classification rubrics.

Examples may include:

- acoustic signal quality,
- transcription confidence,
- formal syntax classification,
- translation alignment,
- behavioral-response frequency,
- experimentally measured timing.

A domain-specific rubric should state:

- domain,
- property,
- method,
- units or categories,
- uncertainty model,
- provenance requirements,
- limitations.

Domain-specific scoring must not silently redefine the general Language Atlas axes.

---

# 19. Profile Completeness

A Structural Profile does not need nine substantive values.

The following is valid:

`Being: unknown`

`Knowing: not evaluated`

`Meaning: unknown`

`Expression: acoustic`

`Representation: audio recording`

`Relation: temporal adjacency observed`

`Clarity: signal detectable`

`Noise: environmental interference present`

`Resonance: not evaluated`

An incomplete profile may be more accurate than an artificially complete one.

## Completeness invariant

**Incomplete but explicit > complete but fabricated**

---

# 20. Optional 27-Cell Interaction Layer

The nine primary axes may eventually support an optional derived interaction layer.

The three triads are:

`Semantic Orientation = (B, K, M)`

`Realization Structure = (E, P, R)`

`Signal Condition = (C, N, Rₛ)`

A proposed interaction structure is:

`Semantic Orientation ⊗ Realization Structure ⊗ Signal Condition`

This provides up to:

`3 × 3 × 3 = 27`

interaction cells.

These cells are not primary scores.

They are derived relationships.

## Requirements for an interaction cell

Every populated cell must identify:

- semantic-orientation input,
- realization-structure input,
- signal-condition input,
- interaction operation,
- resulting value,
- provenance,
- relevant uncertainty.

## Current restriction

No canonical interaction operation is defined in version 0.1.0.

Therefore:

- interaction calculations remain experimental;
- fabricated multiplication or averaging is prohibited;
- the 27 cells must not be described as 27 independently observed dimensions;
- the layer may be omitted completely.

## Interaction invariant

**27 Interaction Cells ≠ 27 Observed Dimensions**

---

# 21. Cross-Domain Annotation

A shared rubric permits structurally comparable records.

It does not make domain-specific values automatically comparable.

Before cross-domain comparison, declare:

- compared axes,
- definitions used,
- contexts,
- alignment criteria,
- scale compatibility,
- non-comparable properties.

For example, `Expression = acoustic` may occur in both human and animal observations.

That shared label does not establish:

- shared meaning,
- shared mechanism,
- shared grammar,
- shared cognition,
- shared communicative function.

## Cross-domain invariant

**Shared Annotation ≠ Shared Meaning**

---

# 22. Animal Communication Rubric Boundary

Animal communication should be annotated from evidence outward.

A preferred sequence is:

`Observed Event`

↓

`Bounded CEU`

↓

`Context Envelope`

↓

`Structural Annotation`

↓

`Possible Interpretation`

rather than:

`Human Meaning`

↓

`Search for confirming animal behavior`

For an observed call, for example, the rubric may support:

**Expression:** acoustic

**Representation:** audio recording

**Relation:** temporally followed by behavioral change

**Meaning:** unknown or inferred

**Communicative intent:** unknown

This is stronger analytically than assigning a human-language meaning unsupported by the observation.

---

# 23. Human-Language Rubric Boundary

Human language may have established conventions that permit stronger Meaning annotations than are available in less understood systems.

Even so, preserve:

**Expression ≠ Transcription**

**Expression ≠ Translation**

**Translation ≠ Semantic Identity**

Context, ambiguity, polysemy, cultural convention, and pragmatic use may affect annotation.

---

# 24. Programming and Symbolic-System Rubric Boundary

Formal systems may permit precise annotation of:

- syntax,
- token type,
- formal meaning,
- execution behavior,
- structural relation.

Those properties should remain distinguishable from:

- programmer intention,
- reader interpretation,
- social meaning,
- metaphorical interpretation.

A formally valid statement does not establish the intent of its author.

---

# 25. Annotation Revision

Annotations may change as evidence improves.

A revision should preserve:

- previous value,
- previous evidentiary state,
- revised value,
- revised evidentiary state,
- reason,
- supporting evidence,
- relevant uncertainty.

A revision must not quietly change:

`inferred → observed`

without new observational evidence supporting that change.

## Revision invariant

**Revision ≠ Erasure**

---

# 26. Valid Annotation Example

A synthetic example might record:

`CEU: ceu-001`

`Context: context-001`

`Axis: Relation`

`Value: followed-by-observed-behavioral-change`

`Status: observed`

`Evidence: observation-001`

`Uncertainty: behavioral change observed; causal relation unresolved`

This preserves what was observed while explicitly limiting interpretation.

---

# 27. Invalid Annotation Example

The following would not satisfy this rubric:

`Axis: Meaning`

`Value: danger`

`Score: 0.95`

if the only evidence is that an acoustic signal was followed by behavioral change.

Problems include:

- Meaning exceeds the available evidence;
- the numerical score has no declared scale;
- behavioral response has been converted into semantic proof;
- uncertainty is hidden;
- a causal or communicative interpretation may have been assumed.

A valid revision could instead record:

`Meaning: unknown`

or, where supported:

`Meaning: possible warning function`

with:

`Status: inferred`

and an explicit evidence trail.

---

# 28. Automated Validation Boundary

Schemas may validate:

- required fields,
- allowed evidentiary states,
- structural conformance,
- identifiers,
- operator output shapes,
- declared relationships.

Schemas cannot determine whether:

- an interpretation is true;
- an animal signal actually has the proposed meaning;
- a translation is semantically equivalent;
- a Resonance relationship is scientifically justified;
- a score is epistemically warranted merely because it satisfies JSON Schema.

Structural validation and evidentiary review are therefore complementary.

---

# 29. Current Rubric Principles

The current rubric adopts these constraints:

**No annotation or score without context.**

**No score without a defined scale.**

**No interpretation without provenance.**

**No Meaning claim beyond the available evidence.**

**No derived value presented as direct observation.**

**No forced completion of an incomplete profile.**

**No confidence value substituted for evidence.**

**No structural similarity presumed to establish semantic equivalence.**

**No uncertainty silently discarded.**

**Unknown remains a valid result.**

---

# 30. Provisional Elements

The following remain under review:

1. Whether all nine axes require independent annotation conventions.
2. Whether Being, Knowing, and Meaning should retain their current names.
3. Whether Resonance can be operationalized consistently across domains.
4. Which qualitative vocabularies should become standardized.
5. Whether any primary axes should have default quantitative scales.
6. How uncertainty should be formally represented.
7. How domain-specific rubrics should declare compatibility.
8. Whether a canonical interaction operation should be defined for the 27-cell layer.
9. How automated validation should distinguish legal structure from evidentiary adequacy.
10. How this rubric aligns with scoring and evaluation conventions elsewhere in TriadicFrameworks.

No provisional element should be treated as canonical merely because it appears in this rubric.

---

# 31. Review Requirement

Before this rubric is promoted beyond provisional status, review should verify:

- alignment with `grammar.md`;
- alignment with operator schemas;
- alignment with validation examples;
- compatibility with the validation checklist;
- handling of missing states;
- uncertainty representation;
- animal-communication boundary behavior;
- human-language applicability;
- programming and symbolic-system applicability;
- cross-domain comparison behavior;
- the status of Resonance;
- the status of the 27-cell interaction layer;
- consistency with broader TriadicFrameworks canon.

Any material changes should be recorded in `LINEAGE.md`.
