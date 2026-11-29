---
module: language-atlas
document: starter-checks
status: provisional
version: 0.1.0
canonical: false
---

# Language Atlas — Validation Checklist

> **Status:** Provisional review checklist.  
> Passing this checklist does not by itself make the Language Atlas canonical.

This checklist tests the Language Atlas against its current grammar, annotation rubric, schemas, validation fixtures, evidentiary boundaries, domain boundaries, and lineage.

A checkmark means that the specific condition was examined and satisfied.

It does not establish:

- scientific validity;
- semantic truth;
- communicative intent;
- complete translation equivalence;
- cross-domain equivalence;
- canonical status.

Validation should fail visibly rather than silently repair unsupported analytical claims.

---

# 1. Module Structure

- [ ] `README.md` exists and describes the current module.
- [ ] `grammar.md` defines the current working grammar.
- [ ] `scoring-rubric.md` defines annotation and scoring behavior.
- [ ] `module.json` is valid JSON.
- [ ] `LINEAGE.md` records material conceptual changes.
- [ ] `l_Source.md` remains identifiable as historical source material.
- [ ] Canonical CEU and Context Envelope schemas exist.
- [ ] All seven operator output schemas exist.
- [ ] All seven operator validation fixtures exist.
- [ ] `invalid-cases.md` documents negative cases.
- [ ] Referenced module paths resolve to their intended resources.
- [ ] Provisional and experimental artifacts remain clearly identified.

---

# 2. Historical Source Integrity

- [ ] `l_Source.md` remains recognizable as the historical source.
- [ ] Historical claims are not silently promoted to current claims.
- [ ] Historical terminology remains distinguishable from current terminology.
- [ ] Significant conceptual changes are documented in `LINEAGE.md`.
- [ ] Rejected ideas are identified as rejected where relevant.
- [ ] Generalized ideas are identified as generalized.
- [ ] Constrained ideas are identified as constrained.
- [ ] Historical dimensional claims are not inherited without renewed justification.
- [ ] Current documents do not retroactively rewrite the historical source.

---

# 3. Core Processing Grammar

The current provisional sequence is:

`Source → Observation → CEU → Context Envelope → Structural Profile → Interpretation → Comparison → Revision`

- [ ] Every grammar object has a defined role.
- [ ] The object sequence is consistent across module documentation.
- [ ] Processing may stop before the final stage.
- [ ] Incomplete processing does not require fabricated information.
- [ ] Unknown and unresolved outcomes are valid.
- [ ] Newly introduced information can be distinguished from inherited information.
- [ ] Downstream processing does not silently rewrite upstream evidence.

---

# 4. Source

- [ ] Source establishes provenance rather than Interpretation.
- [ ] Direct and secondary sources can be distinguished.
- [ ] Synthetic sources can be identified.
- [ ] Relevant transformations can be recorded.
- [ ] Relevant source limitations can be represented.
- [ ] Unknown source properties can remain unknown.

### Invariant

- [ ] `Source ≠ Interpretation`

---

# 5. Observation

- [ ] Observation remains distinct from Interpretation.
- [ ] Observation records available evidence before semantic claims.
- [ ] Observation references at least one Source.
- [ ] Acquisition method can be recorded.
- [ ] Observer can be represented when known.
- [ ] Instrument can be represented when applicable.
- [ ] Temporal conditions can be represented.
- [ ] Environmental conditions can be represented.
- [ ] Observed elements can be represented before CEU identification.
- [ ] Transformations can be recorded.
- [ ] Possible information loss during transformation can be recorded.
- [ ] Known limitations can be retained.
- [ ] Uncertainty can be represented.
- [ ] Interpretation is not embedded as an Observation property.
- [ ] Later analysis does not rewrite the original Observation.

### Invariants

- [ ] `Observation ≠ Interpretation`
- [ ] `Observation ≠ Meaning`

---

# 6. Communicative Expression Unit

The canonical CEU contract is defined by:

`schema/expression-unit.schema.json`

- [ ] Every CEU has a stable `ceu_id`.
- [ ] Every CEU references at least one supporting Observation.
- [ ] CEU type remains extensible rather than universally enumerated.
- [ ] Representation is structured rather than flattened.
- [ ] Representation can identify whether it is the original Expression.
- [ ] Representation transformations can be documented.
- [ ] CEU modalities can be represented.
- [ ] CEU boundaries can be documented.
- [ ] CEU provenance can be represented.
- [ ] CEU uncertainty can be represented.
- [ ] Meaning is represented as an evidence-qualified claim.
- [ ] Communicative intent is represented as an evidence-qualified claim.
- [ ] Unknown Meaning uses `value: null`.
- [ ] Unknown communicative intent uses `value: null`.
- [ ] CEU qualification does not require proven Meaning.
- [ ] CEU qualification does not require proven communicative intent.

