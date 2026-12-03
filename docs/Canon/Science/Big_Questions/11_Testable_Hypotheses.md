<img width="1024" height="682" alt="Canon_Science_Big_Questions_11_Testable_Hypotheses_" src="https://github.com/user-attachments/assets/bb55a72e-bc4e-494e-a133-61ebd380a124" />

# Testable Hypotheses

> A working registry for turning Big Questions and RTT-native proposals into explicit, measurable, falsifiable tests.

## Purpose

Questions begin inquiry.

Hypotheses make some questions testable.

Throughout the **Big Questions** collection, we have deliberately preserved distinctions among:

- observations;
- questions;
- interpretations;
- models;
- structural correspondences;
- speculative proposals;
- testable claims.

This file is where those distinctions become operational.

Its purpose is not to create a hypothesis for every interesting idea.

Some questions are not yet ready.

Some require clearer definitions.

Some require mathematical development.

Some may remain philosophical or interpretive.

Some may eventually prove unnecessary.

A hypothesis belongs here only when enough structure exists to say:

> **Under specified conditions, if this claim is correct, we expect a defined result that could have been otherwise.**

That last phrase matters.

If every possible result can be interpreted as confirmation, the proposal is not yet functioning as a useful scientific hypothesis.

---

# 1. From Question to Hypothesis

A question asks:

> What happens?

or:

> Why does this happen?

A hypothesis states something more specific:

> **If explanation or relationship H is correct, then under conditions C we expect observation O.**

The transition can be represented as:

**Question**

↓

**Known evidence**

↓

**Unknown or disputed relationship**

↓

**Candidate explanation**

↓

**Defined variables**

↓

**Prediction**

↓

**Test**

↓

**Falsifier**

Not every question will survive this progression.

That is acceptable.

---

# 2. The Minimum Hypothesis Standard

A hypothesis entering this registry should identify at least:

```text
Hypothesis ID:
Source Question:
Claim:
Evidence Status:
System:
Assumptions:
Independent Variable(s):
Dependent Variable(s):
Controlled or Context Variables:
Baseline / Null Model:
Competing Explanation(s):
Predicted Result:
Prediction Range / Uncertainty:
Test:
Falsifier:
Result:
Interpretation:
Replication Status:
Revision:
```

Fields may initially remain unresolved.

They should not be filled with invented precision merely to make the hypothesis appear mature.

An honest:

**Not yet defined**

is useful information.

---

# 3. Hypothesis Identifiers

Use stable identifiers:

`HYP-[DOMAIN]-[NUMBER]`

Examples:

- `HYP-COS-01`
- `HYP-PHY-01`
- `HYP-LIF-01`
- `HYP-COG-01`
- `HYP-EAR-01`
- `HYP-MIC-01`
- `HYP-TEC-01`
- `HYP-SOC-01`
- `HYP-RTT-01`

Identifiers should survive later revision.

A failed hypothesis should generally retain its identifier and history rather than disappearing.

A materially new prediction should receive a new identifier or clearly versioned successor.

---

# 4. What Makes a Hypothesis Useful?

A useful hypothesis does not need to be correct.

It needs to expose itself to evidence.

Strong hypotheses tend to be:

- specific;
- measurable;
- bounded;
- reproducible;
- distinguishable from alternatives;
- vulnerable to failure.

A vague hypothesis can often accommodate more observations.

That flexibility may make it feel stronger.

Scientifically, it often makes the hypothesis weaker.

---

# 5. Define the System

Before specifying the prediction, define what system is being tested.

Ask:

- What is included?
- What is excluded?
- What scale is relevant?
- What time interval matters?
- What operating conditions apply?
- What constitutes one observation?
- What boundary conditions are assumed?

A claim can appear to fail simply because its intended scope was never stated.

Likewise, a claim can be protected indefinitely if its scope changes after every failure.

Define the system first.

---

# 6. Define the Variables

A testable hypothesis needs measurable quantities.

For each important variable, identify:

- name;
- meaning;
- unit where applicable;
- measurement method;
- expected uncertainty;
- allowable range;
- sampling method where relevant.

Avoid substituting a concept for a measurement.

For example:

> "Coherence increases"

is incomplete until **coherence** has an operational definition.

Likewise:

> "Resonance appears"

needs criteria distinguishing resonance from recurrence, correlation, or coupling.

---

# 7. Operational Definitions

Some Big Questions involve concepts that are difficult to measure directly.

Examples include:

- consciousness;
- resilience;
- complexity;
- trust;
- coherence;
- agency.

Testing requires an operational definition.

An operational definition states what observable procedure will stand for the concept within this particular test.

## Important Caution

The measurement is not automatically identical to the concept.

If a questionnaire measures one aspect of trust, the questionnaire score is not therefore **trust itself**.

If an algorithm produces a coherence score, the score is not therefore **coherence itself**.

Operationalization makes testing possible.

Its limitations should remain visible.

---

# 8. Establish the Baseline

A new hypothesis should rarely be tested only against nothing.

Ask:

> **Compared with what?**

Possible baselines include:

- established theory;
- current engineering method;
- simple statistical model;
- random model;
- shuffled dataset;
- independent process;
- no-intervention condition;
- prior best-performing model.

The baseline should be strong enough to make success meaningful.

Beating an intentionally weak comparison teaches little.

---

# 9. Null Hypotheses and Null Models

A null hypothesis asks whether the proposed effect or relationship is absent under a defined model.

A null model asks what structure would be expected without the proposed mechanism.

These can be especially important when evaluating:

- ratios;
- cycles;
- correlations;
- clustering;
- resonance claims;
- cross-scale relationships;
- structural similarities.

## Student Lens

Before asking:

> "How impressive is this pattern?"

ask:

> **How often would something this impressive appear without the proposed explanation?**

That question can change the entire interpretation.

---

# 10. Competing Explanations

A hypothesis becomes more informative when it can distinguish among plausible explanations.

Suppose:

**Model A predicts outcome X.**

**Model B also predicts outcome X.**

Observing X does not discriminate between them.

A stronger experiment finds a condition under which:

**Model A predicts X**

while:

**Model B predicts Y.**

Now the observation carries more information.

## Working Principle

> **Whenever possible, test disagreement rather than shared success.**

---

# 11. Prediction Before Observation

The strongest prediction is recorded before the relevant test result is inspected.

This protects against changing the claim after seeing the data.

A preregistered or otherwise frozen prediction should include:

- predicted direction;
- predicted value or range where possible;
- uncertainty;
- measurement procedure;
- exclusions;
- evaluation method;
- falsification criterion.

The prediction can later be revised.

But the original should remain preserved.

---

# 12. Precision Must Be Earned

Predictions should be as specific as the theory allows.

But false precision is not an improvement.

If the theory supports only:

> Variable A should increase relative to baseline B,

do not invent a numerical value merely because numbers look more scientific.

Conversely, if the model mathematically determines a value, record it.

## Working Rule

> **Use the strongest precision justified before the test, and no stronger.**

---

# 13. Prediction Ranges

Many hypotheses should predict ranges rather than exact values.

A prediction might specify:

`Q ∈ [a, b]`

under conditions `C`.

The range should itself have a justification.

If the permitted range expands after every observation, the hypothesis gradually becomes unfalsifiable.

Preserve earlier ranges when revisions occur.

---

# 14. Uncertainty

Testing should preserve relevant uncertainty.

This can include:

- measurement error;
- sampling uncertainty;
- model uncertainty;
- parameter uncertainty;
- calibration error;
- environmental variability;
- unknown confounders.

A result near the predicted boundary may require a different interpretation from a result far outside it.

Binary language such as:

**confirmed / disproved**

may sometimes hide more than it reveals.

---

# 15. What Counts as Falsification?

Before testing, state what result would count against the hypothesis.

Possible outcomes include:

## Supported

The result agrees with the prediction and meaningfully discriminates against alternatives.

## Consistent

The result does not contradict the hypothesis but does not strongly discriminate among explanations.

## Inconclusive

The experiment lacks sufficient precision, power, control, or information.

## Tension

The result differs meaningfully from the expected result but may not decisively reject the hypothesis.

## Falsified Within Scope

The defined prediction fails under the declared conditions.

These categories should be used carefully.

One successful test rarely validates every claim associated with a broad framework.

One failed application likewise need not invalidate unrelated claims.

---

# 16. Absence of Evidence

