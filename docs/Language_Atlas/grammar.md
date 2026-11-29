---
module: language-atlas
document: grammar
status: provisional
version: 0.1.0
canonical: false
---

# Language Atlas — Grammar

> **Status:** Provisional grammar under validation and canon review.

The Language Atlas grammar defines a structured method for observing, representing, annotating, interpreting, comparing, and revising communicative expressions.

It is designed to preserve a strict distinction between:

- source and observation,
- observation and interpretation,
- expression and representation,
- structural similarity and semantic equivalence,
- primary annotation and derived result,
- uncertainty and absence.

The grammar is intentionally cross-domain. It may be applied to human language, animal communication, symbolic systems, programming languages, and other communication-like structures where its assumptions are explicitly appropriate.

Use of a common grammar does not imply that those domains are equivalent.

---

# 1. Core Grammar

The current processing grammar is:

`Source → Observation → Communicative Expression Unit → Context Envelope → Structural Profile → Interpretation → Comparison → Revision`

In operator form:

`Source --observe→ Observation`

`Observation --identify→ CEU`

`Observation + CEU --contextualize→ Context Envelope`

`CEU + Context Envelope + Evidence --profile→ Structural Profile`

`Observation + CEU + Context Envelope + Profile --interpret→ Interpretation`

`Compatible Artifacts + Alignment Criteria --compare→ Comparison`

`Existing Analytical Artifact + Evidence --revise→ Revised Artifact`

This is an analytical progression, not a requirement that every record pass through every stage.

Processing may stop whenever evidence is insufficient.

A valid result may therefore be:

- observed but unidentified,
- identified but uninterpreted,
- contextualized but unprofiled,
- partially profiled,
- interpreted with unresolved uncertainty,
- judged unsuitable for comparison,
- unchanged after review.

The grammar must not manufacture information merely to complete the sequence.

---

# 2. Grammar Objects

The grammar operates on eight principal object classes:

1. Source
2. Observation
3. Communicative Expression Unit
4. Context Envelope
5. Structural Profile
6. Interpretation
7. Comparison
8. Revision

Each object has a distinct role.

Transforming one object into another must not erase the provenance or evidentiary status of information inherited from an earlier stage.

---

# 3. Source

A **Source** identifies the provenance from which an Observation originates.

A Source may include:

- direct observation,
- recording,
- transcript,
- document,
- dataset,
- published research,
- historical material,
- computational output,
- synthetic example,
- other identified evidence.

A Source establishes provenance.

It does not establish the truth of an interpretation derived from that source.

## Source requirements

Where available, a Source should preserve:

- source identifier,
- source type,
- provenance,
- creator or observer,
- acquisition information,
- relevant transformations,
- relevant limitations.

Unknown source properties should remain unknown.

## Source invariant

**Source ≠ Interpretation**

---

# 4. Observation

An **Observation** records what was observed, measured, detected, recorded, or otherwise available from a Source before interpretive claims are introduced.

An Observation may be incomplete.

An Observation may contain uncertainty.

An Observation does not need to establish that communication occurred.

Examples include:

- an acoustic event occurred;
- a gesture was observed;
- a symbol appeared in a sequence;
- a token was emitted;
- a behavioral change followed another event;
- a textual form was recorded.

## Observation requirements

Where applicable, an Observation should identify:

- observation identifier,
- supporting Source,
- description,
- acquisition method,
- observer or instrument,
- time or temporal relation,
- environmental conditions,
- transformations applied to the evidence,
- known limitations.

## Observation invariant

**Observation ≠ Meaning**

The occurrence of a signal, response, correlation, sequence, repetition, or pattern does not by itself establish semantic meaning.

---

# 5. Communicative Expression Unit

A **Communicative Expression Unit**, or **CEU**, is a bounded expression, signal, structure, or event selected for analysis.

Possible CEUs include:

- word,
- morpheme,
- phrase,
- utterance,
- vocalization,
- call,
- gesture,
- posture,
- sign,
- visual display,
- chemical signal,
- tactile signal,
- symbol,
- computational token,
- instruction,
- sequence,
- multimodal event.

The word *communicative* identifies the analytical scope of the module.

It does not establish that communicative intent, successful communication, or semantic meaning has already been demonstrated.

