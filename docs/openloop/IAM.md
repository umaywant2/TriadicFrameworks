<img width="1194" height="672" alt="openloop_IAM_" src="https://github.com/user-attachments/assets/5e0ab71d-5c0f-4076-8991-e60a7c47047c" />

# OpenIAM — TriadicFrameworks OpenLoop Surface

> **Name disambiguation:** `openloop` refers to the TriadicFrameworks five-step operational loop: read signature → scan sibling metadata → classify drift → apply operator → write lineage. It does not refer to open-loop control systems in engineering. The `Open` prefix signals aperture: signatures, operators, drift surfaces, and lineage hooks remain available for cross-domain inspection. OpenIAM is the Trust-ring anchor of the six-module operational pipeline. Observe is a supporting capability, not an additional pipeline stage.

---

## 1 · Identity

| Field | Value |
|---|---|
| Module ID | `openloop/IAM` |
| Module name | OpenIAM |
| Suite | TriadicFrameworks OpenLoop |
| Domain | Identity & Access Management |
| Classification | Canonical operational module |
| Pipeline step | 1 |
| Ring layer | Trust (anchor) → Motion → Meaning |
| Canonical version | 1.1.0 |
| Status | Active |
| Coherence floor | 0.85 |
| Principal trust floor | 0.70 |
| Primary verb | VERIFY |
| Author | Nawder Loswin |
| Last reviewed | 2026-12-11 |
| Audience | AI agents, framework operators, security architects, identity stewards |

### Operational identity

OpenIAM establishes identity and access governance for cross-domain operations.

Its responsibilities include:

- Principal identification.
- Credential verification.
- Access-chain validation.
- Delegation.
- Revocation.
- Escalation.
- Cross-domain signature alignment.
- Identity-related lineage evidence.

OpenIAM is the canonical Trust-ring anchor.

A cross-domain operation must satisfy applicable IAM verification requirements before proceeding.

### Declared coherence floor

OpenIAM retains its declared operational coherence floor of `0.85`.

This is the highest numerical coherence floor among the six canonical OpenLoop modules.

The value is a declared design threshold, not an empirically benchmarked security measurement.

When coherence falls below this floor, the applicable OpenRisk GATE or ESCALATE process is required.

### Supporting observation

Observe may provide behavioral evidence relevant to IAM governance.

It does not independently verify credentials, authorize access, or revoke privileges.

**Observation supports verification. It does not replace verification.**

---

## 2 · Architecture

OpenIAM is the identity and access management surface of the TriadicFrameworks OpenLoop Suite.

Its architecture separates:

1. Module signature.
2. Principal registry.
3. Access-chain evaluation.
4. Trust and coherence requirements.
5. Canonical operator execution.
6. Evidence and lineage preservation.

### 2.1 Signature Plane

```yaml
signature:
  module: openloop/IAM
  dimension_vector: [identity, access, temporal]
  regime: governance
  coherence_threshold: 0.85
  operator_affinity:
    - VERIFY
    - REVOKE
    - DELEGATE
    - ESCALATE
    - ALIGN
  rings: [Trust, Motion, Meaning]
  trust_anchor: true
```

The signature establishes OpenIAM's canonical identity and operational relationships.

Supporting capabilities do not modify this signature without an explicit governance decision.

### 2.2 Metadata Plane

```yaml
metadata:
  title: "OpenIAM — Identity & Access Management Surface"
  category: openloop
  domain: IAM
  version: 1.1.0
  status: active
  classification: canonical-pipeline
  pipeline_step: 1
  drift_surface: true
  lineage_hooks: true
  last_reviewed: "2026-12-11"
  canonical_url: "https://www.triadicframeworks.org/openloop/IAM"
```

### 2.3 Principal Registry

The principal registry defines the structured identity claims used by the IAM surface.

Each entry represents a recognized principal, agent, or operator.

```yaml
principal_registry:
  schema_version: 1.0.0

  fields:
    - principal_id: "string — unique principal identifier"
    - trust_score: "float — declared trust level [0.0–1.0]"
    - credential: "string — credential reference"
    - status: "enum — [active, suspended, pending, revoked]"
    - issued_at: "ISO 8601 timestamp"
    - reviewed_at: "ISO 8601 timestamp"

  floor:
    trust_score: 0.70
    note: "Principals below the declared floor fail the trust-score gate and require authorized escalation."
```

