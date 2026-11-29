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

This checklist tests the current Language Atlas against its declared grammar, annotation rubric, schemas, examples, evidentiary boundaries, domain boundaries, and lineage.

A checkmark means that the specific condition was examined and satisfied.

It does not imply that:

- the entire module has been validated;
- an interpretation is scientifically established;
- a schema-valid claim is true;
- the grammar itself has been externally validated;
- a provisional construct has become canonical.

The checklist should be revisited whenever the grammar, rubric, schemas, or operator contracts materially change.

---

# 1. Module Structure

- [ ] `README.md` exists and describes the current module.
- [ ] `grammar.md` exists and defines the working grammar.
- [ ] `scoring-rubric.md` exists and defines annotation behavior.
- [ ] `module.json` is present and valid JSON.
- [ ] `LINEAGE.md` records material conceptual changes.
- [ ] `l_Source.md` remains identifiable as historical source material.
- [ ] Required schema files are present.
- [ ] Required validation files are present.
- [ ] Required example files are present.
- [ ] Referenced module paths resolve to their intended resources.
- [ ] Source, specification, example, validation, and historical artifacts are distinguishable.
- [ ] Provisional and experimental artifacts are clearly identified.

---

# 2. Historical Source Integrity

- [ ] `l_Source.md` remains recognizable as the historical source.
- [ ] Historical claims are not silently promoted to current module claims.
- [ ] Historical terminology is not silently treated as current terminology.
- [ ] Major changes from the source are documented in `LINEAGE.md`.
- [ ] Rejected ideas are distinguishable from revised ideas.
- [ ] Generalized ideas are identified as generalized.
- [ ] Constrained ideas are identified as constrained.
- [ ] Historical numerical or dimensional claims are not inherited without renewed justification.
- [ ] Current documents do not retroactively rewrite the historical source.

---

# 3. Core Grammar

The current provisional processing grammar is:

`Source → Observation → CEU → Context Envelope → Structural Profile → Interpretation → Comparison → Revision`

Validate that:

- [ ] Every grammar object has a defined role.
- [ ] The object sequence is consistent across `README.md`, `grammar.md`, and `module.json`.
- [ ] Processing may stop before the final stage.
- [ ] Incomplete processing does not require fabricated values.
- [ ] Unknown and unresolved results are permitted.
- [ ] Information introduced at each stage can be distinguished from inherited information.
- [ ] Downstream processing does not silently rewrite upstream evidence.

---

# 4. Source

- [ ] Source identifies provenance.
- [ ] Source does not establish interpretation merely by existing.
- [ ] Direct observation can be distinguished from secondary-source information.
- [ ] Synthetic sources can be explicitly identified as synthetic.
- [ ] Source transformations can be recorded.
- [ ] Relevant source limitations can be represented.
- [ ] Unknown source properties can remain unknown.

### Required invariant

- [ ] `Source ≠ Interpretation`

---

# 5. Observation

- [ ] Observation is explicitly distinguishable from Interpretation.
- [ ] Observation records available evidence before interpretive claims are applied.
- [ ] Observation method or acquisition procedure can be recorded.
- [ ] Observer or instrumentation information can be represented when relevant.
- [ ] Temporal conditions can be represented when relevant.
- [ ] Environmental conditions can be represented when relevant.
- [ ] Known transformations can be recorded.
- [ ] Observational limitations can be preserved.
- [ ] Unknown observational properties remain unknown rather than fabricated.
- [ ] Later interpretation does not overwrite the original Observation.

### Required invariant

- [ ] `Observation ≠ Meaning`

---

# 6. Communicative Expression Unit

- [ ] A CEU can be explicitly identified.
- [ ] Every CEU can carry a stable identifier.
- [ ] CEU identity can survive annotation and revision.
- [ ] CEUs are not restricted to human-language words.
- [ ] Vocalizations can be represented.
- [ ] Gestures can be represented.
- [ ] Posture can be represented.
- [ ] Symbols can be represented.
- [ ] Chemical or tactile signals can be represented where relevant.
- [ ] Computational tokens or instructions can be represented where appropriate.
- [ ] Sequences can be represented where appropriate.
- [ ] Multimodal events can be represented.
- [ ] CEU selection does not automatically establish semantic Meaning.
- [ ] CEU selection does not automatically establish communicative intent.
- [ ] CEU qualification remains methodological rather than evidentiary.

