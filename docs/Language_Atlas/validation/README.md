---
module: language-atlas
document: validation-overview
status: provisional
version: 0.1.0
canonical: false
---

# Language Atlas — Validation

> **Status:** Provisional validation framework under development and review.

The Language Atlas validation layer tests whether module artifacts conform to the structural, evidentiary, and interpretive boundaries defined by the working grammar.

Validation is designed to catch problems such as:

- missing required structure,
- unsupported operator outputs,
- loss of provenance,
- collapsed uncertainty,
- observation presented as interpretation,
- interpretation presented as observation,
- derived values presented as direct observations,
- comparisons lacking declared alignment criteria,
- revisions that erase lineage,
- artificial completion of unknown values.

Validation does **not** establish that an interpretation is true.

A structurally valid artifact may still contain a hypothesis that requires scientific, linguistic, behavioral, cultural, or domain-specific review.

---

# 1. Validation Goals

The validation system has four primary goals.

## Structural integrity

Determine whether machine-readable artifacts conform to their declared schemas and expected object structures.

## Grammar integrity

Determine whether an artifact respects the objects, operators, transitions, and invariants defined in `grammar.md`.

## Evidentiary integrity

Determine whether provenance, uncertainty, evidentiary state, and observation/interpretation boundaries remain visible.

## Review readiness

Provide repeatable checks that help determine whether an artifact is sufficiently coherent for human or automated review.

These goals complement one another.

Passing one does not imply passing the others.

---

# 2. Validation Layers

Language Atlas validation is organized into several layers.

## Layer 1 — Syntax

Tests whether an artifact is structurally readable.

Examples include:

- valid JSON,
- valid JSON Schema,
- required identifiers present,
- expected object types present.

Syntax validation answers:

> Can this artifact be processed according to its declared format?

It does not answer whether the artifact is meaningful or correct.

## Layer 2 — Schema

Tests whether machine-readable artifacts conform to declared contracts.

Examples include:

- required fields,
- allowed evidentiary states,
- operator output structures,
- permitted value forms,
- prohibited additional properties where defined.

Schema validation answers:

> Does this artifact have a permitted structure?

It does not establish the truth of its content.

## Layer 3 — Grammar

Tests whether an artifact respects the current Language Atlas grammar.

Examples include:

- an Observation remains distinguishable from an Interpretation;
- a CEU does not automatically establish communicative intent;
- a Context Envelope distinguishes observed and inferred context;
- a Structural Profile preserves evidentiary states;
- a Revision preserves lineage.

Grammar validation answers:

> Does this artifact behave consistently with the module's declared analytical rules?

## Layer 4 — Evidence

Tests whether claims remain appropriately connected to supporting observations and provenance.

Examples include:

- an Interpretation references its supporting Observation;
- a Meaning annotation does not exceed its evidence;
- a derived value identifies its inputs;
- an annotation retains relevant uncertainty.

Evidence validation asks:

> Can the analytical claim be traced to what supports it?

## Layer 5 — Domain Review

Tests whether an artifact is defensible within the domain in which it is being used.

Examples may involve:

- linguistic review,
- animal-behavior review,
- translation review,
- computational semantics,
- symbolic-system analysis.

Domain review asks:

> Is the use of the grammar appropriate and adequately supported in this domain?

This layer cannot generally be reduced to JSON Schema.

## Layer 6 — Canon Review

Tests whether the module and its artifacts remain aligned with the broader TriadicFrameworks canon.

Canon review considers:

- terminology,
- operator meaning,
- invariants,
- provenance expectations,
- uncertainty handling,
- interaction with other modules,
- unresolved conceptual conflicts.

Canon review is required before this module can move beyond provisional status.

---

# 3. Validation Does Not Establish Truth

Machine-readable validation has deliberately limited authority.

A schema may establish that:

- a required field exists;
- a value belongs to an allowed set;
- an operator output has the expected shape;
- an identifier follows the declared syntax.

A schema cannot establish that:

- an interpretation is true;
- an animal signal means what an observer thinks it means;
- communicative intent exists;
- a translation preserves complete meaning;
- a Resonance claim is scientifically justified;
- two structurally similar expressions are semantically equivalent;
- a numerical score is epistemically warranted.

Therefore:

**Schema Conformance ≠ Evidentiary Adequacy**

