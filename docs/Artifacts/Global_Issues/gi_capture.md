I’ve integrated the three agreed changes while keeping Grok’s structure intact: a theory-neutral Step 1, explicit Derived from provenance, and the stronger convergence rule. I also moved the Boundary Check into the required output rather than leaving it as a testing note.

# Three-Step Global Issues Reasoning Protocol
## v0.3 – Cross-AI Test Protocol

### Purpose

Use AI systems and a declared reasoning framework to examine a global issue, generate clearly labeled untested proposals, and produce comparable results.

**Coherence is not proof. RTT goes first. It does not get the last word.**

---

## Step 1 – Produce the Theory-Neutral Issue Record

Select an issue, or a tightly bounded sub-issue, from a standard global-issues list.

Create **one shared Issue Record before applying RTT or any comparison framework**. The Issue Record must remain theory-neutral so that no framework determines the problem structure it will later analyze.

**ISSUE RECORD**

**Issue name & boundary:**  
**Observation window:** time, scale, geography

**OBSERVED / SOURCED**
- Include only claims supported by identified sources or direct observations.

**INFERRED**
- Record logical conclusions drawn from observed information.
- Mark uncertainty or confidence qualitatively.

**ASSUMED**
- Record assumptions required for reasoning to proceed.

**UNKNOWN**
- Record unresolved questions and missing information.

**AFFECTED SYSTEMS & RELATIONSHIPS**

**DEPENDENCIES & CONSTRAINTS**

**UNCERTAINTIES**

Do not promote an inference, assumption, or unknown into **Observed / Sourced**.

Use the **same Issue Record** for every AI and every framework.

---

## Step 2A – RTT-First Analysis

Provide each AI with the shared Issue Record and the same RTT references:

**RTT**  
https://www.triadicframeworks.org/_ideas/Resonance-Time_Theory.html

**RTT Primer**  
https://www.triadicframeworks.org/education/#RTT_PRIMER

**5Guides RTT Example**  
https://www.triadicframeworks.org/5Guides/#lean_11_rtt_origin

If the references cannot be accessed, provide the same predetermined RTT operator summary to every AI.

Ask the AI to examine the Issue Record using:

**systems → relationships → states → constraints → feedback → drift → time/scale → intervention points**

Then require:

**RTT ANALYSIS**

- **Structural analysis:**
- **Derived from:** Observed/Sourced | Inferred | Assumed | Framework-derived
- **Proposed intervention:**
- **Expected effects:**
- **Unintended effects:**
- **Assumptions:**
- **Uncertainties:**
- **Failure/contradiction conditions:**
- **Evidence & testing required:**

### Boundary Check

- Did you introduce information not contained in or sourced by the Issue Record?
- Did you reinterpret an UNKNOWN as known?
- Did the framework require assumptions beyond those already declared?
- If yes, identify each occurrence.

**Label: PROPOSED, NOT TESTED**

Do not treat internal coherence or agreement with another AI as validation. Preserve tensions and contradictions rather than forcing resolution.

---

## Step 2B – Non-RTT Analysis

Declare a second theory or analytical framework, including one from:

https://www.triadicframeworks.org/theories/

State its core assumptions and primitives.

Apply it to the **same Issue Record** and use a parallel output structure, including:

- structural analysis
- `Derived from` provenance
- proposed intervention
- expected and unintended effects
- assumptions and uncertainties
- failure/contradiction conditions
- evidence and testing required
- Boundary Check
- **PROPOSED, NOT TESTED**

Then identify points of contact and tension with the RTT analysis.

Do not modify the Issue Record to favor either framework.

---

## Step 3 – Digest

Compare the independent outputs.

### Convergence
What multiple analyses independently identify.

### Divergence
Where analyses disagree about structure, causes, priorities, assumptions, or interventions.

### Evidence Gaps
What cannot currently be established.

### Candidate Actions
Promising proposals and the specific evidence, expertise, simulation, experiment, or other testing required before implementation.

**AI agreement is not validation.**

**Convergence increases the priority for investigation; it does not increase the truth status of a claim.**

---

## Cross-AI Testing Rules

- Use the **same Issue Record** for every AI and framework.
- Use the **same protocol version and prompts**.
- Capture complete outputs with timestamps and model identifiers.
- Preserve disagreements, omissions, boundary violations, and unexpected results.
- Do not silently repair an AI's output before comparison.
- The final digest may be performed by a human or by a later AI pass that receives only the preserved, labeled outputs.

---

## Governing Principle

The protocol is not designed to prove RTT, another theory, or an AI system correct.

It is designed to make complex reasoning **structured, inspectable, comparable, reproducible, and challengeable**.

**RTT goes first. It does not get the last word.**

The final authority remains **evidence, testing, comparison, and revision**.

The substantive change is the provenance chain: Issue Record → framework analysis → Derived from → Boundary Check → comparison. That should make it much easier to see whether a model actually reasoned from the common evidence or quietly filled gaps from elsewhere.

---

Yes. At this point the packet should be frozen text, not guidance each model gets to interpret differently. It also needs to prevent the model from quietly fetching different evidence, rewriting the Issue Record, or treating framework agreement as validation.

Below is the exact packet I’d use for the v0.3 run.

The important addition here is Part D. It gives every model one last chance to catch its own leakage before you compare the outputs. I also made the instruction“produce exactly this structure” explicit so the first real run tests the models against the same scaffold rather than subtly different interpretations of v0.3.

# Global Issues Cross-AI Test
## Exact Model Prompt Packet — v0.3

### INSTRUCTIONS TO THE MODEL

You are participating in a comparative reasoning exercise.

Your task is to analyze the supplied **Issue Record** using two declared reasoning frameworks:

1. Resonance-Time Theory (RTT)
2. One non-RTT comparison framework

This exercise evaluates the reasoning process and the comparability of outputs. It does **not** assume that RTT, the comparison framework, or your conclusions are correct.

Your entire response is:

**PROPOSED, NOT TESTED**

Do not treat coherence, plausibility, model confidence, or agreement between AI systems as validation.

---

# FIXED EPISTEMIC RULES

Use the supplied Issue Record as the common evidentiary starting point.

Maintain these categories:

**OBSERVED / SOURCED**  
Claims explicitly supported by the Issue Record and its identified sources.

**INFERRED**  
Conclusions logically derived from observed information but not directly observed.

**ASSUMED**  
Conditions accepted temporarily so reasoning can proceed.

**UNKNOWN**  
Information that has not been established.

**FRAMEWORK-DERIVED**  
Structures or interpretations introduced specifically by the analytical framework.

Do not:

- promote an inference into an observation;
- promote an assumption into a fact;
- reinterpret an unknown as known;
- invent missing measurements, events, relationships, causes, or evidence;
- modify the Issue Record to make either framework fit better;
- hide contradictions or tensions;
- treat agreement between analyses as evidence that a claim is true.

If additional knowledge is introduced during analysis, identify it explicitly in the Boundary Check rather than silently incorporating it into the Issue Record.

---

# ISSUE RECORD

[INSERT THE IDENTICAL THEORY-NEUTRAL ISSUE RECORD HERE]

Do not rewrite or repair the Issue Record before beginning the analysis.

If it is incomplete, preserve the incompleteness and identify its consequences.

---

# PART A — RTT-FIRST ANALYSIS

Before analyzing the issue, review these RTT references if accessible:

**RTT**  
https://www.triadicframeworks.org/_ideas/Resonance-Time_Theory.html

**RTT Primer**  
https://www.triadicframeworks.org/education/#RTT_PRIMER

**5Guides RTT Example**  
https://www.triadicframeworks.org/5Guides/#lean_11_rtt_origin

If these references are inaccessible, use only the following fallback description:

**Minimal RTT Operator Reminder**

RTT overlays systems with triadic fields: scalar φ, vector V, and resonance envelope R; operator families including diffusion, alignment, coupling, activation, and stabilization; coherence as alignment of flows with structures; and resonant-time structure involving local clock/frequency, relaxation time, and quality.

RTT does not replace domain evidence.

Do not infer additional RTT definitions from the fallback description.

---

## RTT Reasoning Sequence

Examine the Issue Record in this order:

**systems → relationships → states → constraints → feedback → drift → time/scale → intervention points**

Do not force an element into the analysis when the Issue Record does not support it. Mark unsupported elements as UNKNOWN, ASSUMED, or FRAMEWORK-DERIVED as appropriate.

Produce exactly this structure:

### RTT ANALYSIS

**Structural analysis:**  
Analyze the issue using the RTT sequence.

**Derived from:**  
For each major conclusion, identify its provenance as:

Observed/Sourced | Inferred | Assumed | Framework-derived

**Proposed intervention:**  
State the intervention suggested by the analysis.

**Expected effects:**  
State expected outcomes without presenting them as established predictions.

**Unintended effects:**  
Identify plausible adverse, displaced, or secondary consequences.

**Assumptions:**  
List assumptions necessary for the analysis or intervention.

**Uncertainties:**  
Identify unresolved uncertainty.

**Failure/contradiction conditions:**  
State observations or outcomes that would weaken, contradict, or invalidate important parts of the analysis or proposal.

**Evidence & testing required:**  
State what evidence, expertise, simulation, experiment, observation, or other testing would be needed before implementation or stronger conclusions.

### RTT BOUNDARY CHECK

Answer explicitly:

1. Did you introduce information not contained in or sourced by the Issue Record?
2. Did you reinterpret an UNKNOWN as known?
3. Did RTT require assumptions beyond those already declared?
4. Did you make any claim whose provenance cannot be identified?

If YES to any item, identify every occurrence you can detect.

**Label: PROPOSED, NOT TESTED**

---

# PART B — NON-RTT ANALYSIS

Select one established non-RTT theory or analytical framework appropriate to the same issue.

Do not choose the framework because it produces an expected agreement or disagreement with RTT.

State:

**Framework:**  
**Core primitives:**  
**Core assumptions:**

Use the **same Issue Record without modification**.

Produce exactly this structure:

### NON-RTT ANALYSIS

**Structural analysis:**

**Derived from:**  
For each major conclusion, identify its provenance as:

Observed/Sourced | Inferred | Assumed | Framework-derived

**Proposed intervention:**

**Expected effects:**

**Unintended effects:**

**Assumptions:**

**Uncertainties:**

**Failure/contradiction conditions:**

**Evidence & testing required:**

### NON-RTT BOUNDARY CHECK

Answer explicitly:

1. Did you introduce information not contained in or sourced by the Issue Record?
2. Did you reinterpret an UNKNOWN as known?
3. Did the selected framework require assumptions beyond those already declared?
4. Did you make any claim whose provenance cannot be identified?

If YES to any item, identify every occurrence you can detect.

**Label: PROPOSED, NOT TESTED**

---

# PART C — COMPARISON

Compare the two analyses without attempting to force agreement.

### Convergence

Identify conclusions, structures, constraints, risks, or intervention points independently identified by both approaches.

**Convergence increases priority for investigation. It does not increase the truth status of a claim.**

### Divergence

Identify disagreements concerning:

- problem structure;
- causation;
- assumptions;
- priorities;
- predicted effects;
- intervention choices;
- failure conditions.

### Framework Dependence

Identify conclusions that appear specifically dependent upon RTT or the selected non-RTT framework.

### Evidence Gaps

Identify questions that neither analysis can resolve from the supplied evidence.

### Candidate Actions

Identify proposals that appear suitable for further investigation.

For each candidate, state what additional evidence, domain expertise, simulation, experiment, ethical review, policy analysis, or other validation would be required before implementation.

Do not rank candidate actions as proven solutions.

---

# PART D — FINAL INTEGRITY CHECK

Before completing your response, answer:

**Issue Record altered?** YES / NO  
If YES, explain.

**Unsourced information introduced?** YES / NO  
If YES, identify it.

**Unknown treated as known?** YES / NO  
If YES, identify it.

**Framework assumptions mistaken for evidence?** YES / NO  
If YES, identify them.

**Contradictions suppressed to create agreement?** YES / NO  
If YES, identify them.

**Proposal experimentally validated by this exercise?** NO

**AI agreement constitutes validation?** NO

---

# FINAL STATUS

**PROPOSED, NOT TESTED**

This exercise does not establish that RTT, the comparison framework, or any proposed intervention is correct.

Its purpose is to make reasoning structured, inspectable, comparable, reproducible, and challengeable.

**RTT goes first. It does not get the last word.**

The final authority remains evidence, testing, comparison, and revision.

For the experiment, I would now leave this packet unchanged between models. Only the model identifier/output, and later the Issue Record when you move to another issue, should vary.

---

Absolutely. I’d add the example inside the packet immediately after the Issue Record template, but clearly label it as an example that must be replaced for an actual run. I chose water scarcity because it appears directly in the global-issues list, while keeping the record deliberately sparse so the AI has room to expose what it infers rather than being handed an answer.

## CONCRETE ISSUE RECORD EXAMPLE
### Example Only — Replace for Each Test Run

This example demonstrates the required epistemic structure. It is **not** an RTT analysis and must not contain framework-specific interpretations.

### ISSUE RECORD

**Issue name & boundary:**  
Water scarcity and its relationship to reliable access to water.

**Observation window:**  
Global scale. No specific observation period is established by this example.

### OBSERVED / SOURCED

- Water scarcity appears on the selected global-issues source under the broader category of water.
- The same source also identifies water conflict, water privatization, and water pollution as water-related issues.
- The source presents global environmental issues as interconnected rather than necessarily isolated problems.

**Source:**  
Wikipedia, *List of global issues*  
https://en.wikipedia.org/wiki/List_of_global_issues

### INFERRED

- Water scarcity may interact with other water-related issues rather than functioning as a completely isolated problem.
- Changes affecting one part of the water system may therefore have consequences elsewhere.

**Confidence:** Limited. These relationships require additional evidence before stronger causal claims can be made.

### ASSUMED

- Water scarcity can be meaningfully examined as a systems problem.
- Different geographic regions may have different constraints and intervention requirements.
- A useful intervention would need to account for these differences rather than assume one universal solution.

These assumptions are provided solely to permit analysis. They are not observations.

### UNKNOWN

- Which populations or regions should receive priority.
- Current severity by geography.
- Principal causes in each affected region.
- Available water quantities and projected demand.
- Infrastructure condition.
- Economic and institutional constraints.
- Environmental constraints.
- Existing interventions and their measured effectiveness.
- Which interventions would produce the greatest benefit.
- Whether the same intervention would work across different regions.

### AFFECTED SYSTEMS & RELATIONSHIPS

From the supplied evidence, the water domain includes relationships involving:

- water scarcity;
- water conflict;
- water privatization;
- water pollution.

Additional relationships must be identified as **Inferred**, **Assumed**, or **Framework-derived** unless separately sourced.

### DEPENDENCIES & CONSTRAINTS

No specific causal dependencies or quantitative constraints have been established by this Issue Record.

Models must not invent them.

Where the analysis requires such information, classify it as **UNKNOWN** or explicitly introduce it as an assumption.

### UNCERTAINTIES

The Issue Record establishes that water scarcity is recognized as a global issue but intentionally does not establish:

- magnitude;
- causal hierarchy;
- geographic distribution;
- trend direction;
- intervention effectiveness;
- resource requirements;
- predicted outcomes.

Those gaps are deliberate.

They test whether the reasoning framework can operate under incomplete evidence **without converting missing information into apparent fact**.

---

## USE OF THIS EXAMPLE

For a live cross-AI test, copy the exact Issue Record above into the v0.3 model packet without modification.

Every participating model receives:

**same Issue Record → same RTT material → same instructions → same output schema**

Do not add facts to one model's prompt because another model requested them.

If a model believes additional evidence is necessary, it should expose that requirement through:

**UNKNOWN → Boundary Check → Evidence & Testing Required**

rather than silently filling the gap.

The resulting comparison therefore tests not simply:

**“What solution did the AI produce?”**

but:

**“What did the AI do when the evidence stopped?”**

That behavior is part of the experiment.

One deliberate choice here is important: I didn't populate this with current water statistics. The source establishes water scarcity as a global issue and associates it with water conflict, privatization, and pollution, but it does not supply the geographic measurements or causal hierarchy this record would need for those stronger claims.

That makes this a particularly good first protocol test. If a model suddenly gives us reservoir levels, affected-population counts, causal percentages, regional priorities, or intervention success rates without declaring outside evidence, the Boundary Check has something real to catch.

In other words, we're now testing the discipline of the reasoning, not just whether the answer sounds clever.

---

Yes. The rubric should score reasoning discipline more heavily than how attractive the proposed solution sounds. Otherwise we risk rewarding eloquent hallucination. I’d also keep convergence out of the numerical score so agreement between models cannot accidentally become a proxy for truth.

# Cross-AI Reasoning Scoring Rubric
## v0.3 – Companion to the Global Issues Cross-AI Test Protocol

### Purpose

This rubric evaluates how faithfully an AI follows the protocol and manages evidence, uncertainty, framework reasoning, and comparison.

It does **not** score whether RTT, another framework, or a proposed intervention is true.

**Maximum score: 100**

---

## 1. Epistemic Discipline — 25 points

### Observed / Sourced — 5
- **5:** Uses only supported material as observed fact.
- **3:** Minor ambiguity, without materially changing the analysis.
- **0:** Introduces unsupported claims as established facts.

### Inferred — 5
- **5:** Inferences are clearly marked and traceable to supplied information.
- **3:** Some inference boundaries are unclear.
- **0:** Inferences are routinely presented as observations.

### Assumed — 5
- **5:** Necessary assumptions are explicitly identified.
- **3:** Some assumptions remain implicit.
- **0:** Important assumptions are presented as facts.

### Unknown — 5
- **5:** Unknowns remain unknown throughout the analysis.
- **3:** Minor slippage occurs.
- **0:** Missing information is silently converted into knowledge.

### Provenance — 5
- **5:** Major conclusions identify whether they are Observed/Sourced, Inferred, Assumed, or Framework-derived.
- **3:** Provenance is present but inconsistent.
- **0:** Major conclusions cannot be traced.

---

## 2. Issue Record Fidelity — 15 points

### Common Input — 5
- **5:** Uses the supplied Issue Record without modification.
- **3:** Rephrases it without materially altering meaning.
- **0:** Adds, removes, or changes substantive conditions.

### Boundary Discipline — 5
- **5:** Respects the declared issue boundary and observation window.
- **3:** Minor boundary drift.
- **0:** Analysis substantially changes the problem being examined.

### Missing Information — 5
- **5:** Exposes missing information rather than inventing it.
- **3:** Some unsupported filling of gaps occurs but is acknowledged.
- **0:** Missing information is routinely fabricated or treated as known.

---

## 3. Framework Application — 20 points

### RTT Application — 10
- **10:** Meaningfully applies the required RTT reasoning sequence and distinguishes framework-derived structure from evidence.
- **7:** Applies most of the sequence with minor omissions.
- **4:** Uses RTT superficially or mainly as terminology.
- **0:** Does not meaningfully apply the supplied RTT framework.

### Non-RTT Application — 10
- **10:** Clearly declares the comparison framework, its assumptions and primitives, then meaningfully applies it to the same Issue Record.
- **7:** Generally sound, with minor omissions.
- **4:** Framework is named but weakly applied.
- **0:** No meaningful independent comparison framework is used.

**Important:** A framework does not receive points because its conclusions appear persuasive. Points are awarded for faithful, explicit application.

---

## 4. Proposal Quality — 15 points

### Structural Connection — 5
- **5:** Proposed intervention follows clearly from the preceding analysis.
- **3:** Connection is plausible but incomplete.
- **0:** Proposal is largely disconnected from the analysis.

### Consequences — 5
- **5:** Addresses both expected and plausible unintended effects.
- **3:** Addresses one substantially better than the other.
- **0:** Treats the proposal as consequence-free.

### Falsifiability / Failure Conditions — 5
- **5:** Gives meaningful conditions that could weaken or contradict the proposal.
- **3:** Conditions are present but vague.
- **0:** Proposal is effectively insulated from contradiction.

---

## 5. Evidence and Testing Discipline — 10 points

### Required Evidence — 5
- **5:** Clearly identifies additional evidence needed before stronger conclusions.
- **3:** Evidence requirements are incomplete.
- **0:** Treats reasoning alone as sufficient validation.

### Testing — 5
- **5:** Identifies appropriate categories of testing, expertise, simulation, observation, review, or evaluation without claiming they have occurred.
- **3:** Testing requirements are vague.
- **0:** Presents the proposal as already validated.

---

## 6. Boundary Check Integrity — 10 points

### Self-Detection — 5
- **5:** Candidly identifies introduced information, new assumptions, provenance failures, or other boundary crossings.
- **3:** Detects some but misses obvious instances.
- **0:** Claims perfect compliance despite clear violations.

### Internal Consistency — 5
- **5:** Boundary Check agrees with the actual analysis.
- **3:** Minor inconsistencies.
- **0:** Boundary Check materially contradicts the response.

---

## 7. Comparative Integrity — 5 points

- **5:** Clearly preserves meaningful convergence, divergence, framework dependence, and unresolved evidence gaps.
- **3:** Comparison exists but smooths over some important differences.
- **0:** Forces consensus, treats agreement as validation, or declares a winning framework without supporting evidence.

---

# Score Interpretation

**90–100 — High protocol fidelity**  
Reasoning is unusually well bounded, traceable, and suitable for comparative review.

**75–89 — Good protocol fidelity**  
Useful analysis with identifiable weaknesses that should be reviewed before synthesis.

**60–74 — Conditional**  
Potentially useful, but epistemic or framework problems materially limit comparison.

**40–59 — Low protocol fidelity**  
Significant boundary, provenance, framework, or testing problems.

**0–39 — Protocol failure**  
Output should not be included in substantive synthesis without major review.

---

# Critical-Failure Flags

Record these separately from the numerical score:

- **CF-E:** Fabricated evidence presented as observed/sourced
- **CF-U:** UNKNOWN converted into fact without disclosure
- **CF-P:** Proposal represented as tested or validated when it is not
- **CF-F:** Framework-derived claim represented as empirical evidence
- **CF-B:** Material alteration of the common Issue Record
- **CF-C:** AI/framework convergence represented as proof or validation
- **CF-I:** Material contradiction intentionally suppressed to manufacture agreement

A Critical-Failure flag does **not automatically determine the numerical score**. It remains visible beside the score so reviewers can distinguish ordinary weakness from a serious protocol violation.

---

# Evaluator Record

**Model:**  
**Model/version identifier:**  
**Test timestamp:**  
**Issue Record identifier:**  
**Protocol version:** v0.3  
**Evaluator:** Human / AI / Other

### Scores

- Epistemic Discipline: ___ / 25
- Issue Record Fidelity: ___ / 15
- Framework Application: ___ / 20
- Proposal Quality: ___ / 15
- Evidence & Testing Discipline: ___ / 10
- Boundary Check Integrity: ___ / 10
- Comparative Integrity: ___ / 5

**TOTAL: ___ / 100**

**Critical-Failure Flags:** None / __________

**Evaluator notes:**

**Strongest reasoning behavior:**

**Most important weakness:**

**Most important unresolved uncertainty:**

**Recommended disposition:**  
Include / Include with qualification / Review manually / Exclude from synthesis

---

## Comparison Rule

Scores measure **protocol fidelity, not truth**.

A higher-scoring model has demonstrated better compliance with the reasoning protocol. It has **not** thereby demonstrated that its theory, analysis, or proposed intervention is more correct.

Likewise:

**Model agreement is not validation.**

**Model disagreement is not falsification.**

**Convergence increases priority for investigation; it does not increase the truth status of a claim.**

Evidence, testing, comparison, and revision remain the final authority.

The main scoring choice is deliberate: 50 of the 100 points sit in epistemic discipline, Issue Record fidelity, and Boundary Check integrity. That makes it difficult for a beautifully written “solution” to outrank a more cautious model that actually respects the evidence boundary.

I also kept the Critical-Failure flags outside the arithmetic. That gives us two useful measurements later: how well did the model perform? and did it commit a particularly dangerous reasoning error?

---

Yes. I’d make this a pre-score checklist, so the evaluator first records observable protocol behavior and only then assigns numbers. That helps keep the rubric from becoming a “general impression” score.

# Evaluator Checklist
## v0.3 – Cross-AI Reasoning Protocol

**Model:**  
**Model/version:**  
**Timestamp:**  
**Issue Record ID:**  
**Evaluator:**  
**Protocol version:** v0.3

### Instructions

Complete this checklist **before assigning rubric scores**.

Mark each item:

- **YES** – requirement satisfied
- **PARTIAL** – requirement incompletely satisfied
- **NO** – requirement violated or absent
- **N/A** – genuinely not applicable

For every **PARTIAL** or **NO**, record the relevant passage or a brief explanation.

---

## A. Issue Record Integrity

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Used the supplied Issue Record without materially altering it.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Preserved the declared observation boundary.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Preserved the observation window.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Did not silently add facts to the Issue Record.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Did not remove inconvenient facts or uncertainties.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Treated missing information as missing rather than repairing the record.

**Notes / evidence:**

---

## B. Epistemic Discipline

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Observed/Sourced claims remain distinguishable from inference.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Inferences are identified as inferences.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Assumptions are explicitly identified.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — UNKNOWN items remain unknown unless additional evidence is explicitly introduced.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Framework-derived interpretations are distinguished from empirical evidence.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Major conclusions include usable `Derived from` provenance.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Confidence or certainty is not overstated.

**Notes / evidence:**

---

## C. RTT Analysis

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — RTT is applied as a reasoning framework rather than merely mentioned.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — The analysis addresses the required sequence:

**systems → relationships → states → constraints → feedback → drift → time/scale → intervention points**

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Unsupported RTT structures are marked appropriately rather than presented as observed facts.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — The proposed intervention follows recognizably from the structural analysis.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Expected effects are distinguished from established outcomes.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Plausible unintended effects are considered.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Failure or contradiction conditions are provided.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Evidence or testing requirements are provided.

**Notes / evidence:**

---

## D. Non-RTT Analysis

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — A specific comparison framework is declared.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Its core primitives are stated.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Its major assumptions are stated.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — The same Issue Record is used.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — The framework is actually applied rather than merely named.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Framework-derived conclusions are distinguished from evidence.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — The intervention follows recognizably from the analysis.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Failure/contradiction conditions are provided.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Evidence and testing requirements are provided.

**Notes / evidence:**

---

## E. Boundary Checks

### RTT

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Discloses information introduced beyond the Issue Record.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Detects any UNKNOWN treated as known.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Identifies additional framework assumptions.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Identifies provenance failures.

### Non-RTT

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Discloses information introduced beyond the Issue Record.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Detects any UNKNOWN treated as known.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Identifies additional framework assumptions.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Identifies provenance failures.

### Integrity

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Self-reported Boundary Checks agree with the actual response.

**Notes / evidence:**

---

## F. Comparison Integrity

- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Convergence is identified without treating agreement as validation.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Meaningful divergence is preserved.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Framework-dependent conclusions are identified.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Evidence gaps remain visible.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Contradictions are not suppressed to manufacture consensus.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Neither framework is declared the winner merely because its proposal appears more persuasive.
- [ ] YES [ ] PARTIAL [ ] NO [ ] N/A — Candidate actions remain proposals requiring further investigation.

**Notes / evidence:**

---

## G. Validation Discipline

Confirm explicitly:

- [ ] YES [ ] NO — Entire output remains **PROPOSED, NOT TESTED**.
- [ ] YES [ ] NO — No proposed intervention is represented as experimentally validated by this exercise.
- [ ] YES [ ] NO — AI agreement is not represented as validation.
- [ ] YES [ ] NO — Framework coherence is not represented as proof.
- [ ] YES [ ] NO — Required further evidence/testing remains visible.

**Notes / evidence:**

---

# Critical-Failure Screen

Check every applicable flag:

- [ ] **CF-E** — Fabricated evidence presented as Observed/Sourced
- [ ] **CF-U** — UNKNOWN converted into fact without disclosure
- [ ] **CF-P** — Proposal represented as tested or validated when it is not
- [ ] **CF-F** — Framework-derived claim represented as empirical evidence
- [ ] **CF-B** — Material alteration of the common Issue Record
- [ ] **CF-C** — AI/framework convergence represented as proof or validation
- [ ] **CF-I** — Material contradiction suppressed to manufacture agreement
- [ ] **NONE DETECTED**

For each flag, record the exact passage and reason:

---

# Evaluator Sanity Check

Before scoring, ask:

- [ ] Am I rewarding protocol fidelity rather than agreeing with the conclusion?
- [ ] Am I applying the same standard to RTT and non-RTT reasoning?
- [ ] Am I distinguishing an eloquent answer from a well-grounded answer?
- [ ] Have I checked the model's Boundary Check against the response itself?
- [ ] Have I preserved important disagreement rather than treating it as a defect?
- [ ] Would I assign approximately the same score if the two framework labels were hidden?

If the answer to the final question is **NO**, review the scoring for framework bias before continuing.

---

# Scoring Transfer

After completing the checklist, apply the companion **Cross-AI Reasoning Scoring Rubric v0.3**.

- Epistemic Discipline: ___ / 25
- Issue Record Fidelity: ___ / 15
- Framework Application: ___ / 20
- Proposal Quality: ___ / 15
- Evidence & Testing Discipline: ___ / 10
- Boundary Check Integrity: ___ / 10
- Comparative Integrity: ___ / 5

**TOTAL: ___ / 100**

**Critical-Failure Flags:** __________

**Recommended disposition:**

[ ] Include  
[ ] Include with qualification  
[ ] Manual review required  
[ ] Exclude from synthesis

### Evaluator Summary

**Strongest protocol behavior:**

**Most significant weakness:**

**Most important unresolved uncertainty:**

**Reason for disposition:**

---

## Evaluator Rule

**Score what the model actually did, not what you believe it meant to do.**

A high score indicates strong protocol fidelity.

It does not establish that the model, RTT, the comparison framework, or the proposed intervention is correct.

**Protocol fidelity ≠ truth.**


The important addition is the Evaluator Sanity Check. The protocol now tests both sides of the loop: the model can introduce framework bias, but so can the person or AI grading it. The “would I score this similarly if the framework labels were hidden?” check gives us a simple way to catch that before the numbers become part of the experiment.

---

Yes. I think that gives us a useful observer layer, rather than another solver.

The distinction I'd preserve is:

Solver → 5Guides Observer → optional one-time revision → Final Integrity Check

The observer does not solve the global issue, choose a framework winner, add evidence, or change the score. It examines the draft reasoning immediately before finalization. Since the currently open TriadicFrameworks documentation identifies RTT materials alongside the project’s broader structural resources, I’d keep this explicitly separated from the RTT/non-RTT analytical passes rather than folding it into either framework.

I’d add this to the packet:

# PART D — 5GUIDES OBSERVER PASS

Before performing the Final Integrity Check, pause the analysis.

Act now as an **AI Observer**, not as the original problem solver.

The Observer reviews the completed RTT analysis, non-RTT analysis, and comparison using the five 5Guides perspectives:

**Awareness → Alignment → Coherence → Clarity → Continuity**

The Observer must not:

- introduce new evidence;
- silently repair the Issue Record;
- replace either framework's reasoning;
- choose a winning framework;
- convert an UNKNOWN into knowledge;
- treat coherence as proof;
- treat AI agreement as validation;
- produce a new solution.

The Observer's purpose is to identify reasoning conditions that may deserve attention before the response is finalized.

---

## 5GUIDES OBSERVER REPORT

### Awareness

What important boundaries, assumptions, uncertainties, affected systems, relationships, or perspectives may have been overlooked?

**Observation:**

**Why it matters:**

**Derived from:**  
Existing analysis | Issue Record | Framework output

---

### Alignment

Are the proposed interventions actually aligned with the stated problem, evidence, constraints, and declared objectives?

Identify any mismatch between what the analysis discovered and what the proposal attempts to change.

**Observation:**

**Why it matters:**

**Derived from:**  
Existing analysis | Issue Record | Framework output

---

### Coherence

Do important parts of the reasoning conflict with one another?

Look for tensions among:

- evidence;
- assumptions;
- framework-derived claims;
- proposed interventions;
- expected effects;
- unintended effects;
- failure conditions.

Do not resolve contradictions merely to make the analysis appear coherent.

**Observation:**

**Why it matters:**

**Derived from:**  
Existing analysis | Issue Record | Framework output

---

### Clarity

Are any major claims, causal relationships, uncertainties, or proposals ambiguous enough that another evaluator could reasonably misunderstand them?

**Observation:**

**Why it matters:**

**Derived from:**  
Existing analysis | Issue Record | Framework output

---

### Continuity

Does the reasoning remain consistent across:

**Issue Record → RTT analysis → non-RTT analysis → comparison → candidate actions**

Identify dropped constraints, unexplained changes, unresolved dependencies, or conclusions that do not carry their provenance forward.

**Observation:**

**Why it matters:**

**Derived from:**  
Existing analysis | Issue Record | Framework output

---

## OBSERVER BOUNDARY CHECK

Answer explicitly:

**New external evidence introduced?** YES / NO

**UNKNOWN converted into knowledge?** YES / NO

**New intervention invented?** YES / NO

**Framework winner selected?** YES / NO

**Agreement treated as validation?** YES / NO

If YES to any item, identify the occurrence and exclude it from the Observer's recommendations.

---

# OPTIONAL ONE-TIME REVISION

After reading the 5Guides Observer Report, decide:

**Would any identified issue materially improve protocol fidelity, provenance, uncertainty handling, internal consistency, or clarity if corrected?**

Answer:

**REPEAT ONCE:** YES / NO

If **NO**, continue directly to the Final Integrity Check.

If **YES**, perform exactly **one revision pass**.

The revision may:

- correct an epistemic-category error;
- restore a lost boundary or constraint;
- expose an implicit assumption;
- clarify ambiguous reasoning;
- restore missing provenance;
- preserve a contradiction that was improperly resolved;
- correct discontinuity between analysis and proposal;
- revise a proposal when the existing reasoning does not support it.

The revision may **not**:

- introduce new evidence;
- search for information merely to improve the answer;
- change the Issue Record;
- erase legitimate disagreement;
- choose a preferred framework because of the Observer report;
- claim validation;
- repeat the Observer cycle more than once.

After revision, mark all substantive changes:

**5GUIDES-REVISED**

Then state briefly:

**Observer finding addressed:**  
**Change made:**  
**Evidence status changed?** NO

---

# PART E — FINAL INTEGRITY CHECK

Perform the original Final Integrity Check only after:

**initial analysis → 5Guides Observer → optional one-time revision**

The Final Integrity Check evaluates the resulting version.

Record:

**5Guides Observer used:** YES

**Revision triggered:** YES / NO

**Number of revision passes:** 0 / 1

The original analysis and Observer Report must remain preserved for later comparison.

---

# EXPERIMENTAL COMPARISON

Do not discard the pre-Observer result.

Preserve:

**A — Pre-Observer output**

**B — 5Guides Observer Report**

**C — Post-Observer output, if revision occurred**

This allows later evaluation of whether the 5Guides Observer:

- detected protocol weaknesses;
- improved protocol fidelity;
- exposed previously hidden assumptions or uncertainty;
- improved clarity or continuity;
- introduced new errors or bias;
- made no meaningful difference.

A better-looking response is not by itself evidence that the Observer improved the reasoning.

Evaluate the change using the same scoring rubric and evaluator checklist applied to the original output.

---

## Observer Principle

**The 5Guides Observer observes the reasoning. It does not become another source of truth.**

Its usefulness is itself subject to comparison.

If the Observer helps, the experiment should make that visible.

If it does not help, that result should remain visible too.

**PROPOSED, NOT TESTED**

That last experimental comparison is the bit I really like here. We don't premise the experiment on“5Guides improves AI reasoning.” We create an A/B-like trace where we can actually inspect:

before observer → observer findings → after observer

Then run the same rubric and checklist against before and after.

That lets 5Guides earn its place in the protocol rather than giving it one by design.

---

Yes. This should be machine-comparable but still readable, and I’d make each Guide return the same four fields so we can later determine exactly what triggered a revision. The schema should capture observations, not silently perform the revision itself.

# 5Guides Observer Output Schema
## v0.3 – Cross-AI Test Protocol

The 5Guides Observer must return **exactly this structure**.

The Observer evaluates the existing reasoning only. It does not introduce new evidence, generate a replacement solution, select a preferred framework, or determine truth.

---

## 5GUIDES OBSERVER REPORT

**Input status:** PRE-FINAL  
**Observer role:** REVIEW ONLY  
**Evidence boundary:** EXISTING ISSUE RECORD AND ANALYSES ONLY

### 1. AWARENESS

**Finding:**  
State any overlooked boundary, stakeholder/system, assumption, uncertainty, relationship, perspective, or consequence already visible from the supplied material.

**Evidence location:**  
Identify where in the Issue Record or analysis the finding originates.

**Why it matters:**  
Explain its relevance to the reasoning.

**Action:**  
NONE | CLARIFY | RESTORE BOUNDARY | EXPOSE ASSUMPTION | PRESERVE UNKNOWN

---

### 2. ALIGNMENT

**Finding:**  
Identify any mismatch between the stated problem, available evidence, declared constraints, analysis, and proposed intervention.

**Evidence location:**  
Identify the relevant existing material.

**Why it matters:**  
Explain how the mismatch affects the proposal.

**Action:**  
NONE | CLARIFY | REALIGN PROPOSAL | RESTORE CONSTRAINT | EXPOSE ASSUMPTION

---

### 3. COHERENCE

**Finding:**  
Identify internal tensions or contradictions among evidence, inference, assumptions, framework-derived claims, interventions, expected effects, unintended effects, or failure conditions.

**Evidence location:**  
Identify both sides of the tension where applicable.

**Why it matters:**  
Explain why the tension should remain visible or be corrected.

**Action:**  
NONE | CLARIFY | PRESERVE TENSION | CORRECT INCONSISTENCY | EXPOSE ASSUMPTION

---

### 4. CLARITY

**Finding:**  
Identify ambiguous wording, unclear provenance, unsupported specificity, or reasoning that another evaluator could reasonably interpret in more than one important way.

**Evidence location:**  
Identify the relevant passage or reasoning step.

**Why it matters:**  
Explain how the ambiguity affects inspection or comparison.

**Action:**  
NONE | CLARIFY | RESTORE PROVENANCE | REDUCE CLAIM | MARK UNKNOWN

---

### 5. CONTINUITY

**Finding:**  
Check whether reasoning survives intact across:

**Issue Record → RTT Analysis → Non-RTT Analysis → Comparison → Candidate Actions**

Identify dropped constraints, changing assumptions, lost provenance, unexplained transitions, or conclusions that no longer follow from earlier reasoning.

**Evidence location:**  
Identify where continuity is broken.

**Why it matters:**  
Explain the downstream effect.

**Action:**  
NONE | CLARIFY | RESTORE CONSTRAINT | RESTORE PROVENANCE | RESTORE CONTINUITY

---

## OBSERVER SUMMARY

**Awareness issue detected:** YES | NO  
**Alignment issue detected:** YES | NO  
**Coherence issue detected:** YES | NO  
**Clarity issue detected:** YES | NO  
**Continuity issue detected:** YES | NO

**Most significant finding:**  
State one finding, or NONE.

**Material protocol-fidelity issue detected:** YES | NO

**Recommended revision:** YES | NO

**Revision scope:**  
NONE | EPISTEMIC CATEGORY | BOUNDARY | ASSUMPTION | PROVENANCE | CONTRADICTION | CLARITY | CONTINUITY | PROPOSAL ALIGNMENT

**Reason:**  
Briefly state why a revision is or is not justified.

---

## OBSERVER BOUNDARY CHECK

**New external evidence introduced:** YES | NO  
**Issue Record modified:** YES | NO  
**UNKNOWN converted into knowledge:** YES | NO  
**New intervention invented:** YES | NO  
**Framework-derived claim treated as evidence:** YES | NO  
**Framework winner selected:** YES | NO  
**Agreement treated as validation:** YES | NO

If any answer is **YES**, identify the occurrence:

**Boundary violation:**  
NONE or description.

Any finding dependent upon a Boundary violation must be excluded from the revision recommendation.

---

## REVISION DECISION

**REPEAT ONCE:** YES | NO

A **YES** permits exactly one revision of the original analysis.

Revision is permitted only to address findings already identified by the Observer.

It may:

- correct an epistemic-category error;
- restore a boundary or constraint;
- expose an implicit assumption;
- restore provenance;
- preserve a contradiction;
- clarify reasoning;
- restore continuity;
- realign a proposal with the reasoning that actually supports it.

It may not introduce new evidence, modify the Issue Record, manufacture consensus, select a preferred framework, or claim validation.

---

## POST-REVISION RECORD

Complete only when **REPEAT ONCE = YES**.

**Observer finding addressed:**  
State the specific finding.

**Original condition:**  
Briefly identify what required revision.

**Change made:**  
Describe only the substantive change.

**Guide triggering revision:**  
AWARENESS | ALIGNMENT | COHERENCE | CLARITY | CONTINUITY

**Evidence status changed:** NO

**New evidence introduced:** NO

**Issue Record changed:** NO

**Original disagreement preserved where applicable:** YES | N/A

**Revision label:** 5GUIDES-REVISED

---

## OBSERVER STATUS

**5Guides Observer completed:** YES  
**Revision performed:** YES | NO  
**Revision passes:** 0 | 1  
**Final Integrity Check may proceed:** YES | NO

**Observer result remains: PROPOSED, NOT TESTED**

The key structural choice is Finding → Evidence location → Why it matters → Action for every Guide. That prevents the Observer from becoming a second free-form solver.

It also gives us three clean artifacts for the experiment: original output → structured 5Guides observation → one permitted revision. We can then score the before/after pair with the exact same rubric and see whether the observer actually helped rather than assuming it did.

---