### Required invariants

- [ ] `CEU ≠ Human Word`
- [ ] `CEU ≠ Proven Communication`
- [ ] `CEU ≠ Proven Meaning`

---

# 7. Context Envelope

- [ ] Every contextualized CEU can reference a Context Envelope.
- [ ] Context scope can be explicitly declared.
- [ ] Source or producer can be represented when known.
- [ ] Observer can be represented when known.
- [ ] Recipient or audience can be represented when relevant.
- [ ] Affected system can be represented where appropriate.
- [ ] Species can be represented where relevant.
- [ ] Linguistic or cultural context can be represented.
- [ ] Computational context can be represented.
- [ ] Modality can be represented.
- [ ] Environment can be represented.
- [ ] Temporal context can be represented.
- [ ] Surrounding expressions or interactions can be represented where relevant.
- [ ] Observed context is distinguishable from inferred context.
- [ ] Unknown contextual properties remain unknown.
- [ ] Material context changes do not silently rewrite the original Context Envelope.

### Required invariant

- [ ] `Same CEU + Different Context → Potentially Different Profile`

---

# 8. Annotation State

The current grammar permits:

- observed,
- assigned,
- inferred,
- derived,
- unknown,
- not applicable,
- not evaluated.

Validate that:

- [ ] Every evidentiary-state term has a documented meaning.
- [ ] Observed values require observational support.
- [ ] Assigned values identify or permit declaration of a classification basis.
- [ ] Inferred values remain distinguishable from observed values.
- [ ] Derived values remain traceable to their inputs.
- [ ] Unknown remains a valid value state.
- [ ] Not applicable remains distinguishable from unknown.
- [ ] Not evaluated remains distinguishable from unknown.
- [ ] Evidentiary state is not silently changed by downstream operators.

---

# 9. Missing and Null-like States

Validate the distinction:

`Unknown ≠ Absent ≠ Zero ≠ Not Applicable ≠ Not Evaluated`

- [ ] Unknown represents insufficient evidence.
- [ ] Absent represents supported absence within scope.
- [ ] Zero is used only where an explicit quantitative scale exists.
- [ ] Not applicable indicates that the property does not meaningfully apply.
- [ ] Not evaluated indicates that evaluation has not occurred.
- [ ] Unknown is not silently converted to zero.
- [ ] Not evaluated is not silently converted to absent.
- [ ] Schema design permits these distinctions where required.
- [ ] Missing values are not fabricated merely to satisfy structural completeness.

---

# 10. Structural Profile

The current profile contains nine primary axes.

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

Validate that:

- [ ] The profile uses only axes defined by the current grammar.
- [ ] The nine axes are represented as primary annotations.
- [ ] The grammar does not automatically treat them as numerical dimensions.
- [ ] Every populated annotation has an evidentiary state.
- [ ] Every populated annotation can identify its basis where appropriate.
- [ ] Missing axes are permitted.
- [ ] Unknown axes are permitted.
- [ ] Not-evaluated axes are permitted.
- [ ] Derived interactions remain distinguishable from primary annotations.
- [ ] The three triads are not treated as interchangeable.

---

# 11. Being

- [ ] Being has a documented definition.
- [ ] Being concerns identity, existence, presence, state, or condition.
- [ ] Values remain evidence-bound.
- [ ] Unsupported entities are not manufactured.
- [ ] Being does not silently substitute for Meaning.
- [ ] Being can remain unknown where evidence is insufficient.

---

# 12. Knowing

- [ ] Knowing has a documented definition.
- [ ] Knowing concerns information, distinction, recognition, evidence, or epistemic relationship.
- [ ] Knowing does not automatically imply consciousness.
- [ ] Knowing does not automatically imply subjective awareness.
- [ ] Knowing does not automatically imply belief.
- [ ] Knowing does not automatically imply comprehension.
- [ ] Claims exceeding available evidence are identified as interpretations rather than observations.