and:

**Structural Validation ≠ Scientific Validation**

---

# 4. Validation Resources

The validation system currently uses the following resources.

## Validation checklist

`starter-checks.md`

The checklist provides the broad human-readable review framework.

It covers:

- module structure,
- provenance,
- observation,
- CEUs,
- Context Envelopes,
- Structural Profiles,
- Meaning,
- Signal Condition,
- uncertainty,
- operators,
- transitions,
- interpretation,
- comparison,
- revision,
- domain boundaries,
- schemas,
- examples,
- lineage,
- canon alignment.

The checklist is provisional and should evolve with the grammar.

## Operator validation examples

`examples/`

The operator examples provide synthetic fixtures for:

- `observe`
- `identify`
- `contextualize`
- `profile`
- `interpret`
- `compare`
- `revise`

These examples are not scientific observations.

They are synthetic records created specifically to test the grammar and validation contracts.

## Invalid operator cases

`examples/invalid-cases.md`

This document records operator behaviors that validation or review should reject.

Invalid cases complement valid fixtures by documenting the boundaries of each operation.

## Operator-example schema

`schema/operator-example.schema.json`

This schema validates the common structure of synthetic operator fixtures.

It selects the appropriate operator branch and delegates each operator output to the corresponding standalone output schema.

---

# 5. Operator Output Schemas

Reusable operator output contracts are maintained under:

`../schema/operators/`

Current schemas are:

- `observe-output.schema.json`
- `identify-output.schema.json`
- `contextualize-output.schema.json`
- `profile-output.schema.json`
- `interpret-output.schema.json`
- `compare-output.schema.json`
- `revise-output.schema.json`

These schemas define the expected machine-readable output of each provisional operator.

They are separated from the validation-fixture schema so the same output contracts may later be reused outside synthetic tests.

The architectural boundary is:

`operator-example.schema.json`

validates:

`input + selected operator + output + validation assertions`

while:

`*-output.schema.json`

validates:

`operator output contract`

This reduces duplication and gives each operator output one primary structural definition.

---

# 6. Operator Validation

Each operator has both structural expectations and semantic boundaries.

## `observe`

Expected transition:

`Source → Observation`

Validation should confirm that:

- provenance is preserved;
- observed material is recorded;
- Meaning is not manufactured;
- communicative intent is not introduced without evidence.

## `identify`

Expected transition:

`Observation → CEU`

Validation should confirm that:

- the CEU has stable identity;
- it remains connected to the Observation;
- identification does not require semantic interpretation;
- communicative intent is not assumed.

## `contextualize`

Expected transition:

`Observation + CEU → Context Envelope`

Validation should confirm that:

- context is associated with the CEU;
- observed and inferred context remain distinguishable;
- unknown context remains representable.

## `profile`

Expected transition:

`CEU + Context Envelope + Evidence → Structural Profile`

Validation should confirm that:

- supported annotations are represented;
- evidentiary states remain visible;
- unknown axes are not artificially filled;
- derived values are not presented as direct observations.

## `interpret`

Expected transition:

`Observation + CEU + Context Envelope + Profile → Interpretation`

Validation should confirm that:

- supporting observations are referenced;
- context is referenced;
- hypotheses remain identifiable;
- response is not automatically equated with Meaning;
- communicative intent is not silently assumed.

## `compare`

Expected transition:

`Compatible Artifacts + Alignment Criteria → Comparison`

Validation should confirm that:

- alignment criteria are declared;
- similarities and differences remain distinguishable;
- missing values are not fabricated;
- structural similarity is not automatically converted into semantic equivalence.

## `revise`

Expected transition:

`Existing Analytical Artifact + Evidence → Revised Artifact + Lineage`

Validation should confirm that:

- previous state remains traceable;
- reason for change is recorded;
- source observations remain preserved;
- inference is not silently promoted to observation.

---

# 7. Valid and Invalid Cases

A useful validation system requires both positive and negative cases.

## Valid fixtures

A valid fixture demonstrates a permitted structure and explicitly records the expected invariant behavior.

For example:

- an acoustic signal may be identified as a CEU;
- its Meaning may remain unknown;
- its communicative intent may remain unknown;
- an observed behavioral change may be recorded as a Relation;
- a later Interpretation may cautiously propose an association.