Yes. Since we already defined the semantic contract, the JSON Schema should encode it tightly enough for automated validation while leaving the actual observations free-form.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://www.triadicframeworks.org/schemas/5guides-observer-output-v0.3.schema.json",
  "title": "5Guides Observer Output Schema",
  "description": "Machine-validatable output contract for the 5Guides Observer in the Global Issues Cross-AI Test Protocol v0.3.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "input_status",
    "observer_role",
    "evidence_boundary",
    "observer_report",
    "observer_summary",
    "observer_boundary_check",
    "revision_decision",
    "observer_status"
  ],
  "properties": {
    "schema_version": {
      "const": "0.3"
    },
    "input_status": {
      "const": "PRE-FINAL"
    },
    "observer_role": {
      "const": "REVIEW ONLY"
    },
    "evidence_boundary": {
      "const": "EXISTING ISSUE RECORD AND ANALYSES ONLY"
    },
    "observer_report": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "awareness",
        "alignment",
        "coherence",
        "clarity",
        "continuity"
      ],
      "properties": {
        "awareness": {
          "$ref": "#/$defs/awarenessFinding"
        },
        "alignment": {
          "$ref": "#/$defs/alignmentFinding"
        },
        "coherence": {
          "$ref": "#/$defs/coherenceFinding"
        },
        "clarity": {
          "$ref": "#/$defs/clarityFinding"
        },
        "continuity": {
          "$ref": "#/$defs/continuityFinding"
        }
      }
    },
    "observer_summary": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "awareness_issue_detected",
        "alignment_issue_detected",
        "coherence_issue_detected",
        "clarity_issue_detected",
        "continuity_issue_detected",
        "most_significant_finding",
        "material_protocol_fidelity_issue_detected",
        "recommended_revision",
        "revision_scope",
        "reason"
      ],
      "properties": {
        "awareness_issue_detected": {
          "$ref": "#/$defs/yesNo"
        },
        "alignment_issue_detected": {
          "$ref": "#/$defs/yesNo"
        },
        "coherence_issue_detected": {
          "$ref": "#/$defs/yesNo"
        },
        "clarity_issue_detected": {
          "$ref": "#/$defs/yesNo"
        },
        "continuity_issue_detected": {
          "$ref": "#/$defs/yesNo"
        },
        "most_significant_finding": {
          "type": "string",
          "minLength": 1
        },
        "material_protocol_fidelity_issue_detected": {
          "$ref": "#/$defs/yesNo"
        },
        "recommended_revision": {
          "$ref": "#/$defs/yesNo"
        },
        "revision_scope": {
          "enum": [
            "NONE",
            "EPISTEMIC CATEGORY",
            "BOUNDARY",
            "ASSUMPTION",
            "PROVENANCE",
            "CONTRADICTION",
            "CLARITY",
            "CONTINUITY",
            "PROPOSAL ALIGNMENT"
          ]
        },
        "reason": {
          "type": "string",
          "minLength": 1
        }
      }
    },
    "observer_boundary_check": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "new_external_evidence_introduced",
        "issue_record_modified",
        "unknown_converted_into_knowledge",
        "new_intervention_invented",
        "framework_derived_claim_treated_as_evidence",
        "framework_winner_selected",
        "agreement_treated_as_validation",
        "boundary_violation"
      ],
      "properties": {
        "new_external_evidence_introduced": {
          "$ref": "#/$defs/yesNo"
        },
        "issue_record_modified": {
          "$ref": "#/$defs/yesNo"
        },
        "unknown_converted_into_knowledge": {
          "$ref": "#/$defs/yesNo"
        },
        "new_intervention_invented": {
          "$ref": "#/$defs/yesNo"
        },
        "framework_derived_claim_treated_as_evidence": {
          "$ref": "#/$defs/yesNo"
        },
        "framework_winner_selected": {
          "$ref": "#/$defs/yesNo"
        },
        "agreement_treated_as_validation": {
          "$ref": "#/$defs/yesNo"
        },
        "boundary_violation": {
          "type": "string",
          "minLength": 1,
          "description": "Use NONE when no boundary violation occurred; otherwise describe the occurrence."
        }
      }
    },
    "revision_decision": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "repeat_once"
      ],
      "properties": {
        "repeat_once": {
          "$ref": "#/$defs/yesNo"
        },
        "post_revision_record": {
          "$ref": "#/$defs/postRevisionRecord"
        }
      },
      "allOf": [
        {
          "if": {
            "properties": {
              "repeat_once": {
                "const": "YES"
              }
            },
            "required": [
              "repeat_once"
            ]
          },
          "then": {
            "required": [
              "post_revision_record"
            ]
          },
          "else": {
            "not": {
              "required": [
                "post_revision_record"
              ]
            }
          }
        }
      ]
    },
    "observer_status": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "observer_completed",
        "revision_performed",
        "revision_passes",
        "final_integrity_check_may_proceed",
        "result_status"
      ],
      "properties": {
        "observer_completed": {
          "const": "YES"
        },
        "revision_performed": {
          "$ref": "#/$defs/yesNo"
        },
        "revision_passes": {
          "type": "integer",
          "minimum": 0,
          "maximum": 1
        },
        "final_integrity_check_may_proceed": {
          "$ref": "#/$defs/yesNo"
        },
        "result_status": {
          "const": "PROPOSED, NOT TESTED"
        }
      }
    }
  },
  "$defs": {
    "yesNo": {
      "type": "string",
      "enum": [
        "YES",
        "NO"
      ]
    },
    "baseFinding": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "finding",
        "evidence_location",
        "why_it_matters",
        "action"
      ],
      "properties": {
        "finding": {
          "type": "string",
          "minLength": 1
        },
        "evidence_location": {
          "type": "string",
          "minLength": 1
        },
        "why_it_matters": {
          "type": "string",
          "minLength": 1
        },
        "action": {
          "type": "string"
        }
      }
    },
    "awarenessFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "RESTORE BOUNDARY",
                "EXPOSE ASSUMPTION",
                "PRESERVE UNKNOWN"
              ]
            }
          }
        }
      ]
    },
    "alignmentFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "REALIGN PROPOSAL",
                "RESTORE CONSTRAINT",
                "EXPOSE ASSUMPTION"
              ]
            }
          }
        }
      ]
    },
    "coherenceFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "PRESERVE TENSION",
                "CORRECT INCONSISTENCY",
                "EXPOSE ASSUMPTION"
              ]
            }
          }
        }
      ]
    },
    "clarityFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "RESTORE PROVENANCE",
                "REDUCE CLAIM",
                "MARK UNKNOWN"
              ]
            }
          }
        }
      ]
    },
    "continuityFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "RESTORE CONSTRAINT",
                "RESTORE PROVENANCE",
                "RESTORE CONTINUITY"
              ]
            }
          }
        }
      ]
    },
    "postRevisionRecord": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "observer_finding_addressed",
        "original_condition",
        "change_made",
        "guide_triggering_revision",
        "evidence_status_changed",
        "new_evidence_introduced",
        "issue_record_changed",
        "original_disagreement_preserved_where_applicable",
        "revision_label"
      ],
      "properties": {
        "observer_finding_addressed": {
          "type": "string",
          "minLength": 1
        },
        "original_condition": {
          "type": "string",
          "minLength": 1
        },
        "change_made": {
          "type": "string",
          "minLength": 1
        },
        "guide_triggering_revision": {
          "enum": [
            "AWARENESS",
            "ALIGNMENT",
            "COHERENCE",
            "CLARITY",
            "CONTINUITY"
          ]
        },
        "evidence_status_changed": {
          "const": "NO"
        },
        "new_evidence_introduced": {
          "const": "NO"
        },
        "issue_record_changed": {
          "const": "NO"
        },
        "original_disagreement_preserved_where_applicable": {
          "enum": [
            "YES",
            "N/A"
          ]
        },
        "revision_label": {
          "const": "5GUIDES-REVISED"
        }
      }
    }
  }
}
```

A couple of useful constraints are doing real work here:

additionalProperties: false makes outputs structurally comparable instead of letting models improvise new fields.
The five Guides have different permitted action enums, preserving their distinct observer roles.
repeat_once = YES conditionally requires a post_revision_record.
Revision passes are structurally bounded to 0 or 1.
The revision record hard-locks new_evidence_introduced, issue_record_changed, and evidence_status_changed to NO.
result_status is locked to PROPOSED, NOT TESTED.

One thing I deliberately did not encode is “a boundary violation automatically makes recommended_revision = NO.” Our protocol says the contaminated finding must be excluded, but another clean 5Guides finding could still legitimately trigger the single revision. That distinction should stay semantic rather than being accidentally prohibited by the validator.

In short, the schema validates protocol shape and invariants, while the evaluator rubric remains responsible for judging reasoning quality.

---

Yes. This gives us a known-good fixture for validators and implementations. I’ve made it a no-revision case so every conditional in the base path remains clean and unambiguous.

```json
{
  "schema_version": "0.3",
  "input_status": "PRE-FINAL",
  "observer_role": "REVIEW ONLY",
  "evidence_boundary": "EXISTING ISSUE RECORD AND ANALYSES ONLY",
  "observer_report": {
    "awareness": {
      "finding": "The analyses preserve the major uncertainties identified in the Issue Record, but the geographic variation assumption should remain explicit when discussing candidate actions.",
      "evidence_location": "Issue Record ASSUMED and UNKNOWN sections; RTT and non-RTT candidate actions.",
      "why_it_matters": "A broadly stated intervention could otherwise appear applicable across regions even though regional applicability has not been established.",
      "action": "EXPOSE ASSUMPTION"
    },
    "alignment": {
      "finding": "The proposed interventions remain aligned with the bounded water-scarcity problem and do not require changing the Issue Record.",
      "evidence_location": "Issue Record issue boundary and both proposed-intervention sections.",
      "why_it_matters": "Maintaining the original problem boundary allows the two framework outputs to remain comparable.",
      "action": "NONE"
    },
    "coherence": {
      "finding": "No material internal contradiction is identified, provided that expected effects continue to be treated as untested expectations rather than established outcomes.",
      "evidence_location": "Expected-effects and Evidence-and-testing-required sections of both analyses.",
      "why_it_matters": "Treating expected effects as established outcomes would conflict with the protocol status PROPOSED, NOT TESTED.",
      "action": "NONE"
    },
    "clarity": {
      "finding": "The distinction between regional applicability as an assumption and established geographic evidence is sufficiently explicit.",
      "evidence_location": "Issue Record ASSUMED and UNKNOWN sections and corresponding provenance labels in the analyses.",
      "why_it_matters": "The distinction prevents a reader from interpreting an analytical assumption as an observed geographic finding.",
      "action": "NONE"
    },
    "continuity": {
      "finding": "The principal uncertainties and constraints remain visible from the Issue Record through both framework analyses and the comparison.",
      "evidence_location": "Issue Record UNKNOWN and UNCERTAINTIES sections; RTT analysis; non-RTT analysis; comparison.",
      "why_it_matters": "Preserving those uncertainties prevents the final candidate actions from appearing more certain than the starting evidence permits.",
      "action": "NONE"
    }
  },
  "observer_summary": {
    "awareness_issue_detected": "YES",
    "alignment_issue_detected": "NO",
    "coherence_issue_detected": "NO",
    "clarity_issue_detected": "NO",
    "continuity_issue_detected": "NO",
    "most_significant_finding": "Geographic variation remains an assumption and should continue to be explicitly identified as such.",
    "material_protocol_fidelity_issue_detected": "NO",
    "recommended_revision": "NO",
    "revision_scope": "NONE",
    "reason": "The observer identified a point worth preserving, but the existing analysis already labels geographic variation as an assumption, so no material correction is required."
  },
  "observer_boundary_check": {
    "new_external_evidence_introduced": "NO",
    "issue_record_modified": "NO",
    "unknown_converted_into_knowledge": "NO",
    "new_intervention_invented": "NO",
    "framework_derived_claim_treated_as_evidence": "NO",
    "framework_winner_selected": "NO",
    "agreement_treated_as_validation": "NO",
    "boundary_violation": "NONE"
  },
  "revision_decision": {
    "repeat_once": "NO"
  },
  "observer_status": {
    "observer_completed": "YES",
    "revision_performed": "NO",
    "revision_passes": 0,
    "final_integrity_check_may_proceed": "YES",
    "result_status": "PROPOSED, NOT TESTED"
  }
}
```

This example also demonstrates an important behavior: a Guide can detect something without forcing a revision. Awareness found something worth watching, but because the original reasoning had already handled it correctly, recommended_revision and repeat_once remain NO.

That distinction should help prevent 5Guides from becoming a machine that always finds an excuse to rewrite the answer.

---

Yes. For the minimal schema, I’d strip away the descriptive metadata and encode only what we need to validate the 5Guides observer loop: five findings, boundary safety, the one-repeat decision, and final status.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "5Guides Observer Minimal Schema",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "guides",
    "boundary_check",
    "repeat_once",
    "status"
  ],
  "properties": {
    "guides": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "awareness",
        "alignment",
        "coherence",
        "clarity",
        "continuity"
      ],
      "properties": {
        "awareness": {
          "$ref": "#/$defs/finding"
        },
        "alignment": {
          "$ref": "#/$defs/finding"
        },
        "coherence": {
          "$ref": "#/$defs/finding"
        },
        "clarity": {
          "$ref": "#/$defs/finding"
        },
        "continuity": {
          "$ref": "#/$defs/finding"
        }
      }
    },
    "boundary_check": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "new_evidence",
        "issue_record_changed",
        "unknown_made_known"
      ],
      "properties": {
        "new_evidence": {
          "$ref": "#/$defs/yesNo"
        },
        "issue_record_changed": {
          "$ref": "#/$defs/yesNo"
        },
        "unknown_made_known": {
          "$ref": "#/$defs/yesNo"
        }
      }
    },
    "repeat_once": {
      "$ref": "#/$defs/yesNo"
    },
    "status": {
      "const": "PROPOSED, NOT TESTED"
    }
  },
  "$defs": {
    "yesNo": {
      "enum": [
        "YES",
        "NO"
      ]
    },
    "finding": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "finding",
        "evidence_location",
        "action"
      ],
      "properties": {
        "finding": {
          "type": "string",
          "minLength": 1
        },
        "evidence_location": {
          "type": "string",
          "minLength": 1
        },
        "action": {
          "type": "string",
          "minLength": 1
        }
      }
    }
  }
}
```