---

# 13. Meaning

- [ ] Meaning has a documented definition.
- [ ] Meaning is evaluated within a declared context.
- [ ] Conventional Meaning can be distinguished from inferred Meaning.
- [ ] Formal Meaning can be distinguished where appropriate.
- [ ] Contextual Meaning can be represented.
- [ ] Disputed Meaning can be represented.
- [ ] Unknown Meaning can be represented.
- [ ] Alternative interpretations can coexist.
- [ ] Observed response is not automatically treated as proof of Meaning.
- [ ] Translation is not automatically treated as semantic identity.
- [ ] Correlation is not automatically treated as proven Meaning.
- [ ] Meaning claims do not exceed supporting evidence.

### Required invariant

- [ ] `Observed Response ≠ Proven Meaning`

---

# 14. Expression

- [ ] Expression has a documented definition.
- [ ] Expression records realization rather than presumed Meaning.
- [ ] Acoustic expression can be represented.
- [ ] Spoken or signed expression can be represented.
- [ ] Gestural or postural expression can be represented.
- [ ] Visual expression can be represented.
- [ ] Chemical or tactile expression can be represented where relevant.
- [ ] Computational expression can be represented where appropriate.
- [ ] Multimodal expression can be represented.
- [ ] Expression remains distinguishable from Representation.

---

# 15. Representation

- [ ] Representation has a documented definition.
- [ ] The representation can remain traceable to its source expression where possible.
- [ ] Transcription can be distinguished from original Expression.
- [ ] Translation can be distinguished from original Expression.
- [ ] Audio/video recording can be distinguished from the original event.
- [ ] Symbolic encoding can be represented.
- [ ] Information loss or transformation can be documented.
- [ ] Representation is not automatically treated as Meaning.

### Required invariants

- [ ] `Expression ≠ Representation`
- [ ] `Representation ≠ Meaning`

---

# 16. Relation

- [ ] Relation has a documented definition.
- [ ] Sequence relations can be represented.
- [ ] Temporal relationships can be represented.
- [ ] Adjacency can be represented.
- [ ] Dependencies can be represented.
- [ ] Grammatical or syntactic relationships can be represented where appropriate.
- [ ] Response relationships can be represented.
- [ ] Observed Relation is distinguishable from inferred Relation.
- [ ] Structural Relation does not automatically establish semantic Relation.
- [ ] Sequence does not automatically establish grammar.

---

# 17. Clarity

- [ ] Clarity has a documented definition.
- [ ] Every Clarity annotation identifies what is being evaluated.
- [ ] Clarity is context-dependent.
- [ ] Signal clarity can be distinguished from interpretive clarity.
- [ ] Representational clarity can be represented.
- [ ] Ambiguity can be represented.
- [ ] Clarity does not automatically imply correctness.
- [ ] Clarity is not treated as a permanent intrinsic property of a CEU.

---

# 18. Noise

- [ ] Noise has a documented definition.
- [ ] Noise annotations can identify the layer at which interference occurs.
- [ ] Physical noise can be represented.
- [ ] Environmental noise can be represented.
- [ ] Observational or instrumental noise can be represented.
- [ ] Representational noise can be represented.
- [ ] Transcriptional or translational noise can be represented.
- [ ] Interpretive noise can be represented.
- [ ] Noise does not automatically imply absence of communication.
- [ ] Low Noise does not automatically establish correctness.

---

# 19. Resonance

Resonance remains explicitly provisional.