The registry describes the proposed IAM data contract.

Its presence in this document does not independently establish a live identity service.

#### Principal status

A principal's status must be evaluated separately from its numerical trust score.

A high trust score does not override:

- Revoked credentials.
- Suspended status.
- Expired authorization.
- Invalid access scope.
- Applicable governance restrictions.

### 2.4 Access Chain

```yaml
access_chain:
  steps:

    - step: 1
      action: READ_SIGNATURE
      gate: "signature.module == openloop/IAM"

    - step: 2
      action: CHECK_PRINCIPAL
      gate: "principal.trust_score >= 0.70"

    - step: 3
      action: VERIFY_CREDENTIAL
      gate: "credential.status == active"

    - step: 4
      action: ISSUE_ACCESS
      outcome: "principal cleared for permitted cross-domain operation"
```

The access chain describes the canonical evaluation sequence.

Actual authorization also depends on credential validity, principal status, permitted scope, and applicable governance requirements.

### 2.5 Trust and Coherence Evaluation

OpenIAM distinguishes principal trust eligibility from module-level coherence.

These measurements evaluate different conditions.

| Measurement | Declared Floor | Responsibility |
|---|---|---|
| Principal trust score | 0.70 | Evaluate principal eligibility |
| Module coherence | 0.85 | Evaluate cross-domain coherence |

#### Principal trust

The principal trust score evaluates a declared eligibility condition.

A score below `0.70` fails the numerical trust gate.

The principal must undergo the applicable escalation or review process.

#### Module coherence

The coherence score evaluates the declared consistency requirements of the operating relationship.

A value below `0.85` requires the applicable OpenRisk GATE or ESCALATE handling.

#### Independent requirements

A principal may satisfy the trust-score requirement while the operation remains below the module coherence floor.

Conversely, a coherent operation does not override a failed principal verification.

Both requirements must be evaluated independently.

#### Authorization boundary

Passing a numerical threshold does not independently establish authorization.

Authorization requires the applicable identity, credential, scope, and governance checks.

> Trust eligibility concerns the principal.
>
> Coherence concerns the operating relationship.
>
> Authorization requires the applicable checks to be satisfied.

---

## 3 · Canonical Metadata

The following metadata describes the OpenIAM canonical surface.

```html
<!-- OpenIAM canonical head block -->

<meta name="ai.module"
      content="openloop/IAM" />

<meta name="ai.version"
      content="1.1.0" />

<meta name="ai.purpose"
      content="Identity and access management open-aperture surface. Trust-ring anchor." />

<meta name="ai.module.name"
      content="OpenIAM" />

<meta name="ai.module.summary"
      content="Exposes IAM signature, principal registry, access chain, canonical operators, drift surface, and lineage hooks. Declared coherence floor: 0.85." />

<meta name="ai.module.category"
      content="openloop" />

<meta name="ai.audience"
      content="AI agents, framework operators, security architects, identity stewards" />

<meta name="ai.canonical_url"
      content="https://www.triadicframeworks.org/openloop/IAM" />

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

### Canonical URL policy

The repository source path is:

`docs/openloop/IAM.md`

The declared public route is:

`/openloop/IAM`

The public webroot maps to the repository's `docs/` directory.

Repository paths and public routes must remain distinguishable.

---

## 4 · Governance

### 4.1 Ownership

OpenIAM is governed by the TriadicFrameworks canon steward.

It serves as the Trust-ring anchor for the six canonical operational modules.

Its identity and access requirements apply to cross-domain operations according to the suite's declared governance model.

### 4.2 Change Protocol

Changes affecting the principal trust floor, coherence threshold, or canonical authorization behavior require formal governance review.

The established process is:

1. Identify the proposed change.
2. Write a lineage note describing the change and rationale.
3. Scan sibling modules for access-chain implications.
4. Classify relevant drift through OpenRisk.
5. Apply the appropriate canonical operator.
6. Update affected manifests and registry declarations.
7. Complete the required OpenData lineage indexing.

A change does not become canonical merely because documentation has been edited.

#### Major governance changes

Changes to the principal trust floor or module coherence floor are MAJOR governance events.

They require corresponding version updates and lineage records.

This v1.1.0 refresh does not modify either floor.

### 4.3 Legacy Stamp

The prior OpenWarden architecture was stamped as legacy on 2026-09-26.

Its historical references remain part of the suite's migration record.

```yaml
legacy:
  root: openloop/IAM

  note: >
    Prior OpenWarden architecture was stamped
    legacy: true as of 2026-09-26.
    New canonical operations use the six-module
    OpenLoop pipeline.

  redirect: "https://www.triadicframeworks.org/openloop/"

  lineage_ref: "lineage/IAM/2026-09-26-legacy.md"
