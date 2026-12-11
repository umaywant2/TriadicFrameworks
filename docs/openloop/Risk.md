<img width="1024" height="682" alt="openloop_Risk__" src="https://github.com/user-attachments/assets/a902cd01-010a-42e1-b120-3a6761c383e5" />

# OpenRisk — TriadicFrameworks OpenLoop Surface

> **Name disambiguation:** `openloop` refers to the TriadicFrameworks five-step operational loop: read signature → scan sibling metadata → classify drift → apply operator → write lineage. It does not refer to open-loop control systems in engineering. The `Open` prefix signals aperture: signatures, operators, drift surfaces, and lineage hooks remain available for cross-domain inspection. OpenRisk is the canonical classification and gating layer. Observe is a supporting capability that may supply evidence without independently assigning risk tiers or authorizing enforcement.

---

## 1 · Identity

| Field | Value |
|---|---|
| Module ID | `openloop/Risk` |
| Module name | OpenRisk |
| Suite | TriadicFrameworks OpenLoop |
| Domain | Risk Regime Classification |
| Classification | Canonical operational module |
| Pipeline step | 2 |
| Ring layer | Trust → Meaning → Motion |
| Canonical version | 1.1.0 |
| Status | Active |
| Coherence floor | 0.80 |
| Primary verb | CLASSIFY |
| Author | Nawder Loswin |
| Last reviewed | 2026-12-11 |
| Audience | AI agents, framework operators, risk stewards, integration architects |

### Operational Identity

OpenRisk evaluates the declared risk regime of cross-domain operations.

Its responsibilities include:

- Risk-tier classification.
- Severity evaluation.
- Coherence-threshold assessment.
- Operational gating.
- Authorized escalation.
- Bounded-drift handling.
- Risk-context propagation.
- Classification lineage.

OpenRisk operates after OpenIAM verification and before the canonical Motion-stage modules.

Its primary responsibility is to determine whether an operation may proceed under its declared governance requirements.

### Declared Coherence Floor

OpenRisk retains its declared coherence floor of `0.80`.

This is a design threshold, not an empirically calibrated probability of safety.

An operation below the applicable coherence requirement must undergo the required gating or escalation process.

### Supporting Observation

Observe may provide historical baselines, behavioral drift measurements, and inspectable AACCC evidence.

Those observations may inform classification.

They do not independently establish a risk tier.

> Observation identifies changing conditions.
>
> Risk classification evaluates their operational significance.

---

## 2 · Architecture

OpenRisk is the canonical risk-classification surface of the OpenLoop Suite.

Its position in the operational pipeline is:

1. OpenIAM: Identity and access verification.
2. OpenRisk: Risk classification and governance.
3. OpenGeo: Spatial and temporal grounding.
4. OpenLLM: Semantic normalization.
5. OpenGPU: Execution scheduling.
6. OpenData: Evidence indexing and lineage closure.

OpenRisk does not replace the responsibilities of other canonical modules.

### 2.1 Signature Plane

```yaml
signature:
  module: openloop/Risk
  dimension_vector: [regime, severity, temporal]
  regime: classification
  coherence_threshold: 0.80
  operator_affinity:
    - CLASSIFY
    - GATE
    - ESCALATE
    - ABSORB
    - PROPAGATE
  rings: [Trust, Meaning, Motion]
```

This signature preserves the existing canonical operator and dimensional relationships.

### 2.2 Metadata Plane

```yaml
metadata:
  title: "OpenRisk — Risk Regime Classification Surface"
  category: openloop
  domain: Risk
  version: 1.1.0
  status: active
  classification: canonical-pipeline
  pipeline_step: 2
  drift_surface: true
  lineage_hooks: true
  last_reviewed: "2026-12-11"
  canonical_url: "https://www.triadicframeworks.org/openloop/Risk"
```

### 2.3 Risk Tier Definitions

OpenRisk retains four declared risk tiers.

| Tier | Label | Coherence Range | Gate Action |
|---|---|---|---|
| T0 | Low | coherence ≥ 0.90 | PASS |
| T1 | Moderate | 0.80 ≤ coherence < 0.90 | ANNOTATE and proceed |
| T2 | High | 0.70 ≤ coherence < 0.80 | GATE, required operator |
| T3 | Critical | coherence < 0.70 | ESCALATE, steward review |

These tiers describe the suite's declared coherence-based classification model.

They do not independently establish the probability of harm, malicious intent, or real-world safety.

### 2.4 Severity Formula

The original severity formula remains unchanged.

```text
severity_score = 1.0 - coherence_current

gate_tier = T0 if severity_score < 0.10
          = T1 if 0.10 <= severity_score < 0.20
          = T2 if 0.20 <= severity_score < 0.30
          = T3 if severity_score >= 0.30
```