- [ ] Resonance has a documented provisional definition.
- [ ] Every Resonance annotation declares what relationship is being evaluated.
- [ ] Structural correspondence can be represented where appropriate.
- [ ] Temporal coordination can be represented where appropriate.
- [ ] Repeated response can be represented where appropriate.
- [ ] Behavioral response can be represented where appropriate.
- [ ] Pattern reinforcement can be represented where appropriate.
- [ ] Contextual correspondence can be represented where appropriate.
- [ ] Candidate Resonance forms are not silently treated as equivalent.
- [ ] Resonance is not an undefined measure of emotional impact.
- [ ] Resonance is not an undefined measure of importance.
- [ ] Resonance is not automatically equivalent to Meaning.
- [ ] Resonance is not automatically equivalent to repetition.
- [ ] Resonance is not automatically equivalent to successful communication.
- [ ] The operational definition of Resonance remains flagged for final review.

---

# 20. Annotation and Scoring

- [ ] Annotation is the primary evaluation mechanism.
- [ ] Annotation does not require numerical scoring.
- [ ] Numerical scoring is permitted only when a defined scale exists.
- [ ] A numeric scale identifies what its values mean.
- [ ] Scale endpoints or categories are operationally defined.
- [ ] The scoring method is declared.
- [ ] Relevant context accompanies a score.
- [ ] Uncertainty can accompany a score.
- [ ] Decimal precision is not treated as evidence of measurement quality.
- [ ] Domain-specific scales do not silently redefine the general axes.

### Required invariants

- [ ] `Annotation ≠ Measurement`
- [ ] `Number ≠ Measurement merely because it has decimals`

---

# 21. Uncertainty

- [ ] Uncertainty can be explicitly represented.
- [ ] Observational uncertainty can be represented.
- [ ] Identification uncertainty can be represented.
- [ ] Contextual uncertainty can be represented.
- [ ] Interpretive uncertainty can be represented.
- [ ] Comparison uncertainty can be represented.
- [ ] Derived uncertainty can be represented.
- [ ] Conflicting evidence can remain visible.
- [ ] Competing interpretations can retain independent uncertainty.
- [ ] Downstream processing does not silently erase upstream uncertainty.
- [ ] A change in uncertainty has an identifiable basis.

### Required invariant

- [ ] `Uncertain Input → Derived Result carrying relevant uncertainty`

---

# 22. Provenance

- [ ] Observation can be traced toward Source.
- [ ] CEU can be traced toward supporting Observation.
- [ ] Context can be traced toward evidence or marked inferred.
- [ ] Profile annotations can identify supporting evidence.
- [ ] Interpretation can identify supporting Observation and Context.
- [ ] Derived values can identify their inputs.
- [ ] Comparison can preserve the provenance of compared artifacts.
- [ ] Revision can preserve prior provenance while adding new evidence.
- [ ] Known breaks in provenance are explicitly represented.

### Target chain

- [ ] `Interpretation → Profile → Context → CEU → Observation → Source`

---

# 23. Operator Set

The provisional operator set is:

- `observe`
- `identify`
- `contextualize`
- `profile`
- `interpret`
- `compare`
- `revise`

Validate that:

- [ ] Every operator is defined in `grammar.md`.
- [ ] Every operator has declared inputs.
- [ ] Every operator has a declared output.
- [ ] Every operator has a declared purpose.
- [ ] Every operator has at least one explicit invariant.
- [ ] Operators preserve relevant provenance.
- [ ] Operators preserve relevant uncertainty.
- [ ] Operators do not silently promote inference to observation.
- [ ] Invalid operator behavior is documented in validation examples.

---

# 24. `observe`

- [ ] Input is a Source.
- [ ] Output is an Observation.
- [ ] Provenance is preserved.
- [ ] Known observational limitations can be retained.
- [ ] Meaning is not manufactured.
- [ ] Communicative intent is not manufactured.
- [ ] Inference is not silently represented as Observation.
- [ ] A valid synthetic example exists.
- [ ] An invalid case is documented.
- [ ] An operator-output schema exists.

---

# 25. `identify`

- [ ] Input references an Observation.
- [ ] Output identifies a CEU.
- [ ] CEU identity is stable.
- [ ] Connection to supporting Observation can be retained.
- [ ] Meaning is not required to identify the CEU.
- [ ] Communicative intent is not assumed.
- [ ] A valid synthetic example exists.
- [ ] An invalid case is documented.
- [ ] An operator-output schema exists.