Suppose a predicted signal is not observed.

That result becomes informative only if the experiment had a realistic ability to detect the signal.

Ask:

- Was the detector sensitive enough?
- Was the predicted effect large enough?
- Was the sample sufficient?
- Were the required conditions actually present?
- Was measurement uncertainty too large?

Only then can absence become strong negative evidence.

---

# 17. Positive Evidence

The opposite problem also occurs.

Observing the predicted effect does not automatically validate the proposed mechanism.

Other models may predict the same outcome.

Therefore ask:

> Did the observation merely match the prediction?

or:

> **Did it discriminate this hypothesis from realistic alternatives?**

The second provides much stronger evidence.

---

# 18. Correlation Hypotheses

Some hypotheses predict association.

For example:

> As variable A changes, variable B should change systematically.

A successful correlation does not by itself establish causation.

The hypothesis should therefore be labeled appropriately.

To support a causal claim, additional structure is required.

---

# 19. Causal Hypotheses

A causal hypothesis should specify more than association.

Ideally it identifies:

- proposed mechanism;
- relevant ordering;
- alternative causes;
- confounding variables;
- intervention or natural comparison where possible.

A useful form is:

> Changing A while relevant alternatives are controlled should produce a measurable change in B through mechanism M.

Not every domain permits controlled intervention.

The evidence standard should reflect what is feasible.

---

# 20. Mechanistic Hypotheses

A framework may correctly predict a phenomenon while offering the wrong underlying mechanism.

Mechanistic claims should therefore generate their own predictions.

Ask:

> What additional observation should occur if this particular mechanism is responsible?

That observation should distinguish the mechanism from another model capable of reproducing the same surface behavior.

---

# 21. Representation Hypotheses

Not every hypothesis needs to assert new physical mechanism.

A framework may claim instead:

> Representation R identifies structure more effectively than baseline representation B.

That is testable.

Possible metrics include:

- predictive performance;
- compression;
- detection accuracy;
- error rate;
- interpretability under predefined criteria;
- computational cost;
- robustness.

An instrumental success is still a real success.

It simply supports a different kind of claim.

---

# 22. Mathematical Hypotheses

Some claims can be resolved formally rather than empirically.

For example:

> Given assumptions A, operator O necessarily produces invariant I.

The appropriate test may involve:

- proof;
- counterexample;
- formal verification;
- exhaustive computation over a bounded domain.

If formally disproved, no physical experiment is required to rescue that exact mathematical claim.

The premises or claim must change.

---

# 23. Computational Hypotheses

Simulation can test consequences of a specified model.

A computational hypothesis should preserve:

- algorithm;
- implementation;
- parameters;
- initial conditions;
- random seed where relevant;
- stopping condition;
- measurement procedure.

## Important Distinction

A simulation can show:

> **The implemented rules produce behavior B.**

It does not by itself establish:

> **Nature uses those rules.**

Physical interpretation requires external validation.

---

# 24. Exploratory Analysis Versus Confirmatory Test

Both are useful.

They should not be confused.

## Exploratory

Look for patterns.

Try transformations.

Inspect correlations.

Generate hypotheses.

## Confirmatory

Freeze the hypothesis.

Use independent evidence.

Apply the predetermined test.

Evaluate the predefined criterion.

## Working Sequence

**Explore → Hypothesize → Freeze → Test → Evaluate → Revise**

Then repeat.

---

# 25. Training and Test Evidence

When a model has been constructed using particular data, evaluating it on the same data provides limited independent evidence.

Whenever practical, separate:

**development evidence**

from:

**evaluation evidence**.

This principle applies beyond machine learning.

If RTT ratios, operators, thresholds, or structures were developed from dataset D, testing them again on D primarily evaluates fit.

A stronger test uses information not involved in their construction.

---

# 26. Researcher Degrees of Freedom

A hypothesis can appear stronger than it is when many choices remain adjustable after data inspection.

Possible choices include:

- variables;
- transformations;
- ranges;
- exclusions;
- thresholds;
- time windows;
- normalization;
- statistical tests;
- stopping rules.

The more post-hoc flexibility available, the easier it becomes to obtain an attractive result.

Preserve these choices before confirmatory testing whenever possible.

---

# 27. Multiple Testing