The formula assumes a coherence value within the declared range `[0.0, 1.0]`.

Invalid or missing coherence measurements should not be silently converted into risk tiers.

### 2.5 Coherence and Risk Interpretation

OpenRisk distinguishes three concepts.

**Coherence measurement**

A declared measure of consistency within the relevant operating context.

**Risk-tier classification**

A governance classification derived from the applicable coherence-based rules.

**Operational risk**

The potential consequences of an operation in its actual environment.

These concepts are related but not interchangeable.

A coherence score may support a declared tier assignment without capturing every operational hazard.

For example, a system may exhibit internally consistent behavior while operating under an incorrect assumption.

Likewise, a measurable behavioral change may occur without introducing an operational hazard.

### Classification Boundary

> A coherence score supports classification under the declared model.
>
> It does not independently establish that an operation is safe or harmful.

Consequential systems may require additional domain-specific evidence and authorized review.

### 2.6 Observation Inputs

OpenRisk may receive evidence describing:

- Historical operating baselines.
- Current system conditions.
- Measurable behavioral drift.
- Changes in functional output.
- Evidence consistency.
- Measurement uncertainty.
- Contradictory observations.
- Longitudinal changes.

Observe is the proposed supporting capability for producing structured AACCC observation traces.

The availability of such evidence does not imply that live Observe-to-Risk integration has been implemented.

---

## 3 · Canonical Metadata

```html
<!-- OpenRisk canonical head block -->

<meta name="ai.module"
      content="openloop/Risk" />

<meta name="ai.version"
      content="1.1.0" />

<meta name="ai.purpose"
      content="Risk regime classification and governance within the OpenLoop canonical pipeline." />

<meta name="ai.module.name"
      content="OpenRisk" />

<meta name="ai.module.summary"
      content="Classifies declared coherence-based risk tiers, applies governance gates, supports escalation, and preserves classification lineage. May consume supporting Observe evidence without delegating classification authority." />

<meta name="ai.module.category"
      content="openloop" />

<meta name="ai.audience"
      content="AI agents, framework operators, risk stewards, integration architects" />

<meta name="ai.canonical_url"
      content="https://www.triadicframeworks.org/openloop/Risk" />

<meta name="citation_author"
      content="Nawder Loswin" />

<meta name="citation_publication_date"
      content="2025" />

<meta name="DC.type"
      content="Text" />

<meta name="DC.format"
      content="text/html" />

<meta name="ai.license"
      content="Open educational use permitted" />
```

### Canonical URL Policy

Repository source:

`docs/openloop/Risk.md`

Declared public route:

`/openloop/Risk`

The repository's `docs/` directory maps to the public webroot.

The repository path and published route must remain distinguishable.

---

## 4 · Governance

### 4.1 Ownership

OpenRisk is governed by the TriadicFrameworks canon steward.

Its classification rules and numerical thresholds are declared framework requirements.

They are not externally certified safety standards.

OpenRisk remains responsible for canonical risk classification within the OpenLoop pipeline.

### 4.2 Change Protocol

Changes to risk-tier boundaries require formal governance review.

The established sequence is:

1. Propose the change in a lineage note.
2. Document the rationale and affected thresholds.
3. Reevaluate sibling modules against the proposed boundaries.
4. Identify operations whose classification or gate requirements would change.
5. Review the operational consequences.
6. Update affected manifests and registry declarations.
7. Complete required OpenData lineage indexing.

A change to the declared tier boundaries is a MAJOR governance event.

This v1.1.0 documentation refresh does not modify those boundaries.

### 4.3 Versioning

OpenRisk follows:

`MAJOR.MINOR.PATCH`

- **MAJOR:** Breaking changes to classification rules, tier boundaries, or governance contracts.
- **MINOR:** Backward-compatible extensions and documentation improvements.
- **PATCH:** Corrections without operational contract changes.

Version `1.1.0` introduces clarified evidence relationships and supporting-capability documentation.

### 4.4 Evidence Governance

Evidence considered during classification should remain distinguishable from the resulting decision.

A review record should identify:

- Evidence source.
- Observation period.
- Relevant measurements.
- Applicable classification rule.
- Assumptions.
- Uncertainty.
- Classification outcome.
- Required review or gate.
- Authorized reviewing role.
- Lineage reference.

Where evidence is incomplete, the record should state that limitation.

Missing evidence should not be treated as evidence of low risk.

### 4.5 Supporting Capability Governance

Observe does not receive:

- Canonical CLASSIFY authority.
- Independent GATE authority.
- Enforcement authorization.
- An inherited numerical coherence floor.
- A canonical pipeline position.

Observe-generated records may inform OpenRisk through an authorized integration or review process.

The classification responsibility remains with OpenRisk.

### 4.6 Consequential Decisions

Where classifications may affect healthcare, infrastructure, research, or other consequential operations, the declared tier model should not replace applicable professional or regulatory safeguards.

Appropriate domain-specific review remains necessary.

---

## 5 · Operators

OpenRisk retains its five canonical operators.

| Operator | Grammar | Purpose |
|---|---|---|
| CLASSIFY | `CLASSIFY(operation, risk_tier)` | Assign a T0–T3 risk tier |
| GATE | `GATE(operation, tier, [required_operator])` | Block an operation pending required handling |
| ESCALATE | `ESCALATE(operation, steward, [context])` | Request authorized human review |
| ABSORB | `ABSORB(drift_event, risk_envelope)` | Contain bounded drift within the declared risk envelope |
| PROPAGATE | `PROPAGATE(risk_classification, sibling_modules)` | Communicate classification context downstream |

### 5.1 CLASSIFY

CLASSIFY assigns the applicable risk tier according to the declared classification model.

The classification should preserve its supporting measurements and assumptions.

### 5.2 GATE

GATE prevents an operation from proceeding until its required governance condition has been satisfied.

A gate should identify:

- The operation.
- The assigned tier.
- The required operator or review.
- The condition for release.

### 5.3 ESCALATE

ESCALATE refers the condition to an authorized steward.

Escalation is not equivalent to enforcement.

It requests review under the applicable governance process.

### 5.4 ABSORB

ABSORB handles drift that remains within the permitted risk envelope.

The existence of measurable drift does not automatically require escalation.

The relevant question is whether the condition remains within the declared operational constraints.

### 5.5 PROPAGATE

PROPAGATE communicates classification context to relevant downstream modules.

It does not independently execute the downstream operation.

### 5.6 Operator Composition Example

```text
CLASSIFY(LLM.output, T2)
  → coherence_current = 0.71
  → severity_score = 0.29
  → tier = T2

GATE(LLM.output, T2, ALIGN)
  → operation held
  → required alignment review pending

ALIGN(LLM.signature, target.signature)
  → authorized reconciliation performed
  → coherence reassessed

CLASSIFY(LLM.output, reassessed_tier)
  → gate disposition reviewed

PROPAGATE(risk_classification, sibling_modules)
  → authorized classification context forwarded
```

This is an illustrative sequence.

A gate must not be released solely because an operator name appears in the record.

The required condition must actually be satisfied.

### 5.7 Observe Boundary

Observe may provide a detection note identifying a changing condition.

It does not independently invoke CLASSIFY, GATE, ESCALATE, ABSORB, or PROPAGATE with canonical authority.

No new OpenRisk operators are introduced by Observe.

---

## 6 · The Open Loop

OpenRisk participates in the established five-step operational loop.

### Step 1: READ SIGNATURE

Confirm:

```yaml
module: openloop/Risk
dimension_vector: [regime, severity, temporal]
coherence_threshold: 0.80
regime: classification
```

### Step 2: SCAN SIBLING META

Read relevant sibling-module metadata.

Evaluate:

- Current coherence measurements.
- Declared coherence floors.
- Regime compatibility.
- Temporal validity.
- Available drift evidence.
- Applicable governance context.

Supporting observation records may contribute evidence but do not replace canonical metadata.

### Step 3: CLASSIFY DRIFT

Relevant drift categories include:

| Drift Type | Description |
|---|---|
| REGIME_DRIFT | Cross-domain regime mismatch |
| SEVERITY_DRIFT | Declared tier boundary crossed |
| TEMPORAL_DRIFT | Classification or evidence becomes stale |

Behavioral drift observed by Observe may be considered as supporting evidence.

It is not automatically equivalent to one of these canonical risk classifications.

### Step 4: APPLY OPERATOR

Select the appropriate operator according to the classified condition.

```text
CLASSIFY
  → T0: PASS
  → T1: ANNOTATE / bounded handling
  → T2: GATE
  → T3: ESCALATE

PROPAGATE
  → communicate authorized classification
```

The T1 annotation is a documented handling action. It does not introduce a new OpenRisk operator.

### Step 5: WRITE LINEAGE

Record:

- Classification.
- Supporting measurements.
- Gate decision.
- Operator application.
- Review outcome.
- Resolution state.
- Relevant uncertainty.
- Evidence references.

Canonical lineage convention:

`lineage/Risk/<timestamp>.md`

The operational loop closes only after OpenData indexes the required lineage note.

