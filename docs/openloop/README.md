<img width="1024" height="682" alt="openloop_README__" src="https://github.com/user-attachments/assets/373bb70e-8a86-438b-922c-a310f011bd5a" />

- [`module.json`](https://raw.githubusercontent.com/umaywant2/TriadicFrameworks/refs/heads/main/docs/openloop/module.json) — Agentic module schema role assignments

# TriadicFrameworks · OpenLoop Suite 

**Path:** `docs/openloop/`  
**Version:** 1.1.0  
**Author:** Nawder Loswin  
**Last reviewed:** 2026-12-11  
**Canonical URL:** https://www.triadicframeworks.org/docs/openloop/  
**Status:** Active · Suite Integration Refresh

---

## 1. What This Suite Is

The OpenLoop Suite is a ring-structured framework for cross-domain AI operations, observation, governance, execution, and evidence lineage.

Its architecture contains:

- Six canonical operational pipeline modules.
- A five-step operational loop.
- A three-ring responsibility model.
- A canonical operator grammar.
- Declared coherence floors and bounded-drift governance.
- Supporting capabilities that extend the suite without redefining its pipeline.
- A lineage requirement that preserves operational accountability.

The suite is named `openloop` after its five-step operational loop.

It is not named after an external standard or protocol.

The `Open*` prefix on the six canonical pipeline modules signals aperture: module signatures, operators, drift surfaces, and lineage hooks are exposed to cross-domain inspection.

Supporting modules may use names appropriate to their role within the suite.

### Architectural principle

> The pipeline determines how operations proceed.
>
> Supporting capabilities make the conditions surrounding those operations visible, inspectable, and accountable.

The distinction allows OpenLoop to expand without requiring every new capability to become a mandatory pipeline stage.

---

## 2. Architectural Layers

OpenLoop distinguishes three architectural responsibilities.

### 2.1 Core Operational Pipeline

The six canonical modules define the operational sequence:

1. OpenIAM
2. OpenRisk
3. OpenGeo
4. OpenLLM
5. OpenGPU
6. OpenData

These modules retain their established responsibilities, operator affinities, coherence floors, and lineage requirements.

### 2.2 Supporting Suite Capabilities

Supporting capabilities extend the operational environment.

They may provide:

- Observation and measurement.
- Evidence preparation.
- Contextual analysis.
- Educational demonstrations.
- Domain-specific applications.
- Specialized processing.

Supporting capabilities do not automatically become canonical pipeline stages.

Their responsibilities must remain distinguishable from those of the operational modules.

### 2.3 Evidence and Continuity

OpenData remains the canonical terminal module for operational lineage.

Supporting capabilities may produce evidence that is subsequently incorporated into the established lineage process.

Producing an observation record does not independently satisfy the OpenData indexing requirement.

### Foundational distinction

**Observation is not classification.**

**Classification is not authorization.**

**Authorization is not execution.**

**Execution is not complete without the required lineage record.**

---

## 3. Canonical Pipeline Order

The operational pipeline remains unchanged.

| Step | Module | Verb | Domain | Ring |
|---|---|---|---|---|
| 1 | OpenIAM | VERIFY | Identity & Access Management | Trust |
| 2 | OpenRisk | CLASSIFY | Risk Regime Classification | Trust |
| 3 | OpenGeo | ANCHOR | Geospatial & Temporal Grounding | Motion |
| 4 | OpenLLM | NORMALIZE | Language Model Infrastructure | Motion |
| 5 | OpenGPU | SCHEDULE | Parallel Execution Substrate | Motion |
| 6 | OpenData | INDEX | Data Surface & Lineage Registry | Meaning |

This table describes pipeline order, not directory order.

Supporting capabilities are not inserted into this sequence unless a separate architectural and governance decision explicitly changes the pipeline.

---

## 4. The Five-Step Open Loop

Every canonical cross-domain operation follows the established five-step loop.

```text
1. READ SIGNATURE
   Confirm the identity contract for the active module.

2. SCAN SIBLING META
   Compare Open* module metadata for dimension_vector mismatches.

3. CLASSIFY DRIFT
   Assign drift type and severity through OpenRisk.

4. APPLY OPERATOR
   Execute the canonical operator grammar.

5. WRITE LINEAGE
   INDEX the lineage note through OpenData.
```

### Lineage requirement

The fifth step is mandatory.

A loop that does not produce its required indexed lineage note is not considered closed.

The canonical lineage convention is:

```text
lineage/<module>/<timestamp>.md
```

### Supporting observation

Supporting modules may provide evidence before, during, or after operational processing.

For example, Observe may identify a changing condition and produce an inspectable record.

That record may subsequently inform OpenRisk or other authorized review processes.

However, Observe does not independently perform the canonical classification, authorization, or lineage-indexing operations.

---

## 5. Operator Grammar

All canonical operators follow:

```text
VERB(subject, target, [modifier])
```

### Canonical operator table

| Verb | Module | Purpose |
|---|---|---|
| VERIFY | OpenIAM | Confirm identity and credential |
| REVOKE | OpenIAM | Invalidate credential immediately |
| DELEGATE | OpenIAM | Transfer access scope |
| ESCALATE | OpenIAM, OpenRisk | Elevate to human steward |
| ALIGN | All canonical modules | Cross-domain signature reconciliation |
| CLASSIFY | OpenRisk | Assign T0–T3 risk tier |
| GATE | OpenRisk | Block operation pending required operator |
| ABSORB | OpenRisk | Contain bounded drift within current tier |
| PROPAGATE | OpenRisk, OpenGeo, OpenData | Broadcast context downstream |
| ANCHOR | OpenGeo | Establish spatial/temporal ground truth |
| OFFSET | OpenGeo | Apply displacement to existing anchor |
| PROJECT | OpenGeo | Transform coordinate reference system |
| NORMALIZE | OpenLLM | Standardize language model output |
| COLLAPSE | OpenLLM | Reduce semantic ambiguity |
| REFRAME | OpenLLM | Shift semantic frame to target context |
| ANNOTATE | OpenLLM, OpenData | Attach semantic label or steward note |
| SCHEDULE | OpenGPU | Queue job for execution |
| PARTITION | OpenGPU | Split job into parallel workers |
| PIPELINE | OpenGPU | Chain execution stages |
| FLUSH | OpenGPU | Terminate job and release resources |
| INGEST | OpenData | Accept and validate artifact |
| VALIDATE | OpenData | Check schema conformance without committing |
| INDEX | OpenData | Write lineage note and close the loop |

### Composition example

```text
VERIFY(agent_007, access_chain)
  → FAIL (trust_score 0.55 < floor 0.70)
  → ESCALATE(agent_007, steward)
  → VERIFY(agent_007, access_chain)
  → PASS
  → CLASSIFY(operation, T1)
  → ANCHOR(operation, coordinates, temporal_ref)
  → NORMALIZE(payload, target_schema)
  → SCHEDULE(job, parallel)
  → INDEX(lineage/IAM/2026-09-26-001.md, IAM)
```

This example illustrates operator composition.

It does not establish a new operator sequence or replace module-specific governance.

### Supporting-module operators

Supporting modules may use internal procedures, measurements, or analytical methods.

These do not automatically become canonical OpenLoop operators.

Any proposed canonical operator must be reviewed, registered, and reflected in the relevant suite documentation and lineage records.

---

## 6. Three-Ring Architecture

OpenLoop retains its three-ring structure.

| Ring | Position | Primary Concern | Primary Modules |
|---|---|---|---|
| Trust | Innermost | Identity, governance, signature validity | OpenIAM, OpenRisk |
| Motion | Middle | Operator application, drift propagation, execution | OpenGeo, OpenLLM, OpenGPU |
| Meaning | Outer | Semantic coherence, interpretation, alignment | OpenData, OpenLLM |

### Ring responsibilities

**Trust**

Establishes whether an operation has appropriate identity, authorization, and governance context.

**Motion**

Supports grounding, transformation, and execution within established operational constraints.

**Meaning**

Preserves the interpretability, coherence, and lineage of operational outputs.

### Supporting capabilities and rings

A supporting capability may contribute evidence relevant to multiple rings.

This does not require assigning it a new canonical ring position.

For example, Observe may support:

- Trust through inspectable behavioral evidence.
- Motion through measurements of changing operating conditions.
- Meaning through reproducible observation records.

These relationships are architectural integration possibilities.

They do not establish Observe as a replacement for any existing ring responsibility.

---

## 7. Declared Coherence Floors

The original six-module coherence floors remain unchanged.

These values are declared operational thresholds, not empirically benchmarked performance measurements.

| Module | Floor | Notes |
|---|---|---|
| OpenIAM | 0.85 | Trust-ring anchor |
| OpenData | 0.82 | Lineage coherence |
| OpenRisk | 0.80 | Classification gate |
| OpenLLM | 0.78 | Generative surface |
| OpenGeo | 0.76 | Grounding layer |
| OpenGPU | 0.72 | Execution substrate |

A module operating below its declared floor requires the applicable OpenRisk GATE or ESCALATE handling before accepting a cross-domain payload.

### Supporting-module thresholds

Supporting modules do not automatically inherit numerical coherence floors from canonical pipeline modules.

Their measurement and evidence requirements should be documented according to their own operating responsibilities.

Any proposed numerical threshold must distinguish:

- Declared design requirements.
- Empirically calibrated measurements.
- Operational acceptance criteria.
- Statistical uncertainty.

The Observe module currently declares coherence and bounded-drift policies without introducing a new canonical numerical floor.

---

## 8. Observe: Supporting Observation Capability

**Module:** Observe  
**Module ID:** `openloop-observe`  
**Path:** `docs/openloop/Observe/`  
**Version:** 0.1.0  
**Status:** Development  
**Framework:** RTT + AACCC

[Observe Documentation](Observe/README.md)

Observe is a supporting module within the OpenLoop Suite.

Its purpose is to make changing system conditions visible before downstream interpretation, classification, or action.

Observe provides a structured approach to:

- Establishing historical baselines.
- Recording current observations.
- Measuring behavioral drift.
- Evaluating apparent functional continuity.
- Examining evidence consistency.
- Producing inspectable observation records.
- Preserving relationships between successive observations.
- Supporting subsequent review.

### 8.1 Observation precedes action

Many operational systems rely on fixed rules, known signatures, or established thresholds.

These mechanisms can remain useful while failing to describe changes occurring within their permitted operating ranges.

Observe adds baseline-relative observation.

It asks:

> Has the observable condition changed, even when the existing operational rule remains satisfied?

A detected change does not automatically represent failure, risk, or malicious intent.

Observe distinguishes measurable conditions from interpretations of those conditions.

### 8.2 AACCC framework

Observe applies five structural dimensions:

1. Awareness
2. Alignment
3. Coherence
4. Clarity
5. Continuity

These dimensions support graduated observation depth.

| Level | Dimensions | Primary Responsibility |
|---|---|---|
| AA | Awareness + Alignment | Recognize and contextualize change |
| AAC | AA + Coherence | Evaluate consistency |
| AACC | AAC + Clarity | Produce inspectable evidence |
| AACCC | AACC + Continuity | Preserve and revisit conclusions |

Not every operation requires the full AACCC process.

The appropriate depth should reflect the consequences, uncertainty, and evidence requirements of the specific activity.

### 8.3 Responsibility boundaries

Observe may identify a condition that warrants additional review.

It does not independently:

- Determine wrongdoing.
- Attribute malicious intent.
- Assign canonical OpenRisk tiers.
- Authorize enforcement.
- Execute punitive actions.
- Replace established professional judgment.
- Close the canonical OpenLoop lineage process.

### 8.4 Suite relationships

| Component | Proposed Observe Relationship |
|---|---|
| OpenIAM | Authorized identity and access context |
| OpenRisk | Downstream risk evaluation |
| OpenGeo | Spatial and temporal grounding |
| OpenLLM | Optional semantic interpretation |
| OpenGPU | Optional computational scaling |
| OpenData | Evidence and lineage preservation |

These are proposed integration relationships.

They do not imply that live service integrations have been implemented.

### 8.5 Educational reference

Observe includes a minimal synthetic account-review example.

The example demonstrates that an account can remain below a static review threshold while exhibiting measurable behavioral drift relative to its own baseline.

The example does not attempt to prove deliberate evasion.

[Minimal Account Review](Observe/examples/minimal-account-review.md)

### 8.6 Student exercises

Observe provides three progressive exercises.

| Exercise | Operating Level | Focus |
|---|---|---|
| 01: Baseline and Drift | AA | Establish baselines and recognize change |
| 02: Statistical Detection | AACC | Evaluate evidence and uncertainty |
| 03: AACCC Review Trace | AACCC | Preserve, review, and revise conclusions |

- [Exercise 01: Baseline and Drift](Observe/exercises/01-baseline-and-drift.md)
- [Exercise 02: Statistical Detection](Observe/exercises/02-statistical-detection.md)
- [Exercise 03: AACCC Review Trace](Observe/exercises/03-aaccc-review-trace.md)

### 8.7 Observation template

Observe includes a reusable graduated observation record.

[Observation Log Template](Observe/templates/observation-log.md)

The template supports AA through AACCC without requiring every observation to use every dimension.

### 8.8 Development boundary

Observe is presently documented as a development-stage supporting capability.

Its educational examples and proposed integration relationships should not be interpreted as production monitoring, automated moderation, or completed service integration.

---

## 9. Supporting and Specialized Directories

The OpenLoop repository also contains specialized directories beyond the six canonical Markdown surfaces.

These directories should not automatically be interpreted as additional pipeline stages.

### Supporting-directory categories

**Canonical module resources**

Directories containing additional material associated with established pipeline modules.

**Supporting capabilities**

Modules such as Observe that extend suite functionality without redefining the pipeline.

**Specialized applications**

Domain-specific or application-oriented resources maintained within the suite.

**Educational resources**

Examples, exercises, templates, and explanatory materials.

### Current directory inventory

The repository includes directories such as:

- `AdEngine/`
- `Catalog/`
- `Feed/`
- `GPU/`
- `Geo/`
- `IAM/`
- `LLM/`
- `Observe/`
- `Risk/`
- `SEO/`
- `SoN/`
- `Stream/`
- `Vitals/`
- `modules/`

The presence of a directory does not establish:

- Canonical pipeline membership.
- A declared coherence floor.
- Operator authority.
- Production readiness.
- A new ring assignment.

Those properties must be established through the relevant manifests, registries, and governance records.

The responsibilities and statuses of specialized directories should be documented individually rather than inferred from their names.

---

## 10. File Structure

The following structure summarizes the principal suite files and Observe's educational materials.

It is not an exhaustive repository tree.

```text
docs/openloop/
├── README.md
├── index.md
├── index.html
├── index.json
├── module.json
├── modules.json
├── nav.json
├── quad.json
├── health.json
├── sitemap.xml
│
├── IAM.md
├── Risk.md
├── Geo.md
├── LLM.md
├── GPU.md
├── Data.md
│
├── Observe/
│   ├── README.md
│   ├── module.json
│   ├── examples/
│   │   └── minimal-account-review.md
│   ├── exercises/
│   │   ├── 01-baseline-and-drift.md
│   │   ├── 02-statistical-detection.md
│   │   └── 03-aaccc-review-trace.md
│   └── templates/
│       └── observation-log.md
│
├── AdEngine/
├── Catalog/
├── Feed/
├── GPU/
├── Geo/
├── IAM/
├── LLM/
├── Risk/
├── SEO/
├── SoN/
├── Stream/
├── Vitals/
└── modules/
```

### Canonical lineage convention

```text
lineage/
├── IAM/
├── Risk/
├── Geo/
├── LLM/
├── GPU/
└── Data/
```

The lineage structure above describes the canonical module convention.

Supporting-module evidence should be incorporated according to the established OpenData governance process.

A local observation record does not imply that a corresponding canonical lineage entry has already been indexed.

---

## 11. Suite Registries and Discovery

The suite maintains several central records.

| File | Responsibility |
|---|---|
| `module.json` | Suite manifest and file-role declarations |
| `modules.json` | Canonical operational module registry |
| `nav.json` | Navigation structure |
| `quad.json` | Quadrant and ring mapping |
| `index.json` | Structured index |
| `index.md` | Human-readable navigation hub |
| `index.html` | HTML entry point |
| `health.json` | Health and status metadata |
| `sitemap.xml` | Published URL discovery |

### Registry authority

The canonical pipeline remains defined by the six operational modules.

Supporting capabilities should be represented explicitly without altering the meaning of pipeline order.

A supporting module should not receive an invented pipeline step merely to make it discoverable.

### Observe registration

Observe should be represented in the suite's central records as a supporting capability.

Recommended properties include:

- Module identity.
- Manifest path.
- Documentation path.
- Supporting-module classification.
- Development status.
- AACCC operating levels.
- Proposed integration relationships.
- Explicit non-enforcement boundary.

The exact registry fields must conform to the relevant schema.

This README establishes the intended relationship; it does not claim that every central registry has already been synchronized.

---

## 12. Setup and Verification

The documentation surfaces are maintained primarily as Markdown and supporting metadata.

No build step is required to read the Markdown source files.

The HTML front door is maintained separately.

### Canonical domain

The declared canonical domain is:

https://www.triadicframeworks.org/

Before publishing, verify:

- `module.json` canonical URL.
- `modules.json` canonical URLs.
- `sitemap.xml` location entries.
- `index.html` canonical link.
- Open Graph URL metadata.
- Navigation references.
- Internal documentation links.

### Domain consistency check

From the repository root:

```bash
grep -r "triadicframeworks.com" docs/openloop/
```

Unexpected `.com` references should be reviewed against the declared `.org` canonical domain.

### Supporting-module checks

When adding or refreshing a supporting module, verify:

1. Its manifest exists.
2. Its documentation path resolves.
3. Its status is accurately represented.
4. Its dependencies are documented.
5. Its governance boundaries are explicit.
6. Its registry entries match the applicable schema.
7. Its navigation and discovery references are consistent.
8. Its examples do not claim unimplemented capabilities.

### Observation evidence

When statistical examples are included, verify:

- Input values.
- Calculations.
- Statistical assumptions.
- Reproducibility.
- Interpretation boundaries.
- Falsification conditions.

---

## 13. Contribution Guide

OpenLoop distinguishes contributions to canonical pipeline modules from contributions to supporting capabilities.

### 13.1 Adding a canonical operational surface

Changes to the canonical pipeline require architectural review.

The established contribution sequence includes:

1. Create the module surface following the existing canonical template.
2. Register its metadata in `modules.json`.
3. Declare the relevant role in `module.json`.
4. Update `nav.json`.
5. Update `sitemap.xml`.
6. Update `quad.json`.
7. Document lineage and governance implications.
8. Index the required lineage record through OpenData.

Canonical module additions must not be treated as routine documentation changes.

They may affect pipeline order, operator grammar, ring responsibilities, and coherence governance.

### 13.2 Adding a supporting capability

A supporting capability may be introduced without changing the six-stage pipeline.

Recommended process:

1. Create a dedicated directory.
2. Establish a module manifest.
3. Document purpose and boundaries.
4. Identify relevant suite relationships.
5. Declare maturity and implementation status.
6. Add examples or exercises where appropriate.
7. Update suite discovery records using schema-compatible fields.
8. Preserve required governance and lineage evidence.

Supporting capabilities should not receive canonical pipeline steps, operator authority, or numerical coherence floors without explicit architectural approval.

### 13.3 Modifying a coherence floor

A canonical coherence-floor change is a MAJOR version event under the existing suite policy.

Required sequence:

1. Write a lineage note documenting the proposed change.
2. Update the affected module identity and signature declarations.
3. Update `modules.json`.
4. Update `quad.json`.
5. Increment affected MAJOR versions.
6. Index the lineage note through OpenData.

This refresh does not modify any coherence floor.

### 13.4 Modifying operator grammar

Changes to canonical operator grammar require:

1. Updating the affected module surface.
2. Updating operator affinities in the registry.
3. Updating this README.
4. Documenting the change in lineage.
5. Completing the applicable governance review.

This refresh does not introduce new canonical operators.

### 13.5 Updating educational examples

Educational changes should preserve:

- Accurate calculations.
- Explicit assumptions.
- Clear synthetic-data labeling.
- Reproducibility.
- Evidence limitations.
- Appropriate separation of observation and judgment.

Where an example is intended to demonstrate a supporting capability, it should not imply that the full suite integration has been implemented.

---

## 14. Legacy and Migration Governance

Historical structures should remain distinguishable from the current suite.

### OpenWarden legacy

The previous OpenWarden root used a thirteen-module architecture.

It was stamped as legacy on 2026-09-26.

The six-module OpenLoop pipeline remains the canonical operational architecture described here.

### Superseded directories

Older directories should not be removed solely because a consolidated Markdown surface exists.

Before removal:

1. Confirm that the directory is genuinely superseded.
2. Identify active references.
3. Preserve required historical evidence.
4. Record the migration or removal rationale.
5. Update navigation and registry references.
6. Complete the applicable lineage process.

Where removal is justified, use normal version-controlled repository operations.

### Legacy principle

> Preserve historical meaning before changing structural representation.

A directory's age does not establish that it is obsolete.

---

## 15. Framework Context

OpenLoop belongs to the broader TriadicFrameworks ecosystem.

Relevant conceptual relationships include:

- Resonance-Time Theory (RTT).
- Framework Field Theory (FFT).
- Triadic Framework Theory (TFT).
- AACCC.
- Bounded drift.
- Structural coherence.
- Evidence lineage.

These relationships provide conceptual context.

They do not imply that the framework's proposed scientific or structural claims have been empirically validated.

### Observe context

Observe declares:

`rtt=1 | coherence=declared | drift=bounded | paradox=structural`

Its AACCC approach is intended to support observation, evidence evaluation, and continuity.

### Framework references

- [Resonance-Time Theory](https://www.triadicframeworks.org/_ideas/Resonance-Time_Theory.html)
- [TriadicFrameworks Spine](https://www.triadicframeworks.org/spine/)
- [OpenLoop Suite](https://www.triadicframeworks.org/docs/openloop/)

---

## 16. Refresh Scope and Versioning

### Version 1.1.0

This proposed documentation refresh:

- Preserves the six canonical operational modules.
- Preserves the five-step operational loop.
- Preserves the Trust, Motion, and Meaning rings.
- Preserves existing operator grammar.
- Preserves declared coherence floors.
- Introduces Observe as a documented supporting capability.
- Clarifies supporting-module responsibilities.
- Updates the repository structure overview.
- Expands contribution guidance.
- Establishes expectations for subsequent registry synchronization.

### Unchanged architectural commitments

No change is proposed to:

- Canonical pipeline order.
- Risk-tier definitions.
- Operator semantics.
- Coherence-floor values.
- OpenData terminal responsibility.
- Existing lineage governance.

### Pending synchronization

The following central records should be reviewed after this README refresh:

1. `module.json`
2. `modules.json`
3. `nav.json`
4. `index.md`
5. `index.json`
6. `quad.json`
7. `sitemap.xml`
8. `index.html`
9. `health.json`

These are synchronization targets, not declarations that changes have already been implemented.

---

## 17. Foundational Principle

OpenLoop provides a structured operational path.

Its supporting capabilities strengthen the evidence available to that path.

Observe contributes a particularly important distinction:

A system may satisfy its existing rules while its operating conditions continue to change.

Recognizing those changes does not automatically justify intervention.

It creates an opportunity for better-informed review.

The suite should therefore preserve the relationship between:

- What was observed.
- What was measured.
- What was interpreted.
- What was authorized.
- What was executed.
- What evidence was preserved.
- What later observations revealed.

> **Observe conditions.**
>
> **Evaluate evidence.**
>
> **Preserve governance.**
>
> **Execute responsibly.**
>
> **Maintain lineage.**

The OpenLoop architecture remains operationally structured while allowing supporting capabilities to evolve.

**Observation strengthens action without replacing accountability.**

---

## License

Open educational use permitted.

See the [TriadicFrameworks website](https://www.triadicframeworks.org/) for applicable terms.

---

*TriadicFrameworks · OpenLoop Suite · README · v1.1.0*  
*Author: Nawder Loswin · December 2026*