```

Historical lineage references must not be silently rewritten to reflect newer terminology.

### 4.4 Versioning

OpenIAM follows:

`MAJOR.MINOR.PATCH`

- **MAJOR:** Breaking architectural or governance changes.
- **MINOR:** Backward-compatible capability or documentation extensions.
- **PATCH:** Corrections that do not change operational contracts.

Version `1.1.0` introduces documentation clarification and supporting-capability relationships.

It does not introduce new canonical IAM operators or change numerical thresholds.

### 4.5 Supporting Capability Governance

Observe is registered separately from the canonical pipeline.

Its presence does not grant:

- IAM operator authority.
- Credential-management privileges.
- Access-decision authority.
- Canonical risk-classification authority.
- An inherited numerical coherence floor.

Observe-generated evidence must remain subject to the same authorization and review boundaries as other external evidence inputs.

---

## 5 · Operators

OpenIAM preserves its five canonical operators.

| Operator | Grammar | Purpose |
|---|---|---|
| VERIFY | `VERIFY(principal, access_chain)` | Confirm identity and credential |
| REVOKE | `REVOKE(principal.credential, reason)` | Invalidate credential |
| DELEGATE | `DELEGATE(principal, target_scope, [expiry])` | Transfer permitted access scope |
| ESCALATE | `ESCALATE(principal, steward, [context])` | Request authorized human review |
| ALIGN | `ALIGN(IAM.signature, sibling.signature)` | Reconcile cross-domain signatures |

### 5.1 Operator Composition Example

The following is an illustrative authorization sequence.

```text
VERIFY(agent_007, access_chain)
  → FAIL
  → trust_score 0.55 < floor 0.70

ESCALATE(
  agent_007,
  steward,
  context="trust_score below declared floor"
)

  → authorized steward reviews principal
  → credential and access scope evaluated
  → revised trust_score recorded as 0.72
  → valid credential confirmed
  → permitted scope confirmed

VERIFY(agent_007, access_chain)
  → PASS
  → applicable principal checks satisfied