### Invariants

- [ ] `CEU ≠ Human Word`
- [ ] `CEU ≠ Proven Communication`
- [ ] `CEU ≠ Proven Meaning`
- [ ] `Expression ≠ Representation`

---

# 7. Context Envelope

The canonical Context Envelope contract is defined by:

`schema/observation-context.schema.json`

- [ ] Every Context Envelope has a stable `context_id`.
- [ ] Context references applicable Observations.
- [ ] Context references applicable CEUs.
- [ ] Context scope is explicitly represented.
- [ ] Context fields may carry evidentiary status.
- [ ] Source or producer can be represented.
- [ ] Observer can be represented.
- [ ] Recipient can remain unknown.
- [ ] Audience can remain unknown.
- [ ] Affected system can be represented without implying recipient status.
- [ ] Species can be represented where relevant.
- [ ] Linguistic context can be represented.
- [ ] Cultural context can be represented.
- [ ] Computational context can be represented.
- [ ] Location can be represented.
- [ ] Temporal context can be represented.
- [ ] Channel can be represented.
- [ ] Modality can be represented.
- [ ] Environment can be represented.
- [ ] Surrounding expressions can be represented.
- [ ] Prior interactions can be represented.
- [ ] Experimental conditions can be represented.
- [ ] Observer effects can be represented.
- [ ] Observed context remains separate from inferred context.
- [ ] Unknown contextual values use `value: null`.
- [ ] Provenance can be retained.
- [ ] Uncertainty can be retained.
- [ ] Material context changes do not silently rewrite earlier context.

### Invariant

- [ ] `Same CEU + Different Context → Potentially Different Profile`

---

# 8. Knowledge-State Semantics

Validate the distinction:

`Unknown ≠ Absent ≠ Zero ≠ Not Applicable ≠ Not Evaluated`

- [ ] Unknown means available evidence is insufficient.
- [ ] Absent means evidence supports absence within scope.
- [ ] Zero is used only where an explicit quantitative scale applies.
- [ ] Not applicable means the property does not meaningfully apply.
- [ ] Not evaluated means evaluation has not occurred.
- [ ] Unknown is not represented as the literal property value `"unknown"` where the schema defines epistemic state separately.
- [ ] Unknown is not silently converted to zero.
- [ ] Not evaluated is not silently converted to absent.
- [ ] Missing values are not fabricated for completeness.

---

# 9. Evidentiary States

Current evidentiary states are:

- observed;
- assigned;
- inferred;
- derived;
- unknown;
- not applicable;
- not evaluated.

Validate that:

- [ ] Observed values require observational support.
- [ ] Assigned values can identify their classification basis.
- [ ] Inferred values remain distinguishable from observed values.
- [ ] Derived values remain distinguishable from primary values.
- [ ] Derived values remain traceable to inputs and method.
- [ ] Unknown remains legal.
- [ ] Not applicable remains legal.
- [ ] Not evaluated remains legal.
- [ ] Downstream operators do not silently strengthen evidentiary status.

---

# 10. Structural Profile Shape

A Structural Profile contains:

`Semantic Orientation = Being | Knowing | Meaning`

`Realization Structure = Expression | Representation | Relation`

`Signal Condition = Clarity | Noise | Resonance`

- [ ] Structural Profile has a stable `profile_id`.
- [ ] Profile references applicable CEUs.
- [ ] Profile references applicable Context Envelopes.
- [ ] All nine axis slots are structurally represented.
- [ ] All nine axes need not contain substantive values.
- [ ] Every substantive annotation has an evidentiary state.
- [ ] Annotation basis can be retained.
- [ ] Supporting evidence can be retained.
- [ ] Method can be retained.
- [ ] Uncertainty can be retained.
- [ ] Profile provenance can be retained.
- [ ] Profile-level limitations can be represented.

### Completeness principle

- [ ] `Incomplete but explicit > complete but fabricated`

---

# 11. Being

- [ ] Being concerns identity, existence, presence, state, or condition.
- [ ] Being remains evidence-bound.
- [ ] Unsupported entities are not manufactured.
- [ ] Being does not silently substitute for Meaning.
- [ ] Being may remain unknown or unevaluated.

---

# 12. Knowing

- [ ] Knowing concerns information, distinction, recognition, evidence, or epistemic relationship.
- [ ] Knowing does not automatically imply consciousness.
- [ ] Knowing does not automatically imply subjective awareness.
- [ ] Knowing does not automatically imply belief.
- [ ] Knowing does not automatically imply comprehension.
- [ ] Computational information structure is not presented as proof of machine consciousness.

---

# 13. Meaning