## CEU qualification

A candidate may be treated as a CEU when:

1. an observable unit can be bounded sufficiently for analysis; and
2. examining that unit through communicative or structural relationships is relevant to the stated analytical purpose.

Qualification as a CEU is therefore methodological rather than a declaration of proven intent.

## CEU identity

Each CEU should have a stable identifier.

That identifier should remain stable as context, annotations, interpretations, or revisions change.

## CEU invariants

**CEU ≠ Human Word**

**CEU ≠ Proven Communication**

**CEU ≠ Proven Meaning**

---

# 6. Context Envelope

A **Context Envelope** records the circumstances within which a CEU was observed or evaluated.

Possible context includes:

- source or producer,
- observer,
- recipient,
- audience,
- affected system,
- species,
- linguistic community,
- cultural context,
- computational environment,
- location,
- time,
- channel,
- modality,
- environmental conditions,
- surrounding expressions,
- prior interactions,
- experimental conditions.

Not all fields are required to be known.

## Observed and inferred context

The Context Envelope distinguishes:

**Observed context**

Context supported directly by available evidence.

**Inferred context**

Context proposed through analysis, reconstruction, hypothesis, or other indirect reasoning.

These must not be silently conflated.

## Context scope

A Context Envelope applies to a declared observation or analytical scope.

When materially relevant circumstances change, the change should be represented by a new Context Envelope, Observation, or explicit Revision rather than silently rewriting the original context.

## Context invariant

**Same CEU + Different Context → Potentially Different Profile**

Context-sensitive annotations must not automatically be generalized beyond their declared Context Envelope.

---

# 7. Structural Profile

A **Structural Profile** records primary annotations associated with a CEU in a declared Context Envelope.

The provisional profile contains three triads:

### Semantic Orientation

`Being | Knowing | Meaning`

### Realization Structure

`Expression | Representation | Relation`

### Signal Condition

`Clarity | Noise | Resonance`

Together these constitute **nine primary axes**.

They are annotation perspectives.

They are not automatically nine numerical dimensions.

They are not necessarily independent.

They do not require equal scales.

They do not require every axis to be populated.

---

# 8. Annotation State

Each structural annotation should identify both:

1. its value; and
2. its evidentiary state.

Current evidentiary states are:

### Observed

The annotation is directly supported by recorded observation or measurement.

### Assigned

The annotation applies a declared classification, label, or rubric to available evidence.

### Inferred

The annotation results from interpretation rather than direct observation.

### Derived

The annotation was computed or transformed from other declared values.

### Unknown

The property may be relevant, but available evidence does not establish its value.

### Not Applicable

The property does not meaningfully apply under the current analytical scope.

### Not Evaluated

The property may apply, but it has not been evaluated.

These states must remain distinguishable.

---

# 9. Semantic Orientation

Semantic Orientation concerns the relationship between an expression and identity, information, and possible significance.

Its axes are:

`Being | Knowing | Meaning`

These terms remain provisional pending canon review.

## 9.1 Being

**Being** concerns reference to identity, existence, presence, state, or condition.

Relevant questions may include:

- What appears to be identified?
- What is present?
- What state or condition is represented?
- Is an entity, property, or condition being distinguished?

Being does not require a linguistic noun.

A Being annotation must not manufacture an entity unsupported by evidence.

## 9.2 Knowing

**Knowing** concerns information, distinction, recognition, evidence, or epistemic relationship.

Relevant questions may include:

- What information is available?
- What distinction appears to be represented?
- What can reasonably be inferred from the evidence?
- Is an informational relationship present?

A Knowing annotation does not establish:

- consciousness,
- subjective awareness,
- belief,
- comprehension,

unless independent evidence supports such a claim.

## 9.3 Meaning

**Meaning** concerns what an expression may signify within a declared context.

Meaning may be:

- conventional,
- contextual,
- formal,
- operational,
- inferred,
- disputed,
- unknown.

Observed response does not automatically establish meaning.

Translation does not automatically establish semantic equivalence.

Correlation does not automatically establish communicative function.

A Meaning annotation must not exceed the evidence supporting it.

## Semantic Orientation invariant

**Being ≠ Knowing ≠ Meaning**