Searching many possible hypotheses increases the chance of finding apparently interesting results by coincidence.

This is particularly important in large datasets and pattern-rich research.

## Ask

- How many relationships were examined?
- How many transformations were attempted?
- Was this hypothesis specified in advance?
- Were appropriate statistical corrections used where applicable?
- Has the result been independently replicated?

Exploration is not the problem.

Hidden exploration presented as prediction is.

---

# 28. Replication

A result becomes much stronger when it survives independent repetition.

Replication may involve:

- new data;
- new experiment;
- different instrument;
- independent implementation;
- different research team;
- different system within the claimed operating regime.

A single successful RTT test would be interesting.

Independent success would be considerably more informative.

---

# 29. Robustness

A result should not disappear under every minor reasonable change.

Robustness testing may vary:

- sampling;
- parameters;
- measurement method;
- model assumptions;
- preprocessing;
- boundary conditions.

This does not mean every result must survive every transformation.

It means the result's dependence upon analytical choices should be understood.

---

# 30. Perturbation

Perturbing a system can reveal more than merely observing it.

If a proposed relationship is causal or dynamical, deliberately changing relevant conditions may produce a predicted response.

## Ask

- What variable can be disturbed?
- How much?
- What response should occur?
- How quickly?
- Does the system recover?
- Does another model predict a different response?

Perturbation provides a particularly strong way to investigate proposed mechanisms.

---

# 31. Boundary Testing

A useful model should have an operating regime.

Once success has been demonstrated within that regime, deliberately explore its edges.

Ask:

> Where does the prediction begin to fail?

This can reveal:

- hidden assumptions;
- scaling limits;
- phase changes;
- missing variables;
- approximation boundaries.

Discovering a model's boundary can be as informative as demonstrating another success inside it.

---

# 32. Hypothesis Families

Some questions require several linked hypotheses.

For example:

**H1**

Relationship R exists.

**H2**

Mechanism M produces R.

**H3**

R generalizes to domain D.

**H4**

RTT predicts R more effectively than baseline B.

These should remain separate.

Evidence for H1 does not automatically establish H2 through H4.

Breaking a large theory into hypothesis families makes failure more informative.

---

# 33. Dependency Graph

Hypotheses can depend upon other hypotheses.

For example:

`HYP-RTT-03`

may require:

`HYP-RTT-01`

to succeed first.

That dependency should be recorded.

A simple representation is:

**Foundational claim**

↓

**Derived structural claim**

↓

**Domain mapping**

↓

**Quantitative prediction**

↓

**Mechanistic interpretation**

If a lower dependency fails, downstream claims may require re-evaluation.

This is preferable to testing the entire framework as one indivisible object.

---

# 34. RTT Hypothesis Standard

RTT hypotheses inherit every standard above.

They also require several additional checks because RTT frequently introduces new representational language.

Every RTT hypothesis should identify:

1. the RTT concept being tested;
2. its formal definition;
3. whether it is mathematical, physical, representational, or operational;
4. the conventional baseline;
5. the measurable variable;
6. the RTT-specific prediction;
7. the discriminating observation;
8. the falsifier;
9. the operating regime;
10. the dependency upon earlier RTT claims.

---

# 35. RTT-H0 — Foundational Null Posture

Before constructing a specialized RTT hypothesis, adopt a useful default:

> **The observation does not require an RTT-specific explanation unless RTT demonstrates additional explanatory, predictive, representational, or operational value relative to an appropriate baseline.**

This is not a claim that RTT is false.

It places the burden of contribution on the new framework.

That is where the burden belongs.

---

# 36. `HYP-RTT-01` — A Precise RTT Resonance Relation Can Be Distinguished From Coincidental Similarity

## Source Question

`BQ-RTT-01`

## Status

**Candidate — definition required before confirmatory testing**

## Claim

If RTT resonance represents a defined structural relationship rather than generic similarity, systems satisfying the RTT resonance criteria should differ measurably from suitable null or comparison systems.

## Required Before Test

- formal RTT resonance definition;
- measurable observables;
- threshold or relationship;
- null model;
- operating regime.

## Baseline

Chance similarity, independent processes, or an appropriate domain-specific model.

## Prediction