- [ ] Meaning remains context-bound.
- [ ] Conventional Meaning can be represented.
- [ ] Formal Meaning can be represented.
- [ ] Contextual Meaning can be represented.
- [ ] Inferred Meaning remains identifiable as inferred.
- [ ] Disputed Meaning can remain disputed.
- [ ] Unknown Meaning can remain unknown.
- [ ] Observed response does not automatically establish Meaning.
- [ ] Translation does not automatically establish semantic identity.
- [ ] Correlation does not automatically establish Meaning.
- [ ] Meaning claims do not exceed supporting evidence.

### Invariant

- [ ] `Observed Response ≠ Proven Meaning`

---

# 14. Expression, Representation, and Relation

## Expression

- [ ] Expression records realization rather than presumed Meaning.
- [ ] Multiple modalities can be represented.
- [ ] Expression remains distinguishable from later representations.

## Representation

- [ ] Representation remains traceable toward its source where possible.
- [ ] Transcription remains distinct from source Expression.
- [ ] Translation remains distinct from source Expression.
- [ ] Recording remains distinct from original event.
- [ ] Transformation and information loss can be represented.

## Relation

- [ ] Sequence can be represented.
- [ ] Temporal Relation can be represented.
- [ ] Dependency can be represented.
- [ ] Grammar or syntax can be represented where appropriate.
- [ ] Response Relation can be represented.
- [ ] Structural Relation does not automatically establish semantic Relation.

### Invariants

- [ ] `Expression ≠ Representation`
- [ ] `Representation ≠ Meaning`

---

# 15. Clarity

- [ ] Clarity identifies what is being evaluated.
- [ ] Clarity remains context-dependent.
- [ ] Signal clarity can be distinguished from representational clarity.
- [ ] Representational clarity can be distinguished from interpretive clarity.
- [ ] Ambiguity can be retained.
- [ ] Clarity does not establish correctness.

---

# 16. Noise

- [ ] Noise may identify physical interference.
- [ ] Noise may identify environmental interference.
- [ ] Noise may identify observational or instrumental interference.
- [ ] Noise may identify representational loss.
- [ ] Noise may identify transcriptional or translational loss.
- [ ] Noise may identify interpretive ambiguity.
- [ ] Noise does not establish absence of communication.
- [ ] Low Noise does not establish correct interpretation.

---

# 17. Resonance

Resonance remains explicitly provisional.

- [ ] Substantive Resonance annotations declare a relationship type.
- [ ] Substantive Resonance annotations describe the relationship.
- [ ] Structural correspondence can be represented.
- [ ] Temporal coordination can be represented.
- [ ] Repeated response can be represented.
- [ ] Behavioral response can be represented.
- [ ] Pattern reinforcement can be represented.
- [ ] Contextual correspondence can be represented.
- [ ] Candidate Resonance types are not automatically treated as equivalent.
- [ ] Resonance does not silently replace Meaning.
- [ ] Resonance is not an undefined measure of importance.
- [ ] Resonance is not an undefined emotional-impact score.
- [ ] Resonance is not automatically equivalent to successful communication.
- [ ] Resonance may remain not evaluated.

---

# 18. Numerical Scoring

- [ ] Annotation remains the primary evaluation mechanism.
- [ ] Numerical scoring remains optional.
- [ ] Numerical values require a declared scale.
- [ ] Numerical values require a declared method.
- [ ] Scale meaning is explicitly defined.
- [ ] Units can be represented where applicable.
- [ ] Decimal precision is not treated as evidence of scientific precision.
- [ ] Domain-specific scales do not silently redefine general axes.

### Invariants

- [ ] `Annotation ≠ Measurement`
- [ ] `Number ≠ Measurement merely because it has decimals`
- [ ] `No score without a defined scale`

---

# 19. Provenance

Target conceptual chain:

`Interpretation → Profile → Context → CEU → Observation → Source`

- [ ] Observation traces toward Source.
- [ ] CEU traces toward Observation.
- [ ] Context traces toward Observation and CEU.
- [ ] Profile traces toward CEU, Context, and Observation.
- [ ] Interpretation traces toward Observation, CEU, Context, and applicable Profile.
- [ ] Comparison identifies the artifacts compared.
- [ ] Revision identifies prior artifact state and revision evidence.
- [ ] Derived values identify supporting inputs.
- [ ] Known provenance gaps remain explicit.

---

# 20. Uncertainty

- [ ] Observation uncertainty can be represented.
- [ ] CEU uncertainty can be represented.
- [ ] Context uncertainty can be represented.
- [ ] Annotation uncertainty can be represented.
- [ ] Profile uncertainty can be represented.
- [ ] Interpretation uncertainty can be represented.
- [ ] Comparison uncertainty can be represented.
- [ ] Revision uncertainty can be represented.
- [ ] Conflicting evidence can remain visible.
- [ ] Alternative interpretations may retain separate uncertainty.
- [ ] Downstream operations do not silently discard uncertainty.
- [ ] Changes in uncertainty have an identifiable basis.