## Invalid cases

An invalid case documents behavior the grammar rejects.

Examples include:

- `observe` assigning Meaning unsupported by its Source;
- `identify` treating CEU selection as proof of communicative intent;
- `contextualize` silently representing inferred context as observed;
- `profile` inventing values merely to fill all nine axes;
- `interpret` treating behavioral response as proof of semantic Meaning;
- `compare` converting structural similarity into semantic equivalence;
- `revise` deleting or rewriting the earlier analytical state.

Invalid cases should remain understandable to humans even when automated enforcement is not yet available.

---

# 8. Synthetic Validation Data

The operator examples use synthetic data.

This is deliberate.

Their purpose is to test:

- structure,
- transitions,
- invariants,
- schemas,
- validation logic.

They should not accidentally be treated as claims about:

- actual animal behavior,
- experimental findings,
- linguistic evidence,
- communication science,
- specific species,
- real-world semantic relationships.

Synthetic fixtures should always remain identifiable as synthetic.

---

# 9. Validation of the Structural Profile

The provisional Structural Profile contains nine axes.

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

Validation should confirm that:

- axis names match the current grammar;
- annotations carry appropriate evidentiary states;
- absent values are not fabricated;
- Meaning claims remain evidence-bound;
- Resonance declares the relationship being evaluated;
- Context Envelope information remains associated with the profile.

Validation does not require every axis to contain a substantive value.

---

# 10. Missing-State Validation

The grammar distinguishes:

- unknown,
- absent,
- zero,
- not applicable,
- not evaluated.

Validation should reject silent substitution among these states where the distinction matters.

For example:

`unknown`

must not be converted to:

`0`

merely because a numerical field is convenient.

Likewise:

`not evaluated`

must not be represented as:

`absent`

because no assessment took place.

---

# 11. Uncertainty Validation

Validation should preserve uncertainty rather than attempting to eliminate it.

Where an input carries relevant uncertainty, a downstream result should retain or explicitly transform that uncertainty.

Conceptually:

`Uncertain Input → Derived Result carrying relevant uncertainty`

A downstream result may become more or less certain when new evidence justifies the change.

That change should have an identifiable basis.

A validator should not assume that later analytical stages are inherently more certain than earlier stages.

---

# 12. Provenance Validation

Every analytical layer should remain traceable toward evidence.

The desired provenance chain is:

`Interpretation → Profile → Context → CEU → Observation → Source`

Comparison may maintain several such chains.

Revision may introduce new evidence while preserving prior provenance.

Derived structures may add transformations without severing their inputs.

Where the full chain cannot be established, the limitation should remain explicit.

---

# 13. Animal Communication Boundary Validation

Animal communication acts as a primary stress test for the module.

Validation should ensure that the grammar can represent:

- vocalizations,
- gestures,
- posture,
- visual displays,
- chemical signals,
- tactile signals,
- acoustic patterns,
- behavioral sequences,
- multimodal events,

without requiring human-language translation.

The validation boundary is:

**Observed Signal ≠ Human Translation**

**Observed Response ≠ Proven Meaning**

**Correlation ≠ Proven Communicative Intent**

A valid record may end with:

`Meaning: unknown`

That is not a failed analysis.

It may be the most accurate result supported by the evidence.

---

# 14. Human-Language Boundary Validation

Human-language validation should preserve distinctions among:

- source expression,
- transcription,
- translation,
- representation,
- grammatical structure,
- interpretation.

Validation should not assume:

`Translation = Source Expression`

or:

`Translation = Complete Semantic Identity`

Human language is a supported domain, not the template every other system must imitate.

---

# 15. Programming and Symbolic-System Boundary Validation

Validation for programming and symbolic systems should distinguish:

- syntax,
- formal semantics,
- execution behavior,
- representation,
- documentation,
- human interpretation,
- inferred author intent.

Structural similarity with human or animal communication should not be treated as evidence that the systems are the same kind of phenomenon.

The governing boundary is:

**Shared Structure ≠ Shared Kind**

---

# 16. Derived Interaction Validation

The proposed 27-cell interaction layer remains optional and experimental.

If used, validation should require each populated interaction to identify:

- Semantic Orientation input;
- Realization Structure input;
- Signal Condition input;
- interaction operation;
- resulting value;
- relevant provenance;
- relevant uncertainty.