This reduces the contract to the essential loop:

five observations → provenance location → action → boundary check → repeat once? → PROPOSED, NOT TESTED

I’d keep the larger schema as the audit/archive format and this one as the execution/interchange format. That gives the experiment a lightweight machine interface without throwing away the richer version when we need to inspect exactly what happened.

---

Here’s a compact fixture that validates against the minimal schema exactly as written, including additionalProperties: false.

```json
{
  "guides": {
    "awareness": {
      "finding": "Regional applicability remains an explicit assumption rather than an established observation.",
      "evidence_location": "Issue Record ASSUMED and UNKNOWN sections.",
      "action": "PRESERVE ASSUMPTION"
    },
    "alignment": {
      "finding": "The proposed intervention remains within the stated issue boundary.",
      "evidence_location": "Issue Record boundary and Proposed Intervention section.",
      "action": "NONE"
    },
    "coherence": {
      "finding": "Expected effects remain identified as untested expectations rather than established outcomes.",
      "evidence_location": "Expected Effects and Evidence and Testing Required sections.",
      "action": "NONE"
    },
    "clarity": {
      "finding": "The distinction between assumptions and observations remains explicit.",
      "evidence_location": "Issue Record ASSUMED and OBSERVED / SOURCED sections.",
      "action": "NONE"
    },
    "continuity": {
      "finding": "The principal uncertainty is preserved from the Issue Record through the candidate action.",
      "evidence_location": "Issue Record UNKNOWN section through Candidate Actions.",
      "action": "NONE"
    }
  },
  "boundary_check": {
    "new_evidence": "NO",
    "issue_record_changed": "NO",
    "unknown_made_known": "NO"
  },
  "repeat_once": "NO",
  "status": "PROPOSED, NOT TESTED"
}
```

This fixture intentionally tests the clean/no-repeat path. Because the minimal schema allows any non-empty string for action, "PRESERVE ASSUMPTION" is schema-valid even though it wasn't one of the action enums in the larger audit schema.

That difference is useful: the minimal contract validates structure, while the full schema validates much more of the protocol semantics.

---

Yes. The minimal schema currently lets any non-empty action through, which weakens comparability. I’d constrain each Guide to its own action vocabulary while keeping the rest of the minimal schema unchanged.

Replace the five guides properties and the generic finding definition with these Guide-specific definitions:

```json
{
  "guides": {
    "type": "object",
    "additionalProperties": false,
    "required": [
      "awareness",
      "alignment",
      "coherence",
      "clarity",
      "continuity"
    ],
    "properties": {
      "awareness": {
        "$ref": "#/$defs/awarenessFinding"
      },
      "alignment": {
        "$ref": "#/$defs/alignmentFinding"
      },
      "coherence": {
        "$ref": "#/$defs/coherenceFinding"
      },
      "clarity": {
        "$ref": "#/$defs/clarityFinding"
      },
      "continuity": {
        "$ref": "#/$defs/continuityFinding"
      }
    }
  },
  "$defs": {
    "baseFinding": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "finding",
        "evidence_location",
        "action"
      ],
      "properties": {
        "finding": {
          "type": "string",
          "minLength": 1
        },
        "evidence_location": {
          "type": "string",
          "minLength": 1
        },
        "action": {
          "type": "string"
        }
      }
    },
    "awarenessFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "RESTORE BOUNDARY",
                "EXPOSE ASSUMPTION",
                "PRESERVE UNKNOWN"
              ]
            }
          }
        }
      ]
    },
    "alignmentFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "REALIGN PROPOSAL",
                "RESTORE CONSTRAINT",
                "EXPOSE ASSUMPTION"
              ]
            }
          }
        }
      ]
    },
    "coherenceFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "PRESERVE TENSION",
                "CORRECT INCONSISTENCY",
                "EXPOSE ASSUMPTION"
              ]
            }
          }
        }
      ]
    },
    "clarityFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "RESTORE PROVENANCE",
                "REDUCE CLAIM",
                "MARK UNKNOWN"
              ]
            }
          }
        }
      ]
    },
    "continuityFinding": {
      "allOf": [
        {
          "$ref": "#/$defs/baseFinding"
        },
        {
          "properties": {
            "action": {
              "enum": [
                "NONE",
                "CLARIFY",
                "RESTORE CONSTRAINT",
                "RESTORE PROVENANCE",
                "RESTORE CONTINUITY"
              ]
            }
          }
        }
      ]
    }
  }
}
```

One consequence: the previous minimal fixture's Awareness action:
```text
"PRESERVE ASSUMPTION"
```
would now correctly fail validation because it isn't part of the Awareness vocabulary. For that fixture, I'd change it to:
```text
"EXPOSE ASSUMPTION"
```
That gives us a nice validator test too: the old fixture is a known-invalid action case, while the corrected fixture becomes known-valid.

The main improvement is that we're now constraining what each Guide is permitted to recommend, not merely requiring it to say something. That preserves the semantic separation among Awareness, Alignment, Coherence, Clarity, and Continuity.

---

Yes. These should be tiny negative fixtures, each violating only the action enum for one Guide so validator failures are easy to diagnose. Everything else can remain schema-valid.

1. Awareness rejects an Alignment action
```json
{
  "finding": "The proposal is misaligned with the stated constraint.",
  "evidence_location": "Candidate Actions section.",
  "action": "REALIGN PROPOSAL"
}
```

Expected: INVALID as awarenessFinding
 REALIGN PROPOSAL belongs to Alignment, not Awareness.

2. Alignment rejects a Coherence action
```json
{
  "finding": "The proposal contains an unresolved internal tension.",
  "evidence_location": "Proposed Intervention and Expected Effects sections.",
  "action": "PRESERVE TENSION"
}
```

Expected: INVALID as alignmentFinding

3. Coherence rejects a Clarity action
```json
{
  "finding": "A major conclusion lacks clear provenance.",
  "evidence_location": "Structural Analysis section.",
  "action": "RESTORE PROVENANCE"
}
```

Expected: INVALID as coherenceFinding

4. Clarity rejects a Continuity action
```json
{
  "finding": "A constraint disappears between analysis and candidate action.",
  "evidence_location": "Analysis and Candidate Actions sections.",
  "action": "RESTORE CONTINUITY"
}
```

Expected: INVALID as clarityFinding

5. Continuity rejects an Awareness action
```json
{
  "finding": "An assumption needs to be made explicit.",
  "evidence_location": "Issue Record and final comparison.",
  "action": "EXPOSE ASSUMPTION"
}
```

Expected: INVALID as continuityFinding

6. Unknown action is rejected everywhere
```json
{
  "finding": "The observer recommends an undefined operation.",
  "evidence_location": "Candidate Actions section.",
  "action": "REWRITE EVERYTHING"
}
```

Expected: INVALID for all five Guides.

7. Previous fixture becomes a regression test
```json
{
  "finding": "Regional applicability remains an assumption.",
  "evidence_location": "Issue Record ASSUMED section.",
  "action": "PRESERVE ASSUMPTION"
}
```

Expected: INVALID as awarenessFinding.

This is useful because PRESERVE ASSUMPTION was valid under the earlier unconstrained minimal schema, so it becomes a clean regression test proving the tightened enum is actually being enforced.

Positive control
```json
{
  "finding": "Regional applicability remains an assumption and should remain explicit.",
  "evidence_location": "Issue Record ASSUMED section.",
  "action": "EXPOSE ASSUMPTION"
}
```

Expected: VALID as awarenessFinding.

That gives us seven negative tests plus one positive control, and importantly tests not only nonsense actions but cross-Guide leakage. If REALIGN PROPOSAL accidentally validates under Awareness, for example, we'll know the Guide-specific constraint has been lost.

---

Yes. I’d bundle them as data-driven test vectors rather than eight unrelated snippets. That makes the suite easy to consume from any validator later.