### Invariant

- [ ] `Uncertain Input → Derived Result carrying relevant uncertainty`

---

# 21. `observe`

Expected transition:

`Source --observe→ Observation`

- [ ] Source input is identified.
- [ ] Observation output has stable identity.
- [ ] Source linkage is preserved.
- [ ] Acquisition is structured.
- [ ] Observed elements can remain pre-CEU.
- [ ] Transformations can be represented.
- [ ] Limitations can be represented.
- [ ] Provenance is required.
- [ ] Uncertainty is required.
- [ ] Meaning is not manufactured.
- [ ] Communicative intent is not manufactured.
- [ ] Interpretation is not embedded into Observation.
- [ ] Valid fixture conforms to the current output contract.
- [ ] Invalid cases document prohibited behavior.

---

# 22. `identify`

Expected transition:

`Observation --identify→ CEU`

- [ ] Output delegates to the canonical CEU schema.
- [ ] CEU has stable identity.
- [ ] CEU references supporting Observation.
- [ ] Representation is structured.
- [ ] CEU boundary can be documented.
- [ ] Meaning can remain unknown.
- [ ] Communicative intent can remain unknown.
- [ ] CEU provenance is retained.
- [ ] CEU uncertainty is retained.
- [ ] Identification does not establish communication.
- [ ] Identification does not establish Meaning.
- [ ] Valid fixture conforms to the current output contract.
- [ ] Invalid cases document prohibited behavior.

---

# 23. `contextualize`

Expected transition:

`Observation + CEU --contextualize→ Context Envelope`

- [ ] Output delegates to the canonical Context Envelope schema.
- [ ] Observation linkage is retained.
- [ ] CEU linkage is retained.
- [ ] Context scope is explicit.
- [ ] Observed and inferred context remain distinct.
- [ ] Unknown recipient remains legal.
- [ ] Affected system does not imply intended recipient.
- [ ] Provenance is retained.
- [ ] Uncertainty is retained.
- [ ] Valid fixture conforms to the current output contract.
- [ ] Invalid cases document prohibited behavior.

---

# 24. `profile`

Expected transition:

`CEU + Context Envelope + Evidence --profile→ Structural Profile`

- [ ] Output contains stable Profile identity.
- [ ] CEU linkage is explicit.
- [ ] Context linkage is explicit.
- [ ] Nine axis slots remain stable.
- [ ] Unknown uses null value where required.
- [ ] Not-evaluated uses null value where required.
- [ ] Assigned values can identify basis.
- [ ] Inferred values can identify basis.
- [ ] Derived values require method and evidence.
- [ ] Numerical values require scale and method.
- [ ] Resonance receives additional structural safeguards.
- [ ] Provenance is retained.
- [ ] Uncertainty is retained.
- [ ] Unsupported axes are not artificially populated.
- [ ] Valid fixture conforms to the current output contract.
- [ ] Invalid cases document prohibited behavior.

---

# 25. `interpret`

Expected transition:

`Observation + CEU + Context + Profile --interpret→ Interpretation`

- [ ] Interpretation has stable identity.
- [ ] Supporting Observations are explicit.
- [ ] CEUs are explicit.
- [ ] Context Envelopes are explicit.
- [ ] Profiles can be explicitly linked.
- [ ] Meaning is evidence-qualified.
- [ ] Communicative intent is evidence-qualified.
- [ ] Interpretive Meaning/intent are not marked observed.
- [ ] Unknown Meaning uses null value.
- [ ] Unknown intent uses null value.
- [ ] Assumptions can be recorded.
- [ ] Alternative interpretations can coexist.
- [ ] Counterevidence can be recorded.
- [ ] Provenance is required.
- [ ] Uncertainty is required.
- [ ] Interpretation does not rewrite Observation.
- [ ] Valid fixture conforms to the current output contract.
- [ ] Invalid cases document prohibited behavior.

---

# 26. `compare`

Expected transition:

`Compatible Artifacts + Alignment Criteria --compare→ Comparison`