The axes may interact, but one must not silently substitute for another.

---

# 10. Realization Structure

Realization Structure describes how a CEU is manifested, represented, and structurally related.

Its axes are:

`Expression | Representation | Relation`

## 10.1 Expression

**Expression** concerns how the CEU is physically, behaviorally, linguistically, digitally, or otherwise realized.

Examples include:

- vocal production,
- signing,
- gesture,
- posture,
- chemical release,
- writing,
- visual symbol production,
- token emission,
- computational instruction.

Expression concerns realization rather than presumed meaning.

## 10.2 Representation

**Representation** concerns how an Expression is recorded, encoded, transcribed, translated, symbolized, or otherwise made available for analysis.

Representations may include:

- written text,
- transcript,
- phonetic notation,
- audio recording,
- video recording,
- spectrogram,
- behavioral notation,
- translation,
- symbolic encoding,
- source code.

Representation must remain distinguishable from the originating Expression.

**Expression ≠ Representation**

A transcript is not the original acoustic event.

A video is not the original gesture.

A translation is not the original utterance.

## 10.3 Relation

**Relation** concerns structural connections between a CEU and surrounding units, events, rules, sequences, or systems.

Possible relations include:

- grammatical relation,
- syntactic dependency,
- sequence,
- temporal ordering,
- adjacency,
- repetition,
- response pattern,
- dependency,
- structural constraint.

Relation does not assume that every communication system possesses human-like grammar.

## Realization Structure invariant

**Expression ≠ Representation ≠ Relation**

---

# 11. Signal Condition

Signal Condition describes contextual properties affecting observation, distinguishability, interference, correspondence, or response.

Its provisional axes are:

`Clarity | Noise | Resonance`

## 11.1 Clarity

**Clarity** describes the degree to which an expression, distinction, representation, or proposed relationship is discernible within the declared context.

Clarity may be affected by:

- signal quality,
- observational conditions,
- ambiguity,
- shared conventions,
- representation quality,
- contextual evidence.

Clarity is not an intrinsic permanent property of a CEU.

It is evaluated relative to a declared Context Envelope and analytical purpose.

## 11.2 Noise

**Noise** describes interference, ambiguity, distortion, loss, uncertainty, or competing information affecting observation or analysis.

Noise may occur at different layers:

- physical,
- environmental,
- observational,
- instrumental,
- representational,
- transcriptional,
- translational,
- interpretive.

Noise does not automatically imply absence of communication.

Nor does low noise establish correct interpretation.

## 11.3 Resonance

**Resonance** is a provisional structural axis describing a declared correspondence, reinforcement, synchronization, recurrence, or documented response relationship involving a CEU.

Every Resonance annotation must specify **what relationship is being evaluated**.

Possible forms include:

- structural correspondence,
- temporal coordination,
- repeated response,
- behavioral response,
- pattern reinforcement,
- contextual correspondence.

These forms are not presumed equivalent.

Resonance must not be used as an undefined substitute for:

- emotional impact,
- popularity,
- agreement,
- meaning,
- repetition,
- synchronization,
- successful communication.

Evidence for any such phenomenon may contribute to a specifically defined Resonance annotation, but the phenomenon is not automatically identical to Resonance.

## Signal Condition invariant

**Clarity ≠ Noise ≠ Resonance**

The value of one axis does not mechanically determine the others.

---

# 12. Missing and Null-like States

The grammar distinguishes:

### Unknown

The property may exist or be relevant, but available evidence is insufficient to establish its value.

### Absent

Available evidence supports that the property is not present within the evaluated scope.

### Zero

A defined quantitative scale applies and the measured or assigned value is zero.

### Not Applicable

The property does not meaningfully apply within the declared analytical scope.

### Not Evaluated

The property may apply but has not yet been evaluated.

These states are not interchangeable.

## State invariant

**Unknown ≠ Absent ≠ Zero ≠ Not Applicable ≠ Not Evaluated**

---

# 13. Annotation

An **Annotation** associates a documented value or state with an analytical property.

An annotation may be:

- qualitative,
- categorical,
- quantitative,
- descriptive,
- inferred,
- derived,
- unknown,
- unresolved.

An annotation should preserve, where relevant:

- property or axis,
- value,
- evidentiary state,
- basis,
- Context Envelope,
- provenance,
- uncertainty.

## Annotation invariant

**Annotation ≠ Measurement**

A measurement may support an annotation.

Not every annotation is a measurement.

---

# 14. Interpretation

An **Interpretation** proposes an evidence-linked account of what an Observation, CEU, Structural Profile, or pattern may signify.

Interpretation is downstream from Observation.

An Interpretation should reference:

- supporting Observation,
- applicable CEU,
- Context Envelope,
- relevant annotations,
- assumptions,
- provenance,
- uncertainty.

Alternative interpretations may coexist.

Conflicting interpretations do not have to be prematurely collapsed into one answer.

## Interpretation invariant

**Interpretation ≠ Observation**

---

# 15. Comparison

A **Comparison** evaluates two or more compatible analytical artifacts according to declared alignment criteria.

Possible comparison objects include:

- Observations,
- CEUs,
- Structural Profiles,
- Interpretations,
- compatible derived artifacts.

Before comparison, the analysis should declare:

- objects being compared,
- relevant domains,
- alignment criteria,
- comparable properties,
- non-comparable properties,
- contextual limitations.

A comparison may conclude that meaningful alignment cannot be established.

## Comparison invariant

**Structural Similarity ≠ Semantic Equivalence**

Similarity is evidence of similarity.

It is not automatically evidence of shared meaning, shared mechanism, shared origin, or shared kind.

---

# 16. Revision

A **Revision** modifies an Annotation, Interpretation, Comparison, or derived analytical result while preserving lineage.

A Revision should identify:

- prior artifact,
- prior state,
- revised state,
- reason for change,
- supporting evidence,
- revision identity,
- relevant uncertainty.

A Revision must not silently rewrite the original Observation.

A Revision must not silently convert an inferred value into an observed value.

## Revision invariant

**Revision ≠ Erasure**

Historical analytical states remain traceable.

---

# 17. Operators

The provisional grammar defines seven operators:

`observe`

`identify`

`contextualize`

`profile`

`interpret`

`compare`

`revise`

Each operator has a declared input, output, purpose, and invariant.

---

## 17.1 `observe`

**Input:** Source

**Output:** Observation

**Purpose:** Record available evidence while preserving provenance and known observational limitations.

**Must preserve:**

- Source identity,
- provenance,
- relevant uncertainty.

**Must not:**

- manufacture semantic meaning,
- manufacture communicative intent,
- silently convert inference into observation.

### Invariant

`observe(Source) → Observation`

not:

`observe(Source) → Proven Meaning`

---

## 17.2 `identify`

**Input:** Observation

**Output:** CEU

**Purpose:** Select and identify a bounded unit suitable for structural analysis.

**Must preserve:**

- connection to the supporting Observation,
- uncertainty about communicative function where unresolved.

**Must not:**

- infer semantic meaning merely by selecting the unit,
- assume communicative intent.

### Invariant

`identify(Observation) → CEU`

does not imply:

`CEU → Proven Communication`

---

## 17.3 `contextualize`

**Input:** Observation + CEU

**Output:** Context Envelope

**Purpose:** Record the known circumstances associated with the CEU.

**Must distinguish:**

- observed context,
- inferred context,
- unknown context.

**Must not:**

- silently promote inferred context to observed context.

### Invariant

`contextualize(Observation, CEU) → Context Envelope`

---

## 17.4 `profile`

**Input:** CEU + Context Envelope + supporting evidence

**Output:** Structural Profile

**Purpose:** Apply documented primary annotations to the CEU within its declared context.

**Must preserve:**

- evidentiary state,
- provenance,
- uncertainty,
- missing values.

**Must not:**

- force all nine axes to contain substantive values,
- represent derived values as observations,
- infer Meaning merely from response or correlation.

### Invariant

`profile(CEU, Context, Evidence) → Structural Profile`

---

## 17.5 `interpret`

**Input:** Observation + CEU + Context Envelope + available Structural Profile

**Output:** Interpretation

**Purpose:** Propose an evidence-linked account of what the observed structure may signify.

**Must preserve:**

- supporting evidence,
- Context Envelope,
- assumptions,
- relevant uncertainty.

**Must not:**