Validation should reject a derived interaction represented as a direct observation.

The current invariant is:

**27 Interaction Cells ≠ 27 Observed Dimensions**

No canonical interaction operation is defined in version 0.1.0.

---

# 17. Validation Workflow

A provisional validation sequence is:

`Artifact`

↓

`Syntax Validation`

↓

`Schema Validation`

↓

`Grammar Validation`

↓

`Evidence / Provenance Review`

↓

`Domain Review`

↓

`Canon Review`

Failure at one stage should not be silently normalized by a later stage.

For example, a schema-valid Meaning annotation that exceeds its evidence remains invalid at the evidentiary-review layer.

---

# 18. Failure Is Informative

Validation failure is not automatically a defect in the underlying observation.

A failure may indicate:

- missing evidence;
- incomplete context;
- schema mismatch;
- unsupported interpretation;
- undefined operator behavior;
- incompatible comparison;
- unresolved uncertainty;
- a weakness in the current grammar itself.

The final possibility is important.

The validation framework exists to test the Language Atlas, not merely to force data to conform to it.

A recurring valid observation that cannot be represented cleanly may indicate that the grammar should change.

---

# 19. Validator Discipline

Automated validators should prefer explicit failure over silent repair.

A validator should not:

- invent missing values;
- assign Meaning;
- infer communicative intent;
- change evidentiary states;
- discard uncertainty;
- create alignment criteria;
- rewrite provenance;
- silently repair a malformed analytical claim.

A tool may propose a correction separately.

The original failure should remain visible.

---

# 20. Review Checklist

The primary human-readable checklist is:

`starter-checks.md`

It currently covers:

- structure,
- provenance,
- observation,
- CEU identity,
- Context Envelope,
- observation/interpretation boundary,
- Structural Profile grammar,
- Meaning,
- Signal Condition,
- uncertainty,
- transitions,
- operators,
- comparison,
- revision,
- domain boundary tests,
- derived interactions,
- schema validation,
- examples,
- lineage,
- canon alignment.

The checklist should be audited whenever the grammar materially changes.

---

# 21. Validation Success

A validation pass means only that the artifact passed the checks actually performed.

For example:

### Schema pass

Means:

> The artifact conforms to the declared machine-readable structure.

It does not mean:

> The interpretation is true.

### Grammar pass

Means:

> The artifact obeys the declared Language Atlas analytical rules.

It does not mean:

> The grammar itself is scientifically validated.

### Domain-review pass

Means:

> The artifact survived the specified domain review.

It should identify what review occurred rather than implying universal acceptance.

Validation status should therefore remain specific about its scope.

---

# 22. Current Validation Principles

The validation layer currently adopts these working principles:

**Validate structure without pretending to validate truth.**

**Preserve provenance through every transformation.**

**Preserve uncertainty unless evidence justifies changing it.**

**Reject unsupported promotion from inference to observation.**

**Reject forced completion of unknown values.**

**Require declared alignment before comparison.**

**Keep derived values distinguishable from observations.**

**Treat invalid cases as useful tests of the grammar.**

**Allow the grammar itself to fail a boundary test.**

**Unknown remains a valid result.**

---

# 23. Current Limitations

The validation framework is still provisional.

It does not yet provide complete automated enforcement for:

- grammar transition sequences;
- provenance-chain integrity;
- semantic claim adequacy;
- uncertainty propagation;
- Resonance semantics;
- domain-specific CEU qualification;
- cross-domain alignment quality;
- scientific validity;
- canon consistency.

Some of these may later become machine-testable.

Others require human or domain-specific review by design.

---

# 24. Review Requirement

Before the validation framework moves beyond provisional status, review should verify:

1. consistency with `grammar.md`;
2. consistency with `scoring-rubric.md`;
3. consistency with `module.json`;
4. operator-schema correctness;
5. valid-example conformance;
6. invalid-case coverage;
7. missing-state behavior;
8. uncertainty handling;
9. provenance behavior;
10. animal-communication boundary behavior;
11. human-language boundary behavior;
12. programming and symbolic-system boundary behavior;
13. optional interaction-layer behavior;
14. lineage consistency;
15. broader TriadicFrameworks canon alignment.

Material changes should be recorded in `LINEAGE.md`.