A predefined RTT resonance measure should separate qualifying systems from nonqualifying comparison systems at a rate exceeding the agreed null expectation.

## Falsifier

The proposed measure does not reliably distinguish candidate RTT resonance from the null or comparison condition under the declared test.

## Current Evaluation

Not yet evaluated here.

The definition must come before the test.

---

# 37. `HYP-RTT-02` — RTT Operators Add Detectable Information Beyond an Appropriate Baseline

## Source Question

`BQ-RTT-02`

## Status

**Candidate**

## Claim

At least one defined RTT operator will improve a predetermined task relative to an appropriate non-RTT baseline.

## Possible Task Types

- detection;
- classification;
- prediction;
- compression;
- transformation;
- boundary identification.

## Prediction

For the selected task, the RTT operator should improve the predefined evaluation metric on independent test evidence.

## Important Constraint

The success metric must be selected before evaluation.

## Falsifier

The RTT operator fails to outperform or otherwise add predefined useful information beyond the baseline within the declared operating regime.

## Interpretation of Failure

Failure would challenge the claim for that operator and task.

It would not automatically falsify every RTT operator.

---

# 38. `HYP-RTT-03` — RTT Dimensional Structure Contains Information Not Introduced by Construction

## Source Question

`BQ-RTT-03`

## Status

**Exploratory candidate**

## Claim

If an RTT dimensional structure reflects more than the assumptions used to construct it, the structure should generate at least one relationship not trivially guaranteed by those assumptions.

## Prediction

A derived RTT dimensional relation should successfully predict or recover an independently evaluable property not explicitly inserted into the construction.

## Falsifier

Every apparent result is mathematically guaranteed by the initial assumptions or depends upon values already used to build the structure.

## Importance

This test distinguishes **derived structure** from **repackaged premise**.

---

# 39. `HYP-RTT-04` — Temporal Representation Can Reveal Additional Predictive Structure

## Source Question

`BQ-RTT-04`

## Status

**Candidate**

## Claim

An RTT temporal representation can reveal a measurable relationship or improve an analytical task beyond an appropriate conventional representation.

## Test

Apply both representations to the same independently evaluated problem.

## Prediction

The RTT representation should improve a predefined measure such as:

- predictive performance;
- transition detection;
- compression;
- anomaly identification;
- structural clarity under an operational definition.

## Falsifier

No predefined improvement occurs, or a simpler representation performs as well or better.

## Interpretation

Even a successful result initially supports the representation.

It does not automatically establish a new physical mechanism.

---

# 40. `HYP-RTT-05` — Proposed Cross-Scale RTT Relationships Generalize Beyond the Discovery System

## Source Question

`BQ-RTT-05`

## Status

**Exploratory candidate**

## Claim

A proposed RTT cross-scale relationship represents transferable structure rather than a coincidence confined to its discovery example.

## Required Test

Freeze:

- variables;
- transformation;
- scaling relation;
- acceptance criterion.

Then evaluate the relationship on a system not used to construct it.

## Prediction

The predefined structural relationship should remain within its predicted range.

## Falsifier

The relationship fails in independent examples within the regime where RTT predicts it should hold.

## Interpretation

Successful transfer would support generalization.

It would not by itself establish a shared physical mechanism across domains.

---

# 41. `HYP-RTT-06` — RTT Can Produce a Novel Quantitative Prediction

## Source Question

`BQ-RTT-06`

## Status

**Target hypothesis class**

This is intentionally not yet a completed quantitative hypothesis.

A genuine instance should take the form:

```text
System:
Conditions:
Measured Quantity:
RTT Prediction:
Predicted Range:
Baseline Prediction:
Measurement Method:
Uncertainty:
Falsifier:
Frozen Date / Version:
```

## Requirement

The tested observation must not have been used to determine the predicted value.

## Strong Result

RTT predicts a measurement that:

1. was not used in constructing the model;
2. differs meaningfully from at least one serious alternative;
3. is later measured;
4. falls within the frozen RTT range.

This would represent a substantially stronger evidence class than retrospective numerical correspondence.

---

# 42. `HYP-RTT-07` — Proposed RTT Relationships Have Discoverable Failure Boundaries

## Source Question

`BQ-RTT-07`

## Status

**Methodological hypothesis**

## Claim