- [ ] Comparison has stable identity.
- [ ] At least two compared artifacts are identified.
- [ ] Artifact types are identified.
- [ ] Artifact contexts can be identified.
- [ ] Artifact domains can be identified.
- [ ] At least one alignment criterion is declared.
- [ ] Alignment basis is declared.
- [ ] Aligned properties are evidence-qualified.
- [ ] Differences are evidence-qualified.
- [ ] Non-comparable properties can remain non-comparable.
- [ ] Unresolved properties can remain unresolved.
- [ ] Semantic equivalence is represented as an evidence-qualified assessment.
- [ ] `established` semantic equivalence requires basis and supporting evidence.
- [ ] Structural similarity alone does not establish semantic equivalence.
- [ ] Missing values are not fabricated for symmetry.
- [ ] Provenance is required.
- [ ] Uncertainty is required.
- [ ] Valid fixture conforms to the current output contract.
- [ ] Invalid cases document prohibited behavior.

### Invariant

- [ ] `Structural Similarity ≠ Semantic Equivalence`

---

# 27. `revise`

Expected transition:

`Existing Analytical Artifact + Evidence --revise→ Revised Artifact + Lineage`

- [ ] Revision has stable identity.
- [ ] Revision target is identified.
- [ ] Target artifact type is identified.
- [ ] Superseded artifacts are identified.
- [ ] Previous state is retained.
- [ ] Revised state is retained.
- [ ] Explicit changes are recorded.
- [ ] Change type is declared.
- [ ] Reason for each material change can be represented.
- [ ] Revision evidence is explicit.
- [ ] Overall revision reason is explicit.
- [ ] Revision status is explicit.
- [ ] Original Observation preservation is asserted.
- [ ] Provenance is required.
- [ ] Uncertainty is required.
- [ ] Promotion to `observed` requires supporting evidence.
- [ ] Revision does not erase prior analytical state.
- [ ] Revision does not rewrite historical Observation.
- [ ] Valid fixture conforms to the current output contract.
- [ ] Invalid cases document prohibited behavior.

### Invariant

- [ ] `Revision ≠ Erasure`

---

# 28. Operator Fixture Integration

For each valid fixture:

- [ ] `$schema` resolves to `schema/operator-example.schema.json`.
- [ ] `example_id` follows the validation identifier convention.
- [ ] Operator is recognized.
- [ ] Input conforms to the current fixture input contract.
- [ ] Output resolves through the appropriate standalone output schema.
- [ ] Validation assertions match the operator invariant.
- [ ] Fixture is explicitly synthetic.
- [ ] Fixture does not claim scientific evidence.
- [ ] Provenance is internally coherent.
- [ ] Referenced identifiers are internally coherent.
- [ ] Uncertainty is retained.
- [ ] No undocumented grammar construct is introduced.

---

# 29. Operator Input Normalization Review

The current fixture envelope still contains several early simplified input contracts.

Review whether to promote or normalize:

- [ ] `observe.input.source` against a standalone Source schema.
- [ ] `identify.input.observed_element` against a structured observed-element contract.
- [ ] `contextualize.input` against Observation and CEU references.
- [ ] `profile.input` to include explicit evidence references.
- [ ] `interpret.input` to optionally or explicitly include `profile_id`.
- [ ] `compare.input` to use richer artifact references rather than minimal CEU/modality objects.
- [ ] `revise.input.revision_evidence` to use the richer revision-evidence structure.

Until reviewed, these remain known integration gaps rather than hidden assumptions.

---

# 30. Canonical Schema Reuse

- [ ] `identify-output.schema.json` references `expression-unit.schema.json`.
- [ ] `contextualize-output.schema.json` references `observation-context.schema.json`.
- [ ] Operator schemas do not maintain weaker duplicate definitions where a canonical contract exists.
- [ ] Future canonical object schemas are reused rather than copied into operator schemas.
- [ ] `$ref` paths resolve from the referring schema's location.
- [ ] Schema reuse does not create circular references unintentionally.

---

# 31. Candidate Canonical Schemas

Review whether the following grammar objects should receive standalone reusable schemas:

- [ ] Source
- [ ] Observation
- [ ] Structural Profile
- [ ] Interpretation
- [ ] Comparison
- [ ] Revision
- [ ] Provenance
- [ ] Uncertainty
- [ ] Annotation

This is a normalization question, not a requirement for the current module to function.

---

# 32. Animal Communication Boundary Test

- [ ] Animal signals can be represented without human translation.
- [ ] Vocalizations can remain semantically unknown.
- [ ] Gestures can remain semantically unknown.
- [ ] Posture can remain semantically unknown.
- [ ] Chemical signals can be represented.
- [ ] Tactile signals can be represented.
- [ ] Multimodal events can be represented.
- [ ] Behavioral response remains distinct from Meaning.
- [ ] Intended recipient remains unknown unless supported.
- [ ] Communicative intent remains unknown unless supported.
- [ ] Species-specific Context can be retained.
- [ ] Habituation can be represented.
- [ ] Conditioning can be represented.
- [ ] Observer effects can be represented.
- [ ] Researcher effects can be represented.
- [ ] Anthropomorphic Interpretation is not represented as Observation.
- [ ] Unknown communicative function remains valid.