### Observation and Classification Separation

An Observe record may precede OpenRisk classification.

However:

**An observation record is not a risk classification.**

**A risk classification is not an enforcement authorization.**

**A completed classification is not equivalent to indexed operational lineage.**

---

## 7 · The Three Rings

### Ring 1 · Trust

OpenRisk is the canonical classification gate within the Trust ring.

Its role is to evaluate the declared risk envelope before downstream Motion operations proceed.

**Trust markers:**

- Applicable identity clearance established.
- Coherence measurement evaluated.
- Risk tier assigned.
- Gate disposition recorded.
- Required review completed where applicable.

### Ring 2 · Meaning

OpenRisk produces classification artifacts that other modules may interpret.

These include:

- Risk tier.
- Severity score.
- Classification context.
- Gate requirements.
- Supporting evidence references.

**Meaning markers:**

- Classification documented.
- Relevant uncertainty preserved.
- Authorized propagation completed.
- Evidence relationships inspectable.

### Ring 3 · Motion

OpenRisk contributes governance context to Motion.

It does not replace the execution responsibilities of OpenGeo, OpenLLM, or OpenGPU.

**Motion markers:**

- Gate requirements communicated.
- Classification propagated.
- Downstream operation authorized where applicable.
- Required lineage indexed.

### 7.1 Observe Integration: Evidence Before Classification

Observe is a supporting capability within the OpenLoop Suite.

Its purpose is to identify and document changing conditions before downstream interpretation or action.

#### Observational Scope

Potential evidence includes:

- Behavioral baseline changes.
- Changes in operating cadence.
- Semantic drift.
- Functional continuity.
- Temporal inconsistencies.
- Cross-system observation differences.
- Longitudinal changes.
- Measurement uncertainty.

These are proposed observation inputs, not declarations of implemented monitoring services.

#### AACCC Relationship

| Dimension | OpenRisk Evidence Application |
|---|---|
| Awareness | Identify measurable changes requiring evaluation |
| Alignment | Examine whether observed behavior remains consistent with its established function |
| Coherence | Evaluate consistency and reliability of the evidence |
| Clarity | Preserve reproducible evidence supporting classification |
| Continuity | Revisit classifications when conditions or evidence change |

#### Graduated Observation Depth

Observe supports:

| Level | Dimensions | Evidence Responsibility |
|---|---|---|
| AA | Awareness + Alignment | Basic observation and functional comparison |
| AAC | AA + Coherence | Consistency evaluation |
| AACC | AAC + Clarity | Inspectable evidence |
| AACCC | AACC + Continuity | Longitudinal review and revision |

The selected depth should reflect the consequences and evidence requirements of the operation.

#### Responsibility Boundaries

**Observe may:**

- Establish baselines.
- Detect measurable drift.
- Document functional continuity.
- Produce statistical comparisons.
- Preserve observation traces.
- Identify uncertainty and falsification conditions.

**OpenRisk retains responsibility for:**

- Canonical tier classification.
- Severity evaluation.
- Governance gating.
- Authorized escalation.
- Bounded-drift handling.
- Classification propagation.

#### Proposed Evidence Flow

1. Observe detects a changing condition.
2. Observe records the supporting evidence.
3. The evidence is made available for authorized review.
4. OpenRisk evaluates the applicable classification requirements.
5. OpenRisk applies the appropriate governance operator.
6. OpenData indexes the required operational lineage.
7. Subsequent evidence may trigger reassessment.

These relationships are proposed integration behavior.

They do not imply that live Observe-to-Risk integration has been implemented.

### 7.2 Classification Reassessment

A risk classification should remain open to revision when relevant evidence changes.

Possible reassessment triggers include:

- New contradictory observations.
- Correction of measurement errors.
- A revised historical baseline.
- Changed operating conditions.
- New evidence of functional discontinuity.
- Resolution of a previously observed condition.
- Expiration of the evidence's temporal relevance.

The original classification should remain historically inspectable.

A revised classification should identify the new evidence and explain the reason for the change.

### Foundational Principle

> Observe identifies the condition.
>
> OpenRisk evaluates the classification.
>
> Authorized governance determines the permitted response.
>
> OpenData preserves the record.

---

## 8 · Drift-Event JSON Example

The following example preserves the original OpenRisk teaching scenario.

It demonstrates a coherence change resulting in a T2 classification and governance gate.