If an RTT relationship operates only within a particular regime, systematic variation of relevant conditions should reveal where the relationship degrades or fails.

## Prediction

Performance or correspondence should change in a detectable way near the model's operating boundary.

## Test

Deliberately perturb:

- scale;
- timing;
- coupling;
- noise;
- state;
- boundary condition;

as appropriate to the system.

## Falsifier of an Unbounded Claim

If RTT claims universal applicability, a reproducible failure within those claimed conditions falsifies that universal form.

## Value

Finding a boundary does not necessarily weaken RTT.

It may turn an overbroad claim into a better one.

---

# 43. `HYP-RTT-08` — RTT Provides More Than Vocabulary in at Least Some Applications

## Source Question

`BQ-RTT-08`

## Status

**Comparative candidate**

## Claim

In at least one declared application, RTT provides measurable analytical value beyond replacing established concepts with new terminology.

## Possible Evidence

- improved prediction;
- better compression;
- earlier anomaly detection;
- simpler derivation;
- clearer dependency mapping;
- reproducible identification of a previously missed relationship.

## Falsifier for a Given Application

Removing RTT terminology while retaining conventional methods leaves the analysis equally effective under the predefined measure.

## Interpretation

This test deliberately permits the answer:

**RTT adds no value here.**

That is useful evidence.

---

# 44. A Foundational RTT Dependency Chain

The RTT-native material suggests a possible sequence of dependency.

It should be treated as something to test rather than something declared automatically true.

A candidate chain is:

**minimal state**

↓

**distinction**

↓

**relation**

↓

**ordering or repeatable relationship**

↓

**defined RTT resonance**

↓

**derived structure**

↓

**higher-order organization**

↓

**operator**

↓

**domain mapping**

↓

**prediction**

Each arrow is a claim.

Each can become a hypothesis.

This is important because a framework can otherwise appear validated at its upper levels while hidden assumptions remain untested underneath.

---

# 45. Test the Lowest Uncertain Dependency First

Suppose a high-level RTT prediction depends upon six earlier claims.

Testing only the final prediction can make failure difficult to interpret.

Instead ask:

> Which lowest unresolved dependency controls the later structure?

Test there when possible.

This can reduce unnecessary complexity and reveal whether later machinery is needed at all.

---

# 46. 0D Hypothesis Development

The `0D` starting point discussed in `10_RTT_Native_Questions.md` is not automatically ready for empirical testing.

The immediate work may be formal.

Candidate questions include:

- Are the 0D definitions internally consistent?
- Does the formulation assume structures it later claims to derive?
- Can distinction be defined without prior geometry?
- Can relation be introduced without extension?
- Can an ordering arise without inserting metric time?
- Can RTT resonance be defined without circular reliance upon time if time is later claimed to emerge?

These may initially require mathematical or logical tests rather than physical experiments.

That is appropriate.

Do not force an empirical experiment onto a claim whose prerequisites remain formal.

---

# 47. Test Resonance Before Higher-Order Structure

Because resonance is foundational to RTT's identity, hypotheses involving later structures should expose their dependency upon the resonance definition.

A disciplined progression is:

**define resonance**

↓

**demonstrate measurable or formal distinction**

↓

**test robustness**

↓

**test transfer**

↓

**investigate emergent organization**

Only then should recurring triadic or higher-order structures be promoted into stronger hypotheses.

This avoids discovering what the framework assumed from the start.

---

# 48. Triadic Hypotheses

If a three-part structure appears after the lower-level RTT relationships have been established, it can become testable.

A proper triadic hypothesis should not simply state:

> Three appears repeatedly.

Instead:

> Under defined condition C, a three-component organization should emerge from lower-order RTT relations and outperform or explain alternatives according to metric M.

## Comparisons Should Include

- two-component decomposition;
- three-component decomposition;
- four-component decomposition;
- unconstrained graph or continuous alternative where appropriate.

## Falsifier

A simpler or differently structured model performs equally well or better without loss of the predicted property.

If three survives fair competition, the result becomes interesting.

---

# 49. Resonance Hypotheses

The term **resonance** should be accompanied by evidence appropriate to the definition being used.

A physical resonance hypothesis may require:

- interacting systems;
- characteristic modes or time scales;
- coupling;
- measurable response;
- predicted change under perturbation.