### Boundaries

- [ ] `Observed Signal ≠ Human Translation`
- [ ] `Observed Response ≠ Proven Meaning`
- [ ] `Correlation ≠ Proven Communicative Intent`
- [ ] `Human Interpretation ≠ Animal Experience`

---

# 33. Human-Language Boundary Test

- [ ] Spoken Expression can be represented.
- [ ] Signed Expression can be represented.
- [ ] Written Representation can be represented.
- [ ] Transcription remains distinct from source Expression.
- [ ] Translation remains distinct from source Expression.
- [ ] Conventional semantics can support stronger annotation when justified.
- [ ] Conventional Meaning remains distinct from pragmatic intent.
- [ ] Grammar can be represented as Relation where appropriate.
- [ ] Cultural Context can be retained.
- [ ] Pragmatic Context can be retained.
- [ ] Ambiguity can remain unresolved.
- [ ] Polysemy does not require forced resolution.
- [ ] Speaker intent is not inferred solely from conventional sentence Meaning.

### Boundaries

- [ ] `Source Expression ≠ Transcription`
- [ ] `Source Expression ≠ Translation`
- [ ] `Transcription ≠ Translation`
- [ ] `Conventional Meaning ≠ Proven Pragmatic Intent`

---

# 34. Programming and Symbolic-System Boundary Test

- [ ] Tokens can function as CEUs where appropriate.
- [ ] Symbols can function as CEUs where appropriate.
- [ ] Syntax can be represented.
- [ ] Formal semantics can be represented where defined.
- [ ] Execution behavior remains distinguishable from formal semantics.
- [ ] Documentation remains distinguishable from execution.
- [ ] Human interpretation remains distinguishable from formal semantics.
- [ ] Programmer intent is not inferred solely from code behavior.
- [ ] Knowing does not imply machine consciousness.
- [ ] Similar surface syntax does not establish identical semantics across formal languages.
- [ ] Structural comparison with natural communication does not imply equivalence.

### Boundaries

- [ ] `Execution Behavior ≠ Human Intent`
- [ ] `Shared Structure ≠ Shared Kind`

---

# 35. Domain Examples

- [ ] `animal-communication-example.json` exists.
- [ ] Animal example is explicitly synthetic.
- [ ] Animal example leaves Meaning and intent unresolved where unsupported.
- [ ] `human-language-example.json` exists.
- [ ] Human example is explicitly synthetic.
- [ ] Human example distinguishes conventional Meaning from pragmatic intent.
- [ ] `programming-language-example.json` exists.
- [ ] Programming example is explicitly synthetic.
- [ ] Programming example distinguishes formal semantics from programmer intent.
- [ ] Examples use the same general grammar without claiming domain equivalence.
- [ ] Examples demonstrate domain-specific evidentiary strength.
- [ ] Examples preserve provenance and uncertainty.
- [ ] Examples leave the optional derived interaction layer unused while no canonical operation exists.

---

# 36. Cross-Domain Comparison

- [ ] Compared domains are identified.
- [ ] Alignment criteria are declared.
- [ ] Definitions are compatible or differences are documented.
- [ ] Context differences are retained.
- [ ] Non-comparable properties can remain non-comparable.
- [ ] Shared labels do not establish shared Meaning.
- [ ] Shared structure does not establish shared cognition.
- [ ] Shared structure does not establish shared mechanism.
- [ ] Shared structure does not establish shared origin.
- [ ] Shared structure does not establish shared ontology.
- [ ] Comparison refusal remains a valid result.

### Invariants

- [ ] `Shared Annotation ≠ Shared Meaning`
- [ ] `Shared Grammar ≠ Shared Kind`

---

# 37. Optional 27-Cell Interaction Layer

Proposed structure:

`Semantic Orientation ⊗ Realization Structure ⊗ Signal Condition`

Maximum candidate cells:

`3 × 3 × 3 = 27`

- [ ] Layer remains optional.
- [ ] Layer remains derived.
- [ ] No canonical interaction operation is currently claimed.
- [ ] No arbitrary multiplication is assumed.
- [ ] No arbitrary averaging is assumed.
- [ ] Primary annotations remain distinct from derived cells.
- [ ] Every future cell must identify its three source annotations.
- [ ] Every future cell must identify its interaction operation.
- [ ] Relevant uncertainty must propagate.
- [ ] Derived cells must not be presented as direct Observation.
- [ ] Omission of the layer does not invalidate a Structural Profile.
- [ ] Domain examples do not populate the layer prematurely.

### Invariant

- [ ] `27 Interaction Cells ≠ 27 Observed Dimensions`

---

# 38. JSON Schema Integrity