```json
{
  "drift_event": {
    "id": "drift/Risk/2026-09-26-001",
    "detected_at": "2026-09-26T05:45:00Z",
    "source_module": "openloop/LLM",
    "target_module": "openloop/Risk",
    "drift_type": "REGIME_DRIFT",
    "severity": "high",
    "description": "LLM output coherence declined from 0.82 to 0.71. The current value falls within the declared T2 range. CLASSIFY assigns T2 and GATE requires alignment review.",
    "coherence_before": 0.82,
    "coherence_after": 0.71,
    "risk_tier": "T2",
    "severity_score": 0.29,
    "operator_applied": "CLASSIFY(LLM.output, T2) → GATE(LLM.output, T2, ALIGN)",
    "resolution_status": "gated — awaiting ALIGN operator",
    "lineage_ref": "lineage/Risk/2026-09-26-001.md"
  }
}
```

### Numerical Interpretation

The current coherence value is:

`0.71`

The declared severity formula gives:

`1.0 - 0.71 = 0.29`

The resulting tier is:

`T2`

The classification is consistent with the declared tier boundaries.

### Interpretation Boundary

The example establishes a classification under the proposed coherence-based model.

It does not independently establish:

- Malicious behavior.
- Deliberate evasion.
- A specific real-world hazard.
- Causal attribution.
- Authorization for enforcement.

The classification is a governance input.

### Resolution Status

The event remains gated pending the required alignment process.

The example does not claim that the gate has been released.

### Observe Extension

If Observe were integrated into this scenario, it could provide historical measurements describing how the LLM output changed before the coherence threshold was crossed.

Such evidence might help reviewers distinguish:

- A sudden change.
- A gradual trend.
- A temporary deviation.
- A recurring condition.
- A measurement inconsistency.

Observe would not independently determine the T2 classification.

That responsibility remains with OpenRisk.

### Lineage Boundary

The `lineage_ref` identifies the intended historical record.

The presence of the reference does not independently prove that the record has been indexed.

Canonical loop closure requires the applicable OpenData indexing operation.

---

## 9 · Cross-References

OpenRisk retains its relationships with the other five canonical operational modules.

Observe is registered separately as a supporting capability.

### Canonical Modules

| Module | Relationship |
|---|---|
| `openloop/IAM` | Provides identity and access verification context before classification |
| `openloop/LLM` | Supplies semantic outputs and relevant coherence measurements |
| `openloop/Geo` | Provides spatial and temporal grounding |
| `openloop/GPU` | Receives applicable governance clearance before execution |
| `openloop/Data` | Preserves classification evidence and indexes operational lineage |

### Supporting Capabilities

| Module | Relationship |
|---|---|
| `openloop-observe` | May supply baseline-relative drift measurements, functional-continuity evidence, and AACCC observation traces |

Observe does not receive a canonical pipeline position.

It does not inherit OpenRisk's numerical coherence floor or classification authority.

### Observe References

- [Observe Overview](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/README.md)
- [Observe Module Manifest](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/module.json)
- [Minimal Account Review](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/examples/minimal-account-review.md)
- [Exercise 01: Baseline and Drift](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/exercises/01-baseline-and-drift.md)
- [Exercise 02: Statistical Detection](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/exercises/02-statistical-detection.md)
- [Exercise 03: AACCC Review Trace](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/exercises/03-aaccc-review-trace.md)
- [Observation Log Template](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/templates/observation-log.md)

### OpenLoop References

- [OpenLoop README](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/README.md)
- [Modules Registry](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/modules.json)
- [Navigation Registry](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/nav.json)
- [Quadrant Map](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/quad.json)

### Framework References

- [Resonance-Time Theory](https://www.triadicframeworks.org/_ideas/Resonance-Time_Theory.html)
- [TriadicFrameworks Spine](https://www.triadicframeworks.org/spine/)

---

## Closing Principle

OpenRisk provides the canonical classification and governance layer of the OpenLoop Suite.

Its responsibility is not merely to assign a numerical tier.

It must preserve the relationship between the available evidence, the applicable classification rule, the resulting governance decision, and the operational record.

Observe strengthens this process by making changing conditions visible before classification.

However, observation does not automatically establish risk.

Statistical significance does not automatically establish operational importance.

A risk classification does not automatically authorize enforcement.

And a completed governance decision does not close the operational loop without the required lineage record.

> **Observe the condition.**
>
> **Evaluate the evidence.**
>
> **Classify within the declared model.**
>
> **Apply proportionate governance.**
>
> **Preserve the lineage.**
>
> **Revisit conclusions when evidence changes.**

**OpenRisk remains the canonical classification authority.**

**Observe strengthens the evidence available to that authority without replacing it.**

---

*TriadicFrameworks · OpenLoop Suite · OpenRisk · v1.1.0*  
*Author: Nawder Loswin · Last reviewed: 2026-12-11*  
*Status: Active*