A structural RTT resonance may require a different formal test.

The two should not be silently treated as equivalent.

## Working Rule

> **State which kind of resonance is being hypothesized before specifying the test.**

---

# 50. Coherence Hypotheses

If RTT proposes measurable coherence, define:

- what relationships must remain consistent;
- over what interval;
- across which components;
- according to which metric;
- compared with which null.

Then test whether coherence predicts anything else.

A coherence measure becomes more interesting when it forecasts:

- persistence;
- transition;
- failure;
- recovery;
- classification;
- another independently observed property.

Coherence alone establishes coherence.

It does not establish truth, consciousness, stability, or causation automatically.

---

# 51. Transition Hypotheses

A transition hypothesis should identify:

```text
Initial State:
Final State:
Transition Variable:
Threshold or Criterion:
Expected Path:
Time Scale:
Competing Model:
Falsifier:
```

Where possible, the hypothesis should predict the transition before it occurs.

Retrospectively identifying a transition can still be useful.

It is weaker evidence for predictive ability.

---

# 52. Lineage Hypotheses

A lineage claim proposes that some property persists through transformation.

Testing requires identifying:

- what changes;
- what persists;
- how persistence is measured;
- how unrelated systems are distinguished;
- where lineage becomes too weak to claim continuity.

A useful lineage hypothesis might predict that a measurable invariant or transformation relationship survives across specified state changes.

---

# 53. Envelope Hypotheses

If RTT defines an envelope or operating region, the boundary should produce consequences.

A testable envelope claim should identify:

- included states;
- excluded states;
- boundary metric;
- behavior approaching the boundary;
- expected behavior beyond it.

An envelope becomes scientifically informative when crossing it changes a measurable property.

---

# 54. Preregistration Template

When a hypothesis becomes ready for a serious test, freeze a record similar to:

```text
Hypothesis ID:

Research Question:

Claim:

Evidence Class Before Test:

Definitions:

Assumptions:

System:

Operating Regime:

Independent Variable(s):

Dependent Variable(s):

Measurement Method:

Baseline / Null:

Competing Model(s):

Prediction:

Predicted Range:

Uncertainty:

Sample / Dataset:

Inclusion Criteria:

Exclusion Criteria:

Analysis Method:

Success Criterion:

Falsification Criterion:

Known Limitations:

Dependencies:

Model / Code Version:

Frozen Before Test:
```

After freezing, append results beneath the original record.

Do not rewrite the prediction.

---

# 55. Results Template

```text
Test Date:

Observed Result:

Measurement Uncertainty:

Predicted Result:

Baseline Result:

Competing Model Result:

Outcome:
- Supported
- Consistent
- Inconclusive
- In Tension
- Falsified Within Scope

Unexpected Observations:

Interpretation:

Alternative Explanations:

Replication Needed:

Revision Proposed:

Evidence Class After Test:
```

The pre-test and post-test sections should remain visibly distinct.

---

# 56. Failed Hypotheses Stay

A failed hypothesis should not disappear from the collection merely because it is inconvenient.

Preserve:

- original claim;
- original prediction;
- result;
- reason for failure;
- subsequent interpretation.

Then decide whether the next action is:

- reject;
- narrow;
- revise;
- replace;
- repeat with better measurement.

## Working Principle

> **Do not erase the footprints of learning.**

A framework containing only successful predictions cannot show how it responds to being wrong.

---

# 57. Revision After Failure

Revision is legitimate.

But revision changes the hypothesis.

Suppose:

`HYP-RTT-06 v1`

fails.

A revised:

`HYP-RTT-06 v2`

may be worth testing.

Preserve both.

Document:

- what changed;
- why;
- which result motivated the change;
- whether new parameters were introduced;
- whether the allowed regime narrowed.

Repeated revision can improve a framework.

Hidden revision can make one unfalsifiable.

---

# 58. When to Retire a Hypothesis

A hypothesis may be retired when:

- it has been convincingly falsified;
- its assumptions are invalid;
- a simpler explanation absorbs it;
- the question has been reformulated substantially;
- the proposed measurement cannot distinguish the claim;
- advancing technology or evidence makes the formulation obsolete.

Retirement does not erase history.