```

The revised trust score is not sufficient by itself.

The example assumes that the authorized steward has completed the other required verification checks.

### 5.2 Operator Boundaries

Canonical IAM operators remain responsible for identity and access operations.

Supporting observation processes may provide evidence but do not invoke these operators independently without the required authorization.

### 5.3 Observe Relationship

Observe may identify changes in access-related behavior.

For example:

- Unusual changes in access frequency.
- Changes in credential-use patterns.
- Changes in authorization scope.
- Changes in temporal access behavior.

These observations may inform authorized IAM review.

They do not independently constitute a VERIFY failure, credential revocation, or authorization decision.

No new canonical operators are introduced by this relationship.

---

## 6 · The Open Loop

OpenIAM participates in the established five-step operational loop.

### Step 1: READ SIGNATURE

Confirm:

- Module identity.
- Dimension vector.
- Governance regime.
- Coherence floor.
- Operator affinity.
- Trust-anchor declaration.

Expected signature:

```yaml
module: openloop/IAM
dimension_vector: [identity, access, temporal]
coherence_threshold: 0.85
trust_anchor: true
```

### Step 2: SCAN SIBLING META

Compare relevant sibling-module metadata.

Evaluate potential mismatches involving:

- Identity claims.
- Access relationships.
- Temporal context.
- Signature compatibility.
- Coherence requirements.

Supporting observation evidence may contribute context but does not alter canonical module signatures.

### Step 3: CLASSIFY DRIFT

OpenRisk retains responsibility for canonical drift classification.

Relevant IAM drift categories include:

| Drift Type | Description |
|---|---|
| IDENTITY_DRIFT | Principal claim conflict |
| ACCESS_DRIFT | Access-scope boundary violation |
| TEMPORAL_DRIFT | Credential expiry or recency inconsistency |
| COHERENCE_DRIFT | Declared coherence requirement not satisfied |

A measured behavioral change is not automatically an IAM governance violation.

Observe may identify a changing condition before sufficient evidence exists for classification.

### Step 4: APPLY OPERATOR

Select the appropriate canonical operator.

Possible operators include:

- VERIFY
- REVOKE
- DELEGATE
- ESCALATE
- ALIGN

The selected operation must satisfy applicable authorization and governance requirements.

### Step 5: WRITE LINEAGE

Record the operational event and its resolution.

Canonical lineage convention:

`lineage/IAM/<timestamp>.md`

The record should identify:

- Relevant principal.
- Observed condition.
- Classification.
- Operator applied.
- Authorization context.
- Resolution.
- Supporting evidence.
- Remaining uncertainty.

OpenData must index the required lineage note before the canonical loop is considered closed.

### Observation and Loop Closure

Observe may produce an inspectable observation record before or during an IAM review.

That record is not equivalent to canonical loop closure.

The operational loop remains subject to OpenData indexing.

> Observe identifies changing conditions.
>
> OpenIAM applies identity and access governance.
>
> OpenRisk handles applicable classification.
>
> OpenData preserves the required lineage.

---

## 7 · The Three Rings

### Ring 1 · Trust

OpenIAM is the Trust-ring anchor.

It establishes the identity and access context required for cross-domain operations.

**Trust markers:**

- `trust_anchor: true`
- Current principal registry.
- Valid credential references.
- Applicable principal trust requirements satisfied.
- Declared coherence floor evaluated.
- Authorized access scope confirmed.

A numerical score alone is not sufficient to establish authorization.

### Ring 2 · Motion

After Trust clearance, IAM provides the authorization context required for downstream operator execution.

**Motion markers:**

- VERIFY returns PASS.
- Applicable access scope is established.
- Authorized delegation is recorded where relevant.
- Access-chain requirements are satisfied.

IAM does not replace the execution responsibilities of OpenGPU or other canonical modules.

### Ring 3 · Meaning

IAM participates in Meaning through signature alignment, interpretation of identity-related drift, and evidence preservation.

**Meaning markers:**

- Relevant signature inconsistencies identified.
- ALIGN applied where required.
- Coherence requirements evaluated.
- Resolution documented.
- Required lineage indexed through OpenData.

### 7.1 Observe Integration: Identity and Access Evidence

Observe is a cross-cutting supporting capability within the OpenLoop Suite.

Its purpose is to make changing conditions visible before downstream interpretation or action.

#### Observational scope

Potential IAM-related observations include:

- Authentication-activity changes.
- Access-request frequency changes.
- Credential-use pattern changes.
- Authorization-scope changes.
- Principal activity over time.
- Differences between historical and current access behavior.

These are proposed observation categories.

They do not imply that live IAM monitoring has been implemented.

#### AACCC relationship

| Dimension | IAM Observation Application |
|---|---|
| Awareness | Identify observable access-behavior changes |
| Alignment | Compare current activity with established authorization context |
| Coherence | Evaluate consistency across identity and access evidence |
| Clarity | Produce inspectable observation records |
| Continuity | Preserve evidence and revisit interpretations |

#### Graduated operating levels

Observe supports:

| Level | Dimensions | Purpose |
|---|---|---|
| AA | Awareness + Alignment | Recognize and contextualize change |
| AAC | AA + Coherence | Evaluate evidence consistency |
| AACC | AAC + Clarity | Produce reproducible evidence |
| AACCC | AACC + Continuity | Preserve and revisit conclusions |

The appropriate operating level should reflect the consequences and evidence requirements of the activity.

These levels do not replace IAM authorization requirements.

#### Responsibility boundaries

**Observe may:**

- Establish historical baselines.
- Measure behavioral drift.
- Document changing access patterns.
- Record uncertainty.
- Support authorized review.

**OpenIAM retains responsibility for:**

- Principal verification.
- Credential validation.
- Access authorization.
- Delegation.
- Revocation.
- IAM escalation.

#### Proposed evidence flow

1. Observe records a measurable condition.
2. The evidence is made available for authorized review.
3. OpenIAM evaluates applicable identity and access requirements.
4. OpenRisk performs classification or escalation where required.
5. OpenData preserves the operational lineage.

These are proposed integration relationships.

They are not claims of completed production integrations.

#### Foundational principle

> Observe makes changing access conditions visible.
>
> OpenIAM determines whether identity and access requirements are satisfied.
>
> OpenData preserves the operational record.

---

## 8 · Drift-Event JSON Example

The following historical-style example illustrates identity-related drift and subsequent review.

It preserves the original teaching scenario while making the distinction between principal trust and module coherence explicit.

```json
{
  "drift_event": {
    "id": "drift/IAM/2026-09-26-001",
    "detected_at": "2026-09-26T05:00:00Z",
    "source_module": "openloop/LLM",
    "target_module": "openloop/IAM",
    "drift_type": "IDENTITY_DRIFT",
    "severity": "high",
    "description": "Principal trust score 0.55 is below the declared floor of 0.70. VERIFY fails and authorized review is required.",
    "principal_id": "agent_007",
    "trust_score_presented": 0.55,
    "trust_score_floor": 0.70,
    "coherence_before": 0.65,
    "coherence_floor": 0.85,
    "coherence_after": 0.87,
    "operator_applied": "ESCALATE(agent_007, steward) → VERIFY(agent_007, access_chain)",
    "resolution_status": "resolved",
    "lineage_ref": "lineage/IAM/2026-09-26-001.md"
  }
}
```

### Interpretation

The example contains two separate conditions.

**Principal trust condition**

`0.55 < 0.70`

The principal fails the declared numerical trust requirement.

**Module coherence condition**

`0.65 < 0.85`

The operation is below the declared module coherence floor.

Both conditions require appropriate handling.

The later coherence value of `0.87` exceeds the declared floor.

The revised principal trust score of `0.72` exceeds its separate floor.

Neither numerical result independently proves that all authorization requirements have been satisfied.

### Evidence limitations

The example is illustrative.

It does not demonstrate a live identity service, credential exchange, or operational security validation.

---

## 9 · Worked Example — Full Drift Cycle

This example demonstrates the five-step OpenLoop sequence using a fictional principal.

### Step 1 · Read Signature

The agent reads the OpenIAM signature.

Relevant declarations:

```yaml
dimension_vector: [identity, access, temporal]
coherence_threshold: 0.85
trust_anchor: true
```

### Step 2 · Scan Sibling Metadata

Principal `agent_007` is associated with the OpenLLM surface.

The presented principal trust score is:

`0.55`

The declared IAM principal trust floor is:

`0.70`

The presented score is below the required floor.

The operation also reports module coherence of `0.65`, below the separate coherence floor of `0.85`.

### Step 3 · Classify Drift

```text
Principal trust:

0.55 < 0.70
→ Principal trust requirement failed
→ IDENTITY_DRIFT review

Module coherence:

0.65 < 0.85
→ Module coherence requirement failed
→ COHERENCE_DRIFT review
```

OpenRisk retains responsibility for the applicable canonical classification and gating process.

The example uses the original illustrative high-severity classification.

### Step 4 · Apply Operator

```text
VERIFY(agent_007, access_chain)
  → FAIL
  → trust_score below declared floor

ESCALATE(
  agent_007,
  steward,
  context="trust_score 0.55 below floor 0.70"
)

  → authorized steward reviews principal record
  → credential validity evaluated
  → principal status evaluated
  → permitted access scope evaluated
  → revised trust_score recorded as 0.72
  → valid credential confirmed

VERIFY(agent_007, access_chain)
  → PASS
  → applicable principal checks satisfied
```

### Verification and Coherence Interpretation

The revised principal trust score of `0.72` satisfies the declared principal floor of `0.70`.

The separately reported module coherence value of `0.87` exceeds the declared coherence floor of `0.85`.

The example assumes that the authorized steward also validates the principal's credential, status, and permitted access scope.

The two measurements must not be substituted for one another.

A successful VERIFY result depends on the applicable principal-verification requirements.

The cross-domain operation must also satisfy its separate coherence and governance requirements.

### Step 5 · Write Lineage

The illustrative operational record is associated with:

`lineage/IAM/2026-09-26-001.md`

The canonical process requires OpenData to index the lineage note.

The loop is considered closed only after that indexing requirement is satisfied.

### Post-Event State

```yaml
principal:
  id: agent_007
  trust_score_before: 0.55
  trust_score_after: 0.72
  trust_floor: 0.70
  verification: PASS