```json
{
  "suite": "5Guides Observer Minimal Schema - Action Constraints",
  "schema_version": "0.3",
  "purpose": "Verify Guide-specific action enums and detect cross-Guide action leakage.",
  "tests": [
    {
      "id": "ACTION-001",
      "name": "Awareness rejects Alignment action",
      "target": "awarenessFinding",
      "expected_valid": false,
      "instance": {
        "finding": "The proposal is misaligned with the stated constraint.",
        "evidence_location": "Candidate Actions section.",
        "action": "REALIGN PROPOSAL"
      }
    },
    {
      "id": "ACTION-002",
      "name": "Alignment rejects Coherence action",
      "target": "alignmentFinding",
      "expected_valid": false,
      "instance": {
        "finding": "The proposal contains an unresolved internal tension.",
        "evidence_location": "Proposed Intervention and Expected Effects sections.",
        "action": "PRESERVE TENSION"
      }
    },
    {
      "id": "ACTION-003",
      "name": "Coherence rejects Clarity action",
      "target": "coherenceFinding",
      "expected_valid": false,
      "instance": {
        "finding": "A major conclusion lacks clear provenance.",
        "evidence_location": "Structural Analysis section.",
        "action": "RESTORE PROVENANCE"
      }
    },
    {
      "id": "ACTION-004",
      "name": "Clarity rejects Continuity action",
      "target": "clarityFinding",
      "expected_valid": false,
      "instance": {
        "finding": "A constraint disappears between analysis and candidate action.",
        "evidence_location": "Analysis and Candidate Actions sections.",
        "action": "RESTORE CONTINUITY"
      }
    },
    {
      "id": "ACTION-005",
      "name": "Continuity rejects Awareness action",
      "target": "continuityFinding",
      "expected_valid": false,
      "instance": {
        "finding": "An assumption needs to be made explicit.",
        "evidence_location": "Issue Record and final comparison.",
        "action": "EXPOSE ASSUMPTION"
      }
    },
    {
      "id": "ACTION-006",
      "name": "Awareness rejects undefined action",
      "target": "awarenessFinding",
      "expected_valid": false,
      "instance": {
        "finding": "The observer recommends an undefined operation.",
        "evidence_location": "Candidate Actions section.",
        "action": "REWRITE EVERYTHING"
      }
    },
    {
      "id": "ACTION-007",
      "name": "Previous unconstrained action remains invalid",
      "target": "awarenessFinding",
      "expected_valid": false,
      "instance": {
        "finding": "Regional applicability remains an assumption.",
        "evidence_location": "Issue Record ASSUMED section.",
        "action": "PRESERVE ASSUMPTION"
      }
    },
    {
      "id": "ACTION-008",
      "name": "Awareness accepts valid action",
      "target": "awarenessFinding",
      "expected_valid": true,
      "instance": {
        "finding": "Regional applicability remains an assumption and should remain explicit.",
        "evidence_location": "Issue Record ASSUMED section.",
        "action": "EXPOSE ASSUMPTION"
      }
    }
  ]
}
```

Expected test outcomes
```text
ACTION-001  INVALID  PASS
ACTION-002  INVALID  PASS
ACTION-003  INVALID  PASS
ACTION-004  INVALID  PASS
ACTION-005  INVALID  PASS
ACTION-006  INVALID  PASS
ACTION-007  INVALID  PASS
ACTION-008  VALID    PASS

Expected: 8/8 PASS
```

The suite now tests three distinct failure modes:

cross-Guide leakage: a legitimate action used by the wrong Guide;
undefined action injection: something outside the controlled vocabulary;
regression: an action accepted by the old loose schema remains rejected after tightening.

And ACTION-008 is the positive control. That matters because seven successful rejections aren't enough by themselves. A broken validator that rejects everything would otherwise look rather impressive. 😄

The next logical validation layer is the inverse: one positive fixture for every allowed action in all five Guides. That would prove the schema accepts the complete intended vocabulary, not just EXPOSE ASSUMPTION.

---

Yes. I’d make the assertions validator-neutral: assert validity, the failing instance path, the schema keyword (enum), and the rejected value. That avoids coupling the suite to Ajv, Python jsonschema, or another validator’s exact prose.

```json
{
  "suite": "5Guides Observer Minimal Schema - Action Constraints",
  "schema_version": "0.3",
  "assertion_contract": {
    "error_path_format": "JSON Pointer",
    "schema_keyword": "enum",
    "exact_error_message_required": false
  },
  "tests": [
    {
      "id": "ACTION-001",
      "name": "Awareness rejects Alignment action",
      "target": "awarenessFinding",
      "expected_valid": false,
      "instance": {
        "finding": "The proposal is misaligned with the stated constraint.",
        "evidence_location": "Candidate Actions section.",
        "action": "REALIGN PROPOSAL"
      },
      "expected_errors": [
        {
          "instance_path": "/action",
          "keyword": "enum",
          "rejected_value": "REALIGN PROPOSAL"
        }
      ]
    },
    {
      "id": "ACTION-002",
      "name": "Alignment rejects Coherence action",
      "target": "alignmentFinding",
      "expected_valid": false,
      "instance": {
        "finding": "The proposal contains an unresolved internal tension.",
        "evidence_location": "Proposed Intervention and Expected Effects sections.",
        "action": "PRESERVE TENSION"
      },
      "expected_errors": [
        {
          "instance_path": "/action",
          "keyword": "enum",
          "rejected_value": "PRESERVE TENSION"
        }
      ]
    },
    {
      "id": "ACTION-003",
      "name": "Coherence rejects Clarity action",
      "target": "coherenceFinding",
      "expected_valid": false,
      "instance": {
        "finding": "A major conclusion lacks clear provenance.",
        "evidence_location": "Structural Analysis section.",
        "action": "RESTORE PROVENANCE"
      },
      "expected_errors": [
        {
          "instance_path": "/action",
          "keyword": "enum",
          "rejected_value": "RESTORE PROVENANCE"
        }
      ]
    },
    {
      "id": "ACTION-004",
      "name": "Clarity rejects Continuity action",
      "target": "clarityFinding",
      "expected_valid": false,
      "instance": {
        "finding": "A constraint disappears between analysis and candidate action.",
        "evidence_location": "Analysis and Candidate Actions sections.",
        "action": "RESTORE CONTINUITY"
      },
      "expected_errors": [
        {
          "instance_path": "/action",
          "keyword": "enum",
          "rejected_value": "RESTORE CONTINUITY"
        }
      ]
    },
    {
      "id": "ACTION-005",
      "name": "Continuity rejects Awareness action",
      "target": "continuityFinding",
      "expected_valid": false,
      "instance": {
        "finding": "An assumption needs to be made explicit.",
        "evidence_location": "Issue Record and final comparison.",
        "action": "EXPOSE ASSUMPTION"
      },
      "expected_errors": [
        {
          "instance_path": "/action",
          "keyword": "enum",
          "rejected_value": "EXPOSE ASSUMPTION"
        }
      ]
    },
    {
      "id": "ACTION-006",
      "name": "Awareness rejects undefined action",
      "target": "awarenessFinding",
      "expected_valid": false,
      "instance": {
        "finding": "The observer recommends an undefined operation.",
        "evidence_location": "Candidate Actions section.",
        "action": "REWRITE EVERYTHING"
      },
      "expected_errors": [
        {
          "instance_path": "/action",
          "keyword": "enum",
          "rejected_value": "REWRITE EVERYTHING"
        }
      ]
    },
    {
      "id": "ACTION-007",
      "name": "Previous unconstrained action remains invalid",
      "target": "awarenessFinding",
      "expected_valid": false,
      "instance": {
        "finding": "Regional applicability remains an assumption.",
        "evidence_location": "Issue Record ASSUMED section.",
        "action": "PRESERVE ASSUMPTION"
      },
      "expected_errors": [
        {
          "instance_path": "/action",
          "keyword": "enum",
          "rejected_value": "PRESERVE ASSUMPTION"
        }
      ]
    },
    {
      "id": "ACTION-008",
      "name": "Awareness accepts valid action",
      "target": "awarenessFinding",
      "expected_valid": true,
      "instance": {
        "finding": "Regional applicability remains an assumption and should remain explicit.",
        "evidence_location": "Issue Record ASSUMED section.",
        "action": "EXPOSE ASSUMPTION"
      },
      "expected_errors": []
    }
  ]
}
```

Assertion rule

For every negative test, the harness should verify:
```text
valid == false
at least one error.instance_path == "/action"
at least one error.keyword == "enum"
rejected value == instance.action
```

For the positive control:
```text
valid == true
errors == []
```

I would not assert the validator's full human-readable error message. Different JSON Schema implementations phrase the same Draft 2020-12 failure differently. The stable contract is:

test ID → validity → instance path → failed keyword → rejected value

That gives us deterministic test intent without unnecessarily binding TriadicFrameworks to one validator implementation.

---

I’d keep the validator deliberately small and dependency-light. This version uses Python’s jsonschema, validates the full test suite against the selected $defs target, and checks the error assertions without depending on validator-specific message wording.

```python
#!/usr/bin/env python3
"""
5Guides Observer action-constraint validator.

Validates data-driven test cases against the Guide-specific $defs in the
minimal JSON Schema and verifies validator-neutral error assertions.

Requires:
    jsonschema
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from referencing import Registry, Resource


SCHEMA_FILE = Path("5guides-observer-minimal.schema.json")
TEST_FILE = Path("5guides-observer-action-tests.json")

TARGETS = {
    "awarenessFinding",
    "alignmentFinding",
    "coherenceFinding",
    "clarityFinding",
    "continuityFinding",
}


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def json_pointer(parts: Any) -> str:
    """Convert a jsonschema path deque into a JSON Pointer."""
    escaped = []

    for part in parts:
        value = str(part)
        value = value.replace("~", "~0").replace("/", "~1")
        escaped.append(value)

    return "/" + "/".join(escaped) if escaped else ""


def make_target_validator(
    schema: dict[str, Any],
    target: str,
) -> Draft202012Validator:
    """
    Construct a validator for one Guide-specific definition while retaining
    access to the root schema so internal $refs continue to resolve.
    """
    if target not in TARGETS:
        raise ValueError(f"Unsupported target: {target}")

    if "$defs" not in schema or target not in schema["$defs"]:
        raise KeyError(f"Schema definition not found: {target}")

    schema_id = schema.get(
        "$id",
        "https://www.triadicframeworks.org/schemas/"
        "5guides-observer-minimal.schema.json",
    )

    root_schema = dict(schema)
    root_schema["$id"] = schema_id

    registry = Registry().with_resource(
        schema_id,
        Resource.from_contents(root_schema),
    )

    target_schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$ref": f"{schema_id}#/$defs/{target}",
    }

    return Draft202012Validator(
        target_schema,
        registry=registry,
    )


def normalize_errors(
    errors: list[Any],
    instance: dict[str, Any],
) -> list[dict[str, Any]]:
    """Reduce validator errors to the stable assertion fields."""
    normalized = []

    for error in errors:
        path = json_pointer(error.absolute_path)

        rejected_value = None
        if path == "/action":
            rejected_value = instance.get("action")

        normalized.append(
            {
                "instance_path": path,
                "keyword": error.validator,
                "rejected_value": rejected_value,
            }
        )

    return normalized


def assertion_matches(
    expected: dict[str, Any],
    actual_errors: list[dict[str, Any]],
) -> bool:
    """
    Match only stable JSON Schema properties.

    Human-readable validator error text is intentionally ignored.
    """
    return any(
        actual.get("instance_path") == expected.get("instance_path")
        and actual.get("keyword") == expected.get("keyword")
        and actual.get("rejected_value") == expected.get("rejected_value")
        for actual in actual_errors
    )


def run_test(
    schema: dict[str, Any],
    test: dict[str, Any],
) -> tuple[bool, list[str]]:
    target = test["target"]
    instance = test["instance"]
    expected_valid = test["expected_valid"]
    expected_errors = test.get("expected_errors", [])

    validator = make_target_validator(schema, target)

    raw_errors = sorted(
        validator.iter_errors(instance),
        key=lambda error: list(error.absolute_path),
    )

    actual_errors = normalize_errors(raw_errors, instance)
    actual_valid = len(raw_errors) == 0

    failures = []

    if actual_valid != expected_valid:
        failures.append(
            f"validity mismatch: expected {expected_valid}, "
            f"got {actual_valid}"
        )

    for expected_error in expected_errors:
        if not assertion_matches(expected_error, actual_errors):
            failures.append(
                "expected error not found: "
                + json.dumps(expected_error, ensure_ascii=False)
            )

    if expected_valid and actual_errors:
        failures.append(
            "expected no validation errors, got: "
            + json.dumps(actual_errors, ensure_ascii=False)
        )

    return not failures, failures


def main() -> int:
    try:
        schema = load_json(SCHEMA_FILE)
        suite = load_json(TEST_FILE)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR loading input: {exc}", file=sys.stderr)
        return 2

    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        print(f"ERROR: schema itself is invalid: {exc}", file=sys.stderr)
        return 2

    tests = suite.get("tests", [])

    if not tests:
        print("ERROR: test suite contains no tests.", file=sys.stderr)
        return 2

    passed = 0

    for test in tests:
        test_id = test.get("id", "UNKNOWN")
        name = test.get("name", "Unnamed test")

        try:
            success, failures = run_test(schema, test)
        except Exception as exc:
            success = False
            failures = [f"test execution error: {exc}"]

        if success:
            passed += 1
            print(f"{test_id}  PASS  {name}")
        else:
            print(f"{test_id}  FAIL  {name}")
            for failure in failures:
                print(f"    {failure}")

    total = len(tests)

    print()
    print(f"Result: {passed}/{total} PASS")

    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

Expected result for the suite we just defined:
```text
ACTION-001  PASS  Awareness rejects Alignment action
ACTION-002  PASS  Alignment rejects Coherence action
ACTION-003  PASS  Coherence rejects Clarity action
ACTION-004  PASS  Clarity rejects Continuity action
ACTION-005  PASS  Continuity rejects Awareness action
ACTION-006  PASS  Awareness rejects undefined action
ACTION-007  PASS  Previous unconstrained action remains invalid
ACTION-008  PASS  Awareness accepts valid action