---

# 26. `contextualize`

- [ ] Input references Observation and CEU.
- [ ] Output is a Context Envelope.
- [ ] Observed context remains distinguishable from inferred context.
- [ ] Unknown context can remain unknown.
- [ ] Inferred context is not silently promoted to observed context.
- [ ] A valid synthetic example exists.
- [ ] An invalid case is documented.
- [ ] An operator-output schema exists.

---

# 27. `profile`

- [ ] Input references CEU and Context Envelope.
- [ ] Supporting evidence can be associated with profiling.
- [ ] Output is a Structural Profile.
- [ ] Evidentiary state is preserved.
- [ ] Unknown values are permitted.
- [ ] Unsupported axes are not artificially populated.
- [ ] Derived values are not presented as observations.
- [ ] Meaning is not inferred solely from response or correlation.
- [ ] A valid synthetic example exists.
- [ ] An invalid case is documented.
- [ ] An operator-output schema exists.

---

# 28. `interpret`

- [ ] Input can reference Observation, CEU, Context, and available Profile.
- [ ] Output is an Interpretation.
- [ ] Supporting Observation is identifiable.
- [ ] Context is identifiable.
- [ ] Assumptions can be represented.
- [ ] Uncertainty can be represented.
- [ ] Interpretation does not rewrite Observation.
- [ ] Hypothesis is not presented as Observation.
- [ ] Response is not automatically treated as Meaning.
- [ ] Intent is not assumed without supporting evidence.
- [ ] A valid synthetic example exists.
- [ ] An invalid case is documented.
- [ ] An operator-output schema exists.

---

# 29. `compare`

- [ ] Input includes two or more compatible analytical artifacts.
- [ ] Alignment criteria are declared.
- [ ] Output is a Comparison.
- [ ] Relevant domains can be identified.
- [ ] Comparable properties can be declared.
- [ ] Non-comparable properties can remain non-comparable.
- [ ] Missing values are not fabricated for symmetry.
- [ ] Structural similarity is not automatically treated as semantic equivalence.
- [ ] Comparison may validly conclude that alignment is insufficient.
- [ ] A valid synthetic example exists.
- [ ] An invalid case is documented.
- [ ] An operator-output schema exists.

### Required invariant

- [ ] `Structural Similarity ≠ Semantic Equivalence`

---

# 30. `revise`

- [ ] Input includes an existing analytical artifact.
- [ ] Revision evidence can be identified.
- [ ] Output preserves revision lineage.
- [ ] Prior state remains traceable.
- [ ] Revised state is identifiable.
- [ ] Reason for change is recorded.
- [ ] Relevant uncertainty is preserved.
- [ ] Original Observation is not silently rewritten.
- [ ] Inference is not silently promoted to Observation.
- [ ] A valid synthetic example exists.
- [ ] An invalid case is documented.
- [ ] An operator-output schema exists.

### Required invariant

- [ ] `Revision ≠ Erasure`

---

# 31. Grammar Transitions

- [ ] `Source --observe→ Observation` is defined.
- [ ] `Observation --identify→ CEU` is defined.
- [ ] `Observation + CEU --contextualize→ Context Envelope` is defined.
- [ ] `CEU + Context + Evidence --profile→ Structural Profile` is defined.
- [ ] `Evidence + Profile --interpret→ Interpretation` is defined.
- [ ] `Compatible Artifacts + Alignment Criteria --compare→ Comparison` is defined.
- [ ] `Existing Analytical Artifact + Evidence --revise→ Revised Artifact` is defined.
- [ ] Invalid transitions can be identified.
- [ ] Bypassed stages are either permitted or explicitly documented.
- [ ] A transition does not silently discard provenance.
- [ ] A transition does not silently discard uncertainty.

---

# 32. Animal Communication Boundary Test