- [ ] Every schema is valid JSON.
- [ ] Every schema declares JSON Schema Draft 2020-12 where intended.
- [ ] Every `$id` is syntactically coherent.
- [ ] `$id` namespace consistently uses `https://www.triadicframeworks.org`.
- [ ] No schema contains accidental formatting corruption.
- [ ] Relative `$ref` values resolve correctly.
- [ ] `additionalProperties` behavior is deliberate.
- [ ] Conditional rules behave as intended.
- [ ] Unknown/null conditions behave as intended.
- [ ] Numeric-scale conditions behave as intended.
- [ ] Derived-value conditions behave as intended.
- [ ] Resonance conditions behave as intended.
- [ ] Semantic-equivalence conditions behave as intended.
- [ ] Revision evidentiary-promotion conditions behave as intended.

---

# 39. Automated Fixture Validation

Execute automated validation for:

- [ ] `observe.valid.json`
- [ ] `identify.valid.json`
- [ ] `contextualize.valid.json`
- [ ] `profile.valid.json`
- [ ] `interpret.valid.json`
- [ ] `compare.valid.json`
- [ ] `revise.valid.json`

For each:

- [ ] fixture parses as JSON;
- [ ] root fixture schema resolves;
- [ ] operator branch is selected correctly;
- [ ] standalone output `$ref` resolves;
- [ ] output validates;
- [ ] validation assertions validate;
- [ ] no unintended schema errors remain.

No fixture should be marked complete until it has actually been executed against the schemas.

---

# 40. Negative Validation Coverage

- [ ] Every operator has at least one documented invalid case.
- [ ] Schema-level invalid cases are distinguishable from evidentiary invalid cases.
- [ ] Grammar violations are distinguishable from domain violations.
- [ ] Missing-field negative cases are represented.
- [ ] Invalid evidentiary-state cases are represented.
- [ ] Incorrect unknown/null cases are represented.
- [ ] Missing-provenance cases are represented.
- [ ] Unsupported state-promotion cases are represented.
- [ ] Comparison-without-alignment case is represented.
- [ ] Resonance-without-defined-relationship case is represented.
- [ ] Revision-by-erasure case is represented.
- [ ] Future machine-readable negative fixtures are tracked as a validation enhancement.

---

# 41. Automated Validation Boundary

Verify that automated validation is not claimed to establish:

- [ ] truth;
- [ ] scientific validity;
- [ ] communicative intent;
- [ ] animal semantic Meaning;
- [ ] complete translation equivalence;
- [ ] correctness of pragmatic interpretation;
- [ ] programmer intent;
- [ ] machine consciousness;
- [ ] scientific validity of Resonance;
- [ ] semantic equivalence solely from schema conformance;
- [ ] canonical status.

### Invariants

- [ ] `Schema Conformance ≠ Evidentiary Adequacy`
- [ ] `Structural Validation ≠ Scientific Validation`

---

# 42. Validator Discipline

An automated validator must not silently:

- [ ] invent missing values;
- [ ] assign Meaning;
- [ ] infer communicative intent;
- [ ] change evidentiary state;
- [ ] discard uncertainty;
- [ ] invent alignment criteria;
- [ ] rewrite provenance;
- [ ] promote inferred Context to observed Context;
- [ ] populate the 27-cell layer;
- [ ] repair an invalid analytical claim without exposing the original failure.

When repair assistance is offered:

- [ ] the proposed repair remains distinguishable from the submitted artifact;
- [ ] the original failure remains visible.

---

# 43. Validation Failure as Feedback

- [ ] Failure may indicate missing evidence.
- [ ] Failure may indicate missing Context.
- [ ] Failure may indicate schema mismatch.
- [ ] Failure may indicate unsupported Interpretation.
- [ ] Failure may indicate invalid operator behavior.
- [ ] Failure may indicate incompatible comparison.
- [ ] Failure may indicate unresolved uncertainty.
- [ ] Failure may indicate schema drift.
- [ ] Failure may indicate a weakness in the grammar.
- [ ] Recurring legitimate failures are reviewed as possible grammar defects rather than automatically classified as bad data.

---

# 44. Cross-Document Consistency

- [ ] `README.md` terminology matches `grammar.md`.
- [ ] `scoring-rubric.md` matches the current axis definitions.
- [ ] `module.json` lists the current operators.
- [ ] `module.json` lists the current axes.
- [ ] `module.json` resource paths match repository structure.
- [ ] `LINEAGE.md` accurately explains major conceptual changes.
- [ ] Validation documentation does not contradict the grammar.
- [ ] Operator schemas do not silently redefine canonical CEU or Context contracts.
- [ ] Domain examples use current terminology.
- [ ] Validation fixtures use current terminology.
- [ ] Historical terminology remains distinguishable from the current specification.