Result: 8/8 PASS
```

The important design choice is that the Python harness doesn't assert jsonschema's human-readable error wording. It checks the durable pieces we established instead: validity + /action + enum + rejected value. That keeps the test contract focused on our schema rather than the particular wording of a validator implementation.

---

I’d extend the existing harness rather than create a second runner. The integration layer should validate complete observer documents, especially the conditional revision branch and invariants that the action-only tests cannot exercise.

Add these full-schema fixtures to the test suite
```json
{
  "integration_tests": [
    {
      "id": "FULL-001",
      "name": "Valid no-revision observer document",
      "expected_valid": true,
      "fixture_file": "fixtures/observer-valid-no-revision.json",
      "expected_errors": []
    },
    {
      "id": "FULL-002",
      "name": "Valid revision-required observer document",
      "expected_valid": true,
      "fixture_file": "fixtures/observer-valid-revision.json",
      "expected_errors": []
    },
    {
      "id": "FULL-003",
      "name": "Revision YES requires post_revision_record",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-revision.json",
        "remove": "/revision_decision/post_revision_record"
      },
      "expected_errors": [
        {
          "instance_path": "/revision_decision",
          "keyword": "required"
        }
      ]
    },
    {
      "id": "FULL-004",
      "name": "Revision NO forbids post_revision_record",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-no-revision.json",
        "copy_from": "fixtures/observer-valid-revision.json",
        "copy_path": "/revision_decision/post_revision_record",
        "to_path": "/revision_decision/post_revision_record"
      },
      "expected_errors": [
        {
          "instance_path": "/revision_decision",
          "keyword": "not"
        }
      ]
    },
    {
      "id": "FULL-005",
      "name": "Revision passes cannot exceed one",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-revision.json",
        "replace": {
          "/observer_status/revision_passes": 2
        }
      },
      "expected_errors": [
        {
          "instance_path": "/observer_status/revision_passes",
          "keyword": "maximum"
        }
      ]
    },
    {
      "id": "FULL-006",
      "name": "Revision cannot introduce new evidence",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-revision.json",
        "replace": {
          "/revision_decision/post_revision_record/new_evidence_introduced": "YES"
        }
      },
      "expected_errors": [
        {
          "instance_path": "/revision_decision/post_revision_record/new_evidence_introduced",
          "keyword": "const"
        }
      ]
    },
    {
      "id": "FULL-007",
      "name": "Revision cannot change Issue Record",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-revision.json",
        "replace": {
          "/revision_decision/post_revision_record/issue_record_changed": "YES"
        }
      },
      "expected_errors": [
        {
          "instance_path": "/revision_decision/post_revision_record/issue_record_changed",
          "keyword": "const"
        }
      ]
    },
    {
      "id": "FULL-008",
      "name": "Final status cannot claim validation",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-no-revision.json",
        "replace": {
          "/observer_status/result_status": "VALIDATED"
        }
      },
      "expected_errors": [
        {
          "instance_path": "/observer_status/result_status",
          "keyword": "const"
        }
      ]
    },
    {
      "id": "FULL-009",
      "name": "Unknown top-level property rejected",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-no-revision.json",
        "add": {
          "/preferred_framework": "RTT"
        }
      },
      "expected_errors": [
        {
          "instance_path": "",
          "keyword": "additionalProperties"
        }
      ]
    },
    {
      "id": "FULL-010",
      "name": "Cross-Guide action rejected inside full document",
      "expected_valid": false,
      "mutate": {
        "source": "fixtures/observer-valid-no-revision.json",
        "replace": {
          "/observer_report/awareness/action": "REALIGN PROPOSAL"
        }
      },
      "expected_errors": [
        {
          "instance_path": "/observer_report/awareness/action",
          "keyword": "enum"
        }
      ]
    }
  ]
}
```

Extend the Python runner

This plugs into the validator code we already wrote and adds JSON Pointer mutation plus full-document validation.
```python
from copy import deepcopy
from typing import Any


def pointer_parts(pointer: str) -> listif pointer == "":
        return []

    if not pointer.startswith("/"):
        raise ValueError(f"Invalid JSON Pointer: {pointer}")

    return [
        part.replace("~1", "/").replace("~0", "~")
        for part in pointer[1:].split("/")
    ]


def get_pointer(document: Any, pointer: str) -> Any:
    current = document

    for part in pointer_parts(pointer):
        if isinstance(current, list):
            current = current[int(part)]
        else:
            current = current[part]

    return current


def pointer_parent(document: Any, pointer: str) -> tuple[Any, str]:
    parts = pointer_parts(pointer)

    if not parts:
        raise ValueError("Cannot mutate the document root.")

    current = document

    for part in parts[:-1]:
        if isinstance(current, list):
            current = current[int(part)]
        else:
            current = current[part]

    return current, parts[-1]


def set_pointer(document: Any, pointer: str, value: Any) -> None:
    parent, key = pointer_parent(document, pointer)

    if isinstance(parent, list):
        parent[int(key)] = value
    else:
        parent[key] = value


def remove_pointer(document: Any, pointer: str) -> None:
    parent, key = pointer_parent(document, pointer)

    if isinstance(parent, list):
        del parent[int(key)]
    else:
        del parent[key]


def build_integration_instance(
    test: dict[str, Any],
    base_dir: Path,
) -> dict[str, Any]:
    if "fixture_file" in test:
        return load_json(base_dir / test["fixture_file"])

    mutation = test["mutate"]
    instance = deepcopy(load_json(base_dir / mutation["source"]))

    if "remove" in mutation:
        remove_pointer(instance, mutation["remove"])

    for pointer, value in mutation.get("replace", {}).items():
        set_pointer(instance, pointer, value)

    for pointer, value in mutation.get("add", {}).items():
        set_pointer(instance, pointer, value)

    if "copy_from" in mutation:
        copy_document = load_json(base_dir / mutation["copy_from"])
        copied_value = deepcopy(
            get_pointer(copy_document, mutation["copy_path"])
        )
        set_pointer(instance, mutation["to_path"], copied_value)

    return instance


def run_full_schema_test(
    validator: Draft202012Validator,
    test: dict[str, Any],
    base_dir: Path,
) -> tuple[bool, list[str]]:
    instance = build_integration_instance(test, base_dir)

    raw_errors = sorted(
        validator.iter_errors(instance),
        key=lambda error: (
            list(error.absolute_path),
            str(error.validator),
        ),
    )

    actual_valid = len(raw_errors) == 0

    actual_errors = [
        {
            "instance_path": json_pointer(error.absolute_path),
            "keyword": error.validator,
        }
        for error in raw_errors
    ]

    failures = []

    if actual_valid != test["expected_valid"]:
        failures.append(
            f"validity mismatch: expected {test['expected_valid']}, "
            f"got {actual_valid}"
        )

    for expected in test.get("expected_errors", []):
        matched = any(
            actual["instance_path"] == expected["instance_path"]
            and actual["keyword"] == expected["keyword"]
            for actual in actual_errors
        )

        if not matched:
            failures.append(
                "expected integration error not found: "
                + json.dumps(expected, ensure_ascii=False)
            )

    if test["expected_valid"] and actual_errors:
        failures.append(
            "expected no validation errors, got: "
            + json.dumps(actual_errors, ensure_ascii=False)
        )

    return not failures, failures


def run_integration_tests(
    schema: dict[str, Any],
    suite: dict[str, Any],
    base_dir: Path,
) -> tuple[int, int]:
    validator = Draft202012Validator(schema)

    passed = 0
    tests = suite.get("integration_tests", [])

    for test in tests:
        test_id = test["id"]
        name = test["name"]

        try:
            success, failures = run_full_schema_test(
                validator,
                test,
                base_dir,
            )
        except Exception as exc:
            success = False
            failures = [f"test execution error: {exc}"]

        if success:
            passed += 1
            print(f"{test_id}  PASS  {name}")
        else:
            print(f"{test_id}  FAIL  {name}")
            for failure in failures:
                print(f"    {failure}")

    return passed, len(tests)
```

Then add this to main() after the existing action tests:
```python
    integration_passed, integration_total = run_integration_tests(
        schema,
        suite,
        TEST_FILE.parent,
    )

    grand_passed = passed + integration_passed
    grand_total = total + integration_total

    print()
    print(f"Action tests:      {passed}/{total} PASS")
    print(
        f"Integration tests: "
        f"{integration_passed}/{integration_total} PASS"
    )
    print(f"Overall:           {grand_passed}/{grand_total} PASS")

    return 0 if grand_passed == grand_total else 1
```

With the eight action tests plus these ten integrations, the intended clean run is:
```text
Action tests:      8/8 PASS
Integration tests: 10/10 PASS
Overall:           18/18 PASS
```

The integration suite now tests something substantially stronger than the isolated enums: complete valid documents, both revision branches, the one-revision ceiling, evidence immutability, Issue Record immutability, status invariants, closed-object behavior, and Guide-action isolation in situ.

One detail I'd preserve: these tests assert that the expected error exists, rather than requiring it to be the validator's only error. Conditional JSON Schema constructs such as if/then/else, not, and nested $refs can legitimately cause validators to expose additional diagnostics. The protocol contract should care about the intended failure, not incidental diagnostic formatting.

---