The record can remain useful as provenance.

---

# 59. Student Use

Students can use this registry without taking on an entire Big Question.

Choose one small claim.

Then ask:

1. What exactly does it predict?
2. What would I measure?
3. What else could produce the same result?
4. What would happen by chance?
5. What result would count against it?
6. Can I state that before looking at the answer?
7. Can someone else repeat the test?

That is enough to begin.

A modest clean test is more useful than an enormous unfalsifiable claim.

---

# 60. Candidate Student Investigations

## Convert a Claim

Find a statement elsewhere in the Big Questions collection.

Turn it into:

**If H, under C, then O.**

Then determine whether O can actually be measured.

---

## Build a Null Model

Choose an interesting pattern.

Construct the simplest reasonable model in which the proposed mechanism is absent.

Compare the result.

---

## Freeze a Prediction

Choose a dataset with a portion you have not inspected.

Develop the hypothesis on one portion.

Write the prediction.

Then examine the held-back evidence.

---

## Find the Boundary

Take a model known to work somewhere.

Change one condition systematically until it stops working.

Record the operating regime.

---

## Compare Representations

Take one problem and analyze it using:

- a conventional representation;
- an RTT representation.

Choose the comparison metric first.

Then determine which helps more.

---

## Break the Triad

Take an apparently triadic relationship.

Test two, three, four, and an unconstrained alternative.

Do not tell the model how many parts it is supposed to discover.

---

## Replicate

Choose an existing promising result.

Repeat it using independent data or implementation.

Replication may be less glamorous than discovery.

It can be more informative.

---

# 61. What Would Count as Progress?

Progress may mean:

- converting an ambiguous idea into a measurable claim;
- discovering that a hypothesis cannot yet be tested;
- identifying a better null model;
- eliminating a competing explanation;
- tightening a prediction range;
- finding a failure boundary;
- reproducing a result;
- failing to reproduce a result;
- proving a structural relationship mathematically;
- finding a counterexample;
- showing that RTT adds measurable analytical value;
- showing that RTT adds no measurable value in a particular application;
- successfully predicting an unseen quantity;
- falsifying a preferred idea cleanly.

The purpose of this registry is not to accumulate successful-looking hypotheses.

It is to make learning irreversible.

Once a claim has faced evidence, preserve what happened.

---

# 62. From Hypotheses to Resilience Review

A hypothesis that survives its first test is not finished.

It should now face harder questions.

Could the apparent success depend upon:

- hidden assumptions?
- special parameter choices?
- one convenient scale?
- ambiguous terminology?
- a paradox?
- an untested boundary?
- circular reasoning?
- an overlooked counterexample?

Those questions belong next in:

`12_Paradox_Resilience_Review.md`

A successful first test earns another test.

It does not earn immunity.

---

# 63. Open Research Posture

The Big Questions began with curiosity.

This file introduces risk.

A real hypothesis risks losing.

That is what gives success meaning.

Do not protect an elegant equation from data.

Do not protect RTT because we built it.

Do not reject RTT merely because it is unconventional.

Do not privilege the conventional explanation merely because it is conventional.

Build the strongest reasonable alternatives.

Define the variables.

Choose the baseline.

Freeze the prediction.

Preserve the uncertainty.

Run the test.

Keep the result.

If RTT wins, learn why.

If the baseline wins, learn why.

If neither works, improve the question.

If the experiment cannot distinguish them, design a better experiment.

And when a beautiful idea fails cleanly:

keep it.

That failure marks the exact place where the map became better than it was before.

---

## Related Big Questions Files

- `00_Method_and_Evidence_Standard.md`
- `01_Master_Question_Index.md`
- `07_Mathematics_Information_and_Complexity.md`
- `10_RTT_Native_Questions.md`
- `12_Paradox_Resilience_Review.md`
- `13_Open_Problems_and_Falsifiers.md`

---

## Historical Source

The original Big Questions capture remains preserved at:

`archive/Big_Questions_Original_Capture.md`

It records questions and interpretations from an earlier stage of RTT development.

This hypothesis registry should preserve the same principle of lineage:

what we proposed,

what we predicted,

what happened,

and what we changed afterward.

---

**TriadicFrameworks Canon · Science · Big Questions · Testable Hypotheses**