module:
  coherence_before: 0.65
  coherence_after: 0.87
  coherence_floor: 0.85

resolution:
  status: closed
  operator_sequence:
    - VERIFY_FAIL
    - ESCALATE
    - VERIFY_PASS

lineage:
  reference: lineage/IAM/2026-09-26-001.md
  terminal_module: OpenData
  indexing_required: true
```

### Observe Extension

If Observe were integrated into this scenario, it could contribute a historical comparison of the principal's observable access behavior.

For example, it might identify a change in authentication frequency relative to an established baseline.

That observation would not independently determine whether the principal should be authorized.

Instead, the evidence could be considered during the existing IAM and OpenRisk review processes.

### Interpretation Boundary

The example demonstrates:

- A failed principal trust requirement.
- A separate coherence requirement.
- Authorized escalation.
- Subsequent verification.
- Required lineage preservation.

It does not establish that changing a trust score alone restores authorization.

It also does not imply that Observe has been implemented as a live IAM monitoring service.

---

## 10 · Cross-References

OpenIAM retains its relationships with the other five canonical operational modules.

Observe is registered separately as a supporting capability.

### Canonical Modules

| Module | Relationship |
|---|---|
| `openloop/LLM` | Semantic signature alignment and IAM verification context |
| `openloop/Risk` | Risk classification, gating, and escalation |
| `openloop/Geo` | Temporal grounding and recency context |
| `openloop/GPU` | Execution substrate requiring applicable IAM clearance |
| `openloop/Data` | Evidence indexing and canonical lineage closure |

### Supporting Capabilities

| Module | Relationship |
|---|---|
| `openloop-observe` | May supply behavioral drift evidence and AACCC observation traces for authorized IAM review |

Observe does not receive a canonical pipeline position.

It does not inherit OpenIAM's coherence floor or operator authority.

### Observe References

- [Observe Overview](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/README.md)
- [Observe Module Manifest](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/module.json)
- [Minimal Account Review](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/examples/minimal-account-review.md)
- [Observation Log Template](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/Observe/templates/observation-log.md)

### OpenLoop References

- [OpenLoop Suite README](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/README.md)
- [OpenLoop Module Registry](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/modules.json)
- [OpenLoop Navigation Registry](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/nav.json)
- [OpenLoop Structural Map](https://github.com/umaywant2/TriadicFrameworks/blob/main/docs/openloop/quad.json)

### Framework References

- [Resonance-Time Theory](https://www.triadicframeworks.org/_ideas/Resonance-Time_Theory.html)
- [TriadicFrameworks Spine](https://www.triadicframeworks.org/spine/)

---

## Closing Principle

OpenIAM establishes the identity and access conditions under which cross-domain operations may proceed.

Its Trust-ring responsibilities remain distinct from observation, risk classification, execution, and lineage indexing.

Observe may strengthen IAM governance by making changes in access-related behavior visible.

But observation does not replace verification.

A measured change does not automatically indicate unauthorized activity.

A valid credential does not automatically justify every requested operation.

A successful trust-score comparison does not independently establish authorization.

And a resolved operational event is not complete without its required lineage record.

> **Observe the condition.**
>
> **Verify the principal.**
>
> **Evaluate the operating context.**
>
> **Apply authorized governance.**
>
> **Preserve the lineage.**

**OpenIAM remains the Trust-ring anchor.**

**Observe strengthens its evidence without assuming its authority.**

---

*TriadicFrameworks · OpenLoop Suite · OpenIAM · v1.1.0*  
*Author: Nawder Loswin · Last reviewed: 2026-12-11*  
*Status: Active*