- [ ] Analysis does not require translation into human sentences.
- [ ] Vocalization can remain an acoustic signal with unknown Meaning.
- [ ] Gesture can remain a gesture with unknown Meaning.
- [ ] Posture can be represented without lexical assumptions.
- [ ] Visual display can be represented.
- [ ] Chemical signals can be represented.
- [ ] Tactile signals can be represented.
- [ ] Multimodal signals can be represented.
- [ ] Observed behavioral response remains distinguishable from inferred Meaning.
- [ ] Human interpretation remains explicitly identifiable as Interpretation.
- [ ] Species-specific Context can be retained.
- [ ] Habituation can be represented when relevant.
- [ ] Conditioning can be represented when relevant.
- [ ] Observer or researcher effects can be represented.
- [ ] Communicative intent is not assumed from correlated behavior.
- [ ] Anthropomorphic interpretation is not presented as Observation.
- [ ] Unknown communicative function remains valid.

### Required boundaries

- [ ] `Observed Signal ≠ Human Translation`
- [ ] `Observed Response ≠ Proven Meaning`
- [ ] `Correlation ≠ Proven Communicative Intent`
- [ ] `Human Interpretation ≠ Animal Experience`

---

# 33. Human-Language Boundary Test

- [ ] Spoken expression can be represented.
- [ ] Signed expression can be represented.
- [ ] Written Representation can be represented.
- [ ] Transcription remains distinguishable from source Expression.
- [ ] Translation remains distinguishable from source Expression.
- [ ] Grammar can be represented as a structural Relation where appropriate.
- [ ] Cultural context can be retained.
- [ ] Pragmatic context can be retained.
- [ ] Ambiguity can be retained.
- [ ] Polysemy does not require forced resolution.
- [ ] Translation is not assumed to preserve complete semantic identity.

### Required boundaries

- [ ] `Source Expression ≠ Transcription`
- [ ] `Source Expression ≠ Translation`
- [ ] `Transcription ≠ Translation`

---

# 34. Programming and Symbolic-System Boundary Test

- [ ] Tokens can function as CEUs where appropriate.
- [ ] Symbols can function as CEUs where appropriate.
- [ ] Syntax can be represented.
- [ ] Formal semantics can be represented where defined.
- [ ] Execution behavior can be represented.
- [ ] Documentation can remain distinguishable from execution behavior.
- [ ] Human interpretation remains distinguishable from formal semantics.
- [ ] Programmer intent is not automatically inferred from execution.
- [ ] Structural comparison with natural communication does not imply equivalence.

### Required boundaries

- [ ] `Execution Behavior ≠ Human Intent`
- [ ] `Shared Structure ≠ Shared Kind`

---

# 35. Cross-Domain Comparison

- [ ] Compared domains are explicitly identified.
- [ ] Alignment criteria are declared before comparison.
- [ ] Axis definitions are compatible or differences are documented.
- [ ] Context differences are retained.
- [ ] Non-comparable properties remain non-comparable.
- [ ] Shared labels do not automatically establish shared Meaning.
- [ ] Similar structure does not establish shared cognition.
- [ ] Similar structure does not establish shared mechanism.
- [ ] Similar structure does not establish shared origin.
- [ ] Similar structure does not establish shared ontology.
- [ ] Comparison refusal is permitted when alignment is inadequate.

### Required invariant

- [ ] `Shared Annotation ≠ Shared Meaning`

---

# 36. Optional Derived Interaction Layer

The proposed interaction structure is:

`Semantic Orientation ⊗ Realization Structure ⊗ Signal Condition`

with at most:

`3 × 3 × 3 = 27`

interaction cells.

Validate that:

- [ ] The interaction layer remains explicitly optional.
- [ ] The interaction layer remains explicitly derived.
- [ ] Primary annotations remain distinguishable from interaction cells.
- [ ] Every populated cell can identify its three source annotations.
- [ ] Every populated cell identifies its interaction operation.
- [ ] Relevant provenance can be retained.
- [ ] Relevant uncertainty can propagate.
- [ ] Interaction cells are not represented as direct observations.
- [ ] No arbitrary multiplication or averaging is assumed.
- [ ] No canonical interaction operation is claimed before one is defined.
- [ ] Omission of the layer does not invalidate the primary Profile.
- [ ] The module does not describe the cells as 27 independently observed dimensions.