---

# 45. Open Normalization Questions

Before final review, explicitly decide:

- [ ] Should Source receive a canonical standalone schema?
- [ ] Should Observation receive a canonical standalone schema?
- [ ] Should Structural Profile receive a canonical standalone schema?
- [ ] Should Interpretation receive a canonical standalone schema?
- [ ] Should Comparison receive a canonical standalone schema?
- [ ] Should Revision receive a canonical standalone schema?
- [ ] Should Provenance become a shared reusable schema?
- [ ] Should Uncertainty become a shared reusable schema?
- [ ] Should Annotation become a shared reusable schema?
- [ ] Should operator inputs receive standalone schemas?
- [ ] Should the fixture envelope reference canonical input schemas?
- [ ] Should common identifier definitions be centralized?

These are normalization decisions, not evidence that the present contracts are invalid.

---

# 46. Open Grammar Questions

- [ ] Are Being, Knowing, and Meaning the correct Semantic Orientation terms?
- [ ] Should all nine axes survive final review?
- [ ] Is Resonance sufficiently operationalized to remain a primary axis?
- [ ] Should qualitative vocabularies be standardized for any axes?
- [ ] Should quantitative scales be standardized for any axes?
- [ ] How should uncertainty propagate formally?
- [ ] Should CEU qualification vary by domain?
- [ ] Should grammar transitions become machine-enforceable?
- [ ] What limits should govern cross-domain comparison?
- [ ] Should the 27-cell interaction layer survive?
- [ ] If retained, what operation defines an interaction cell?
- [ ] How should Language Atlas operators align with other TriadicFrameworks operators?

---

# 47. Canon Alignment

- [ ] Terminology is compared against current TriadicFrameworks canon.
- [ ] Reused canon terms retain established meaning or declare adaptation.
- [ ] Module-local terminology does not silently redefine established canon terms.
- [ ] Operator names are reviewed against other TriadicFrameworks operator systems.
- [ ] Observation remains distinct from Interpretation.
- [ ] Interpretation remains distinct from derivation.
- [ ] Derivation remains distinct from conclusion.
- [ ] Provenance expectations align with broader project practice.
- [ ] Uncertainty expectations align with broader project practice.
- [ ] Structural claims remain bounded by evidence.
- [ ] Experimental constructs remain labeled experimental.
- [ ] Provisional constructs remain labeled provisional.

---

# 48. Review Gate

Before the Language Atlas moves beyond provisional or experimental status:

- [ ] Module-structure review completed.
- [ ] Historical-source review completed.
- [ ] Grammar review completed.
- [ ] Terminology review completed.
- [ ] Invariant review completed.
- [ ] Scoring/annotation-rubric review completed.
- [ ] Canonical-object schema review completed.
- [ ] Operator-output schema review completed.
- [ ] Operator-input normalization review completed.
- [ ] JSON Schema validation completed.
- [ ] Valid-fixture validation completed.
- [ ] Negative-case review completed.
- [ ] Provenance review completed.
- [ ] Uncertainty review completed.
- [ ] Animal-communication boundary review completed.
- [ ] Human-language boundary review completed.
- [ ] Programming/symbolic-system boundary review completed.
- [ ] Cross-domain comparison review completed.
- [ ] Derived-interaction review completed.
- [ ] Lineage review completed.
- [ ] Canon-alignment review completed.
- [ ] Outstanding ambiguities are documented.
- [ ] Known limitations are documented.
- [ ] Open questions are resolved or explicitly carried forward.
- [ ] `module.json` status and maturity are deliberately reviewed.

---

# 49. Validation Principles

The current validation framework adopts:

**No annotation or score without context.**

**No score without a defined scale.**

**No interpretation without provenance.**

**No comparison without declared alignment criteria.**

**No derived value presented as direct observation.**

**No semantic claim beyond the available evidence.**

**No structural similarity presumed to establish semantic equivalence.**

**No forced completion of an incomplete profile.**

**No inference silently promoted to observation.**

**No uncertainty silently discarded.**

**No revision by erasure.**

**Unknown remains a valid result.**

---

# 50. Current Checklist Status

This checklist is itself provisional.

It should not be treated as evidence that the Language Atlas has passed review.

During the full review cycle, individual items should be marked complete only after the relevant artifact, schema, fixture, or behavior has actually been examined or tested.

A schema-valid artifact may still fail evidence review.

An evidence-supported artifact may expose a weakness in the grammar.

A recurring legitimate case that fails validation may indicate that the validator, schema, checklist, or grammar should change.

The purpose of validation is not to make the framework difficult to challenge.

The purpose is to make disagreement, failure, uncertainty, and revision **inspectable**.