- rewrite observations,
- treat hypothesis as observation,
- treat response as automatic proof of meaning,
- assume intent without supporting evidence.

### Invariant

`interpret(Evidence) → Interpretation`

while:

`Interpretation ≠ Observation`

---

## 17.6 `compare`

**Input:** Two or more compatible analytical artifacts + Alignment Criteria

**Output:** Comparison

**Purpose:** Identify similarity, difference, correspondence, incompatibility, or unresolved alignment.

**Must declare:**

- objects being compared,
- alignment criteria,
- relevant context.

**Must not:**

- manufacture missing values,
- presume semantic equivalence,
- suppress important domain differences.

### Invariant

`compare(A, B, Criteria) → Comparison`

while:

`Similarity(A, B) ≠ Equivalence(A, B)`

---

## 17.7 `revise`

**Input:** Existing analytical artifact + revision evidence

**Output:** Revised artifact with lineage

**Purpose:** Update an analytical result when evidence, context, or reasoning changes.

**Must preserve:**

- previous state,
- supporting Observation,
- provenance,
- reason for revision,
- relevant uncertainty.

**Must not:**

- erase source evidence,
- silently alter evidentiary status,
- rewrite historical analytical states as though they never existed.

### Invariant

`revise(Current, Evidence) → Revised + Lineage`

---

# 18. Permitted Incompleteness

The Language Atlas does not require artificial completeness.

Permitted conditions include:

- unknown axes,
- unevaluated axes,
- disputed Meaning,
- unresolved intent,
- incomplete Context Envelope,
- comparison refusal,
- competing Interpretations,
- absent derived layer.

An incomplete artifact may be valid when its incompleteness accurately represents the available evidence.

## Completeness invariant

**Incomplete but explicit > complete but fabricated**

---

# 19. Optional Derived Interaction Layer

The historical Language Atlas proposed a 27-part construction from three groups of three values.

The current grammar distinguishes **primary annotations** from **derived interactions**.

The primary Structural Profile contains nine axes:

`Semantic Orientation = (B, K, M)`

`Realization Structure = (E, P, R)`

`Signal Condition = (C, N, Rₛ)`

where:

- `B` = Being
- `K` = Knowing
- `M` = Meaning
- `E` = Expression
- `P` = Representation
- `R` = Relation
- `C` = Clarity
- `N` = Noise
- `Rₛ` = Resonance

`Rₛ` is used in compact notation to distinguish Resonance from Relation.

A possible derived interaction structure is:

`Semantic Orientation ⊗ Realization Structure ⊗ Signal Condition`

yielding at most:

`3 × 3 × 3 = 27`

interaction cells.

These cells are not automatically independent dimensions.

No canonical interaction function is currently defined.

Therefore:

- the layer is optional;
- its values are derived;
- every cell must be traceable to primary annotations;
- uncertainty must propagate where relevant;
- cells must not be presented as direct observations;
- numerical operations must not be assumed before they are defined;
- omission of the interaction layer does not invalidate a Structural Profile.

## Derived-layer invariant

**27 Interaction Cells ≠ 27 Observed Dimensions**

---

# 20. Domain Boundary: Animal Communication

Animal communication is a primary boundary test for the grammar.

The grammar must permit representation of:

- vocalization,
- gesture,
- posture,
- visual display,
- chemical signal,
- tactile signal,
- acoustic signal,
- behavioral sequence,
- multimodal event,

without requiring translation into human sentences.

The following distinctions must remain visible:

**Observed Signal ≠ Human Translation**

**Observed Response ≠ Proven Meaning**

**Correlation ≠ Proven Communicative Intent**

**Human Interpretation ≠ Animal Experience**

Relevant Context Envelopes may include:

- species,
- individual identity where known,
- social context,
- environmental conditions,
- prior interaction,
- habituation,
- conditioning,
- observer influence,
- researcher influence.

Unknown communicative function is a valid result.

---

# 21. Domain Boundary: Human Language

Human language is an important application of the grammar but does not define its universal structure.

Relevant distinctions include:

**Source Expression ≠ Transcription**

**Source Expression ≠ Translation**

**Transcription ≠ Translation**

**Representation ≠ Meaning**

Human-language analysis may examine:

- spoken expression,
- signed expression,
- writing,
- morphology,
- syntax,
- grammar,
- semantics,
- pragmatics,
- translation,
- cultural context.

No one representation should silently replace the source form.

---

# 22. Domain Boundary: Programming and Symbolic Systems

Programming languages and formal symbolic systems may be examined when the grammar is appropriate to the stated analytical purpose.

Possible CEUs include:

- token,
- symbol,
- expression,
- statement,
- instruction,
- production rule,
- syntactic structure.

Analysis should distinguish:

- syntax,
- formal semantics,
- execution behavior,
- documentation,
- programmer interpretation,
- inferred intent.

The grammar therefore preserves:

**Execution Behavior ≠ Human Intent**

and:

**Shared Structure ≠ Shared Kind**

Cross-domain structural comparison does not establish ontological or semantic equivalence.

---

# 23. Provenance Invariant

Every analytical layer should retain a traceable path toward its supporting evidence.

Conceptually:

`Interpretation → Profile → Context → CEU → Observation → Source`

Comparison may introduce multiple such paths.

Revision may introduce new evidence while retaining old paths.

Derived structures may introduce transformations.

None should sever provenance without explicitly recording the limitation.

---

# 24. Uncertainty Invariant

Uncertainty may propagate through the grammar.

A later analytical stage must not become more certain simply because more transformations have been performed.

Conceptually:

`Uncertain Input → Derived Result carrying relevant uncertainty`

Additional evidence may legitimately alter uncertainty.

Comparison may expose new uncertainty.

Revision may increase or decrease uncertainty.

Any change in uncertainty should have an identifiable basis.

---

# 25. Cross-Domain Invariant

A shared grammar provides a common structure for inquiry.

It does not establish that compared systems share:

- meaning,
- mechanism,
- cognition,
- intent,
- origin,
- ontology.

Therefore:

**Shared Grammar ≠ Shared Kind**

This invariant is especially important when comparing human language, animal communication, and computational systems.

---

# 26. Validation Contract

An artifact conforming to this grammar should be testable against the module's validation checklist and applicable schemas.

Automated validation may test:

- required structure,
- identifiers,
- allowed evidentiary states,
- operator output shapes,
- declared relationships,
- expected invariant assertions.

Automated validation cannot by itself establish:

- truth,
- meaning,
- communicative intent,
- scientific validity,
- semantic equivalence,
- correctness of an interpretation.

Those require evidence and review beyond structural schema conformance.

---

# 27. Core Grammar Principles

The current grammar adopts these working constraints:

**No annotation or score without context.**

**No interpretation without provenance.**

**No comparison without declared alignment criteria.**

**No derived value presented as direct observation.**

**No semantic claim beyond the available evidence.**

**No structural similarity presumed to establish semantic equivalence.**

**No forced completion of an incomplete profile.**

**No inference silently promoted to observation.**

**No revision by erasure.**

**Unknown remains a valid result.**

---

# 28. Provisional Elements

The following remain explicitly provisional:

1. The names and boundaries of the nine primary axes.
2. The use of Being, Knowing, and Meaning as Semantic Orientation terms.
3. The precise operational definition of Resonance.
4. Quantitative or categorical scales for individual axes.
5. The interaction operator for the proposed 27-cell layer.
6. Domain-specific qualification rules for CEUs.
7. Domain-specific adaptations of the general grammar.
8. Rules for uncertainty propagation.
9. Formal machine-readable transition constraints.
10. The relationship between this module's grammar and other TriadicFrameworks operator systems.

Appearance in this document does not by itself promote a provisional construct to canon.

---

# 29. Review Requirement

Before this grammar can be considered canonical, it should undergo:

- terminology review,
- invariant review,
- operator review,
- transition review,
- scoring-rubric review,
- schema alignment review,
- automated validation,
- example validation,
- animal-communication boundary testing,
- human-language boundary testing,
- programming and symbolic-system boundary testing,
- cross-domain comparison testing,
- derived-interaction review,
- lineage review,
- broader TriadicFrameworks canon-alignment review.

Material changes should be documented in `LINEAGE.md`.

The historical `l_Source.md` should remain preserved as lineage rather than being retroactively rewritten to agree with the current grammar.