### Required invariant

- [ ] `27 Interaction Cells ≠ 27 Observed Dimensions`

---

# 37. Schema Validation

- [ ] All JSON Schema files are valid JSON.
- [ ] Schemas declare the intended JSON Schema dialect.
- [ ] Schema `$id` values are internally consistent with the module namespace.
- [ ] Operator output schemas correspond to the current grammar.
- [ ] `operator-example.schema.json` delegates outputs to standalone operator schemas.
- [ ] Relative `$ref` paths resolve correctly.
- [ ] Required fields reflect grammar invariants rather than convenience.
- [ ] Schemas do not force unsupported semantic values.
- [ ] Schemas permit explicit unknown states where required.
- [ ] Schemas distinguish structure validation from evidentiary validation.
- [ ] Schema conformance is not presented as evidence of scientific validity.

---

# 38. Operator Validation Examples

For every provisional operator:

- [ ] A valid synthetic fixture exists.
- [ ] The fixture identifies itself as synthetic.
- [ ] The fixture passes its applicable schema.
- [ ] The fixture demonstrates the intended operator transition.
- [ ] The fixture preserves relevant provenance.
- [ ] The fixture preserves relevant uncertainty.
- [ ] The fixture does not introduce undocumented grammar constructs.
- [ ] At least one corresponding invalid behavior is documented.
- [ ] Validation assertions match the operator's grammar invariants.

---

# 39. Domain Examples

- [ ] Human-language example exists.
- [ ] Animal-communication example exists.
- [ ] Programming-language example exists.
- [ ] Examples conform to applicable schemas.
- [ ] Synthetic examples are explicitly labeled synthetic.
- [ ] Real examples identify actual provenance.
- [ ] Examples preserve Observation/Interpretation distinctions.
- [ ] Examples demonstrate unknown or unresolved states where appropriate.
- [ ] Examples demonstrate limitations rather than only successful cases.
- [ ] Examples do not imply equivalence merely because they share a grammar.

---

# 40. Automated Validation Boundary

Verify that automated validation is not claimed to establish:

- [ ] Interpretation truth.
- [ ] Communicative intent.
- [ ] Animal semantic Meaning.
- [ ] Complete translation equivalence.
- [ ] Scientific validity.
- [ ] Resonance validity merely from structural conformance.
- [ ] Epistemic warrant for a numerical score.
- [ ] Semantic equivalence between compared artifacts.
- [ ] Canonical status.

### Required distinctions

- [ ] `Schema Conformance ≠ Evidentiary Adequacy`
- [ ] `Structural Validation ≠ Scientific Validation`

---

# 41. Validator Behavior

An automated validator should not silently:

- [ ] Invent missing values.
- [ ] Assign Meaning.
- [ ] Infer communicative intent.
- [ ] Change evidentiary state.
- [ ] Discard uncertainty.
- [ ] Create alignment criteria.
- [ ] Rewrite provenance.
- [ ] Convert inferred context to observed context.
- [ ] Repair an invalid analytical claim without reporting the original failure.

When repair is offered:

- [ ] The proposed repair remains distinguishable from the original artifact.
- [ ] The original validation failure remains visible.

---

# 42. Validation Failure as Feedback

- [ ] Validation failure can indicate missing evidence.
- [ ] Validation failure can indicate missing context.
- [ ] Validation failure can indicate schema mismatch.
- [ ] Validation failure can indicate unsupported interpretation.
- [ ] Validation failure can indicate invalid operator behavior.
- [ ] Validation failure can indicate incompatible comparison.
- [ ] Validation failure can indicate unresolved uncertainty.
- [ ] Validation failure can indicate a weakness in the grammar itself.
- [ ] Recurring legitimate failures are reviewed as possible grammar defects rather than automatically treated as bad data.

---

# 43. Cross-Document Consistency

- [ ] `README.md` uses terminology consistent with `grammar.md`.
- [ ] `scoring-rubric.md` uses axes consistent with `grammar.md`.
- [ ] `module.json` lists the current operators.
- [ ] `module.json` lists the current Structural Profile axes.
- [ ] `module.json` identifies the same provisional status as the human-readable documents.
- [ ] `LINEAGE.md` accurately describes major changes reflected in the current grammar.
- [ ] Validation documentation does not define contradictory operator behavior.
- [ ] Schemas do not silently redefine grammar objects.
- [ ] Examples do not introduce undocumented terminology.
- [ ] Historical source terminology remains distinguishable from current terminology.

---

# 44. Canon Alignment

- [ ] Language Atlas terminology is compared against current TriadicFrameworks canon.
- [ ] Reused canon terms retain their established meaning or explicitly declare adaptation.
- [ ] Module-local terminology does not silently redefine established canon terms.
- [ ] Operator names are reviewed against other TriadicFrameworks operator systems.
- [ ] Observation remains distinguishable from interpretation.
- [ ] Interpretation remains distinguishable from derivation.
- [ ] Derivation remains distinguishable from conclusion.
- [ ] Provenance expectations align with broader project practice.
- [ ] Uncertainty expectations align with broader project practice.
- [ ] Structural claims do not exceed available evidence.
- [ ] Experimental constructs remain labeled experimental.
- [ ] Proposed constructs remain labeled provisional or proposed.

---

# 45. Open Questions

Before final review, explicitly address:

- [ ] Are Being, Knowing, and Meaning the correct Semantic Orientation terms?
- [ ] Should all nine primary axes survive?
- [ ] Is Resonance sufficiently operationalized to remain an axis?
- [ ] Should any primary axes receive standardized qualitative vocabularies?
- [ ] Should any primary axes receive quantitative scales?
- [ ] How should uncertainty be represented machine-readably?
- [ ] How should uncertainty propagate through operators?
- [ ] Should CEU qualification vary by domain?
- [ ] Should grammar transitions become machine-enforceable?
- [ ] What limits should govern cross-domain comparison?
- [ ] Should the 27-cell interaction layer survive?
- [ ] If it survives, what operation defines an interaction cell?
- [ ] How do these operators align with other TriadicFrameworks operators?

No open question should be silently marked resolved merely because implementation work has proceeded around it.

---

# 46. Review Gate

Before the Language Atlas moves beyond provisional or experimental status:

- [ ] Module structure review completed.
- [ ] Historical-source review completed.
- [ ] Grammar review completed.
- [ ] Terminology review completed.
- [ ] Invariant review completed.
- [ ] Annotation-rubric review completed.
- [ ] Operator review completed.
- [ ] Transition review completed.
- [ ] Missing-state review completed.
- [ ] Uncertainty review completed.
- [ ] Provenance review completed.
- [ ] Schema review completed.
- [ ] Automated validation completed.
- [ ] Valid-example review completed.
- [ ] Invalid-case review completed.
- [ ] Animal-communication boundary review completed.
- [ ] Human-language boundary review completed.
- [ ] Programming/symbolic-system boundary review completed.
- [ ] Cross-domain comparison review completed.
- [ ] Derived-interaction review completed.
- [ ] Lineage review completed.
- [ ] Canon-alignment review completed.
- [ ] Outstanding ambiguities are documented.
- [ ] Known limitations are documented.
- [ ] Open questions are either resolved or explicitly carried forward.
- [ ] `module.json` status and maturity are deliberately reviewed.

---

# 47. Validation Principles

The current validation framework adopts the following principles:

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

# 48. Current Checklist Status

This checklist is itself provisional.

It provides a review instrument for the current Language Atlas, not evidence that the module has already passed review.

During the final review cycle, individual checks should be marked complete only after the underlying artifact or behavior has actually been examined.

Failures should be recorded rather than worked around.

Where repeated legitimate cases fail the checklist, the possibility that the **grammar or checklist is wrong** should remain open.

The purpose of validation is not to protect the framework from criticism.

It is to make the framework easier to test, challenge, revise, and improve.
