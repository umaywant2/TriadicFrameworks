<img width="1024" height="682" alt="openloop_Observe_exercises_01_baseline_and_drift_" src="https://github.com/user-attachments/assets/a9339c1b-619f-47a3-89ab-2fcb13476098" />

# Exercise 01: Baseline and Drift
## Learning to Observe Change Before Classifying It

**Suite:** TriadicFrameworks · OpenLoop  
**Module:** Observe  
**Module ID:** `openloop-observe`  
**Exercise:** 01 · Baseline and Drift  
**Version:** 0.1.0  
**Status:** Educational Exercise  
**Author:** Nawder Loswin  
**Operating Level:** AA  
**AACCC Emphasis:** Awareness + Alignment  
**Data:** Synthetic  
**Difficulty:** Introductory  
**Estimated Time:** 30–45 minutes  

---

## 1. Purpose

Systems frequently evaluate behavior against predefined rules.

A rule may identify when an account exceeds a posting threshold, violates a constraint, or matches a previously established signature.

However, satisfying a rule does not necessarily mean that behavior has remained unchanged.

This exercise introduces students to **baseline-relative observation**.

Rather than asking only whether an account violated a rule, students will investigate whether its observable behavior changed relative to its own history.

The exercise applies the first two AACCC dimensions:

1. **Awareness:** What changed?
2. **Alignment:** Does the observable function remain continuous?

The objective is not to identify wrongdoing.

The objective is to develop disciplined observation.

> A condition can change without violating a rule.
>
> A changed condition does not automatically indicate a problem.

---

## 2. Learning Objectives

By completing this exercise, students should be able to:

- Explain the purpose of a behavioral baseline.
- Distinguish historical observations from recent observations.
- Calculate basic behavioral measurements.
- Identify changes in posting cadence.
- Compare baseline-relative observation with static thresholds.
- Evaluate apparent functional continuity.
- Identify alternative explanations for behavioral change.
- Distinguish observation from inference.
- Produce a short AA observation record.

Students should also recognize that a baseline is a reference, not necessarily a definition of correct behavior.

---

## 3. Prerequisites

Before beginning, read:

*A potentially unsafe link has been removed*

Focus on:

- The fictional Account-X scenario.
- Historical and recent observation windows.
- Inter-post intervals.
- Static review rules.
- Functional continuity.

The statistical comparison and complete AACCC trace in the reference example are not required for this exercise.

### Required materials

- This exercise.
- A calculator or spreadsheet.
- A place to record observations.

Python is optional.

No real social-media accounts or personal information are required.

---

## 4. Scenario

You are examining a fictional account named `Account-X`.

The account regularly shares links to publicly available educational resources.

A platform applies the following review rule:

**Flag accounts exceeding 10 posts per day.**

Account-X has remained below this threshold.

However, an observer notices that its publishing schedule may have changed.

Your task is to determine:

1. What the historical behavior looked like.
2. What the recent behavior looks like.
3. Whether measurable drift occurred.
4. Whether the account's apparent function continued.
5. What the evidence does and does not establish.

You are not being asked to recommend enforcement.

---

## 5. Part A: Establish the Baseline

### Awareness Task 1

Examine the following historical activity.

The timestamps represent elapsed hours within a synthetic observation window.

### Historical observations

| Post | Elapsed Hour | Content Type |
|---|---:|---|
| B01 | 0 | Educational resource |
| B02 | 4 | Educational resource |
| B03 | 8 | Educational resource |
| B04 | 12 | Educational resource |
| B05 | 16 | Educational resource |
| B06 | 20 | Educational resource |
| B07 | 24 | Educational resource |
| B08 | 28 | Educational resource |
| B09 | 32 | Educational resource |

**Observation window:** 32 hours

### Student tasks

**Task A1: Count observations**

Determine:

- Total number of posts.
- Number of intervals between posts.
- Total elapsed time.

**Task A2: Calculate intervals**

Subtract each timestamp from the next timestamp.

Record the resulting inter-post intervals.

**Task A3: Establish typical cadence**

Calculate:

- Minimum interval.
- Maximum interval.
- Mean interval.
- Median interval.

**Task A4: Describe the baseline**

Write two or three sentences describing the account's historical publishing behavior.

Avoid interpreting the account's motivation.

### Baseline worksheet

| Measurement | Student Result |
|---|---|
| Total posts | |
| Total intervals | |
| Observation duration | |
| Minimum interval | |
| Maximum interval | |
| Mean interval | |
| Median interval | |
| Primary observable function | |

### Reflection

Why might a historical baseline provide information that a global posting threshold cannot?

---

## 6. Part B: Observe Recent Behavior

### Awareness Task 2

The account is observed during a second synthetic 32-hour window.

### Recent observations

| Post | Elapsed Hour | Content Type |
|---|---:|---|
| R01 | 0 | Educational resource |
| R02 | 8 | Educational resource |
| R03 | 16 | Educational resource |
| R04 | 24 | Educational resource |
| R05 | 32 | Educational resource |

### Student tasks

**Task B1: Count recent activity**

Determine:

- Total posts.
- Number of intervals.
- Observation duration.

**Task B2: Calculate recent intervals**

Construct the inter-post interval sequence.

**Task B3: Measure recent cadence**

Calculate:

- Minimum interval.
- Maximum interval.
- Mean interval.
- Median interval.

### Recent observation worksheet

| Measurement | Student Result |
|---|---|
| Total posts | |
| Total intervals | |
| Observation duration | |
| Minimum interval | |
| Maximum interval | |
| Mean interval | |
| Median interval | |
| Primary observable function | |

### Reflection

What differences can you identify without using statistical hypothesis tests?

---

## 7. Part C: Measure Behavioral Drift

### Awareness Task 3

Compare the baseline and recent observations.

Complete the following table.

| Measurement | Baseline | Recent | Change |
|---|---|---|---|
| Total posts | | | |
| Mean interval | | | |
| Median interval | | | |
| Minimum interval | | | |
| Maximum interval | | | |
| Observable function | | | |

### Calculate relative change

Use the following expression:

**Relative change (%) = ((Recent − Baseline) / Baseline) × 100**

Apply this calculation to the median inter-post interval.

Record:

- Baseline median.
- Recent median.
- Absolute difference.
- Percentage change.

If the baseline value is zero, the percentage change is undefined. Report the absolute difference instead.

### Interpretation questions

1. Did the account post more frequently or less frequently?
2. Did its typical interval increase or decrease?
3. Was the change measurable?
4. Did the account exceed the static review threshold?
5. Can both of the following statements be true?

   - The account satisfied the existing rule.
   - The account's observable behavior changed.

Explain your answer.

### Important distinction

A measured difference is not automatically evidence of harmful behavior.

At this stage, students should describe the change without assigning intent.

---

## 8. Part D: Compare Static Rules and Observation

The platform uses the rule:

**Flag if posts per day exceed 10.**

For this exercise, evaluate the rule using complete, non-overlapping 24-hour periods within the supplied data. The final eight hours form an incomplete period and should not be treated as a full day.

### Student tasks

**Task D1**

Determine whether Account-X exceeds the rule during either observation window.

**Task D2**

Explain what the static rule detects.

**Task D3**

Explain what the baseline comparison detects.

**Task D4**

Complete the following comparison.

| Review Approach | Question Answered | Student Finding |
|---|---|---|
| Static threshold | Was the posting limit exceeded? | |
| Baseline comparison | Did posting behavior change? | |
| Functional comparison | Did the apparent purpose continue? | |

### Reflection

Does a static rule become incorrect simply because it does not detect behavioral drift?

Explain the difference between a rule functioning as designed and a system possessing sufficient observational coverage.

---

## 9. Part E: Evaluate Functional Alignment

### Alignment Task 1

Posting cadence is a surface characteristic.

An account's observable function describes what its activity appears to accomplish.

For this scenario, the supplied content classifications indicate that Account-X continues sharing educational resources.

### Functional comparison

| Feature | Historical Behavior | Recent Behavior |
|---|---|---|
| Primary activity | Resource sharing | Resource sharing |
| Content category | Educational | Educational |
| Posting cadence | Baseline pattern | Recent pattern |
| Public resource links | Present | Present |

### Student tasks

**Task E1**

Identify the feature that changed.

**Task E2**

Identify the features that appear continuous.

**Task E3**

Write one sentence describing the relationship between surface drift and functional continuity.

**Task E4**

Explain why functional continuity does not establish deliberate evasion.

### Alignment questions

- Does the recent activity still appear to serve the previous function?
- What evidence supports that interpretation?
- What additional evidence would strengthen it?
- What observation might contradict it?

### Important limitation

The supplied content categories are simplified descriptions.

They do not establish that every post has an identical purpose.

A real functional comparison would require sufficient content evidence and attention to alternative explanations.

---

## 10. Part F: Consider Alternative Explanations

### Alignment Task 2

You have established that posting cadence changed.

Now consider why.

Possible explanations include:

1. A revised publishing schedule.
2. Reduced time available for posting.
3. Changes in content-production capacity.
4. Platform scheduling changes.
5. Ordinary behavioral evolution.
6. Deliberate adaptation.

### Student tasks

Choose three possible explanations.

For each, identify:

- Why it could explain the observations.
- What additional evidence would be needed.
- Whether the supplied data supports selecting it over the alternatives.

### Explanation worksheet

| Possible Explanation | Supporting Observation | Missing Evidence |
|---|---|---|
| Explanation 1 | | |
| Explanation 2 | | |
| Explanation 3 | | |

### Critical-thinking question

Can two different explanations produce the same observable posting pattern?

If so, what does that tell us about the limits of behavioral observation?

---

## 11. Part G: Produce an AA Observation Record

Students will now combine Awareness and Alignment into one concise record.

### Record template

**Observation ID:** EX01-ACCOUNT-X-001

**Subject:** Account-X

**Operating Level:** AA

**Data Source:** Synthetic observations

#### Awareness

- Baseline observation window:
- Recent observation window:
- Historical median interval:
- Recent median interval:
- Absolute interval change:
- Relative interval change:
- Static threshold result:

**Awareness statement:**

Describe the measured behavioral change in one or two sentences.

#### Alignment

- Historical observable function:
- Recent apparent function:
- Evidence of continuity:
- Alternative explanations:
- Evidence still needed:

**Alignment statement:**

Describe whether the observable function appears continuous and identify the limits of that interpretation.

### Final observation statement

Write a short paragraph combining the two dimensions.

Your statement should:

1. Identify the observed change.
2. Include the relevant measurements.
3. Describe apparent functional continuity.
4. Acknowledge uncertainty.
5. Avoid unsupported intent attribution.

### Example structure

> Account-X demonstrates a measurable change in [observed feature] relative to its historical baseline.
>
> The baseline measurement was [value], while the recent measurement was [value].
>
> The supplied observations suggest [functional interpretation].
>
> However, the available evidence does not establish [unsupported conclusion].

Students should replace the bracketed prompts with their own findings.

---

## 12. Part H: Challenge Your Observation

A good observer must consider what could make an interpretation unreliable.

### Student questions

**Question 1: Baseline quality**

What if the historical observation window was unusually active?

**Question 2: Missing observations**

What if several posts were absent from the dataset?

**Question 3: Temporary changes**

What if the account returns to its original cadence?

**Question 4: Functional uncertainty**

What if the recent educational links serve a substantially different purpose?

**Question 5: Observer bias**

What happens if the observer begins with the assumption that the account is attempting to evade review?

### Required response

Choose two questions.

For each:

- Explain how the condition could affect your conclusion.
- Identify what additional evidence would help.
- State whether you would preserve, revise, or withdraw your interpretation.

### Foundational principle

> Observation should remain open to correction.
>
> A baseline is a reference, not a verdict.

---

## 13. Student Deliverables

Submit the following:

### Deliverable 1: Baseline Worksheet

A completed historical measurement table.

### Deliverable 2: Recent Observation Worksheet

A completed recent measurement table.

### Deliverable 3: Drift Comparison

A comparison showing the measured changes.

### Deliverable 4: Static Rule Comparison

A short explanation of the difference between threshold compliance and baseline-relative drift.

### Deliverable 5: AA Observation Record

A concise Awareness and Alignment trace.

### Deliverable 6: Evidence Challenge

Two explanations of how additional evidence could alter the interpretation.

### Submission format

Students may submit:

- A Markdown document.
- A spreadsheet with a short written explanation.
- A notebook containing calculations and observations.

All calculations must be reproducible from the supplied synthetic data.

---

## 14. Evaluation Rubric

| Criterion | Points |
|---|---:|
| Correct baseline measurements | 20 |
| Correct recent measurements | 15 |
| Accurate drift calculations | 20 |
| Static-rule distinction | 10 |
| Functional alignment reasoning | 15 |
| Alternative explanations | 10 |
| Clear AA observation record | 10 |
| **Total** | **100** |

### Evaluation principles

High-quality submissions should demonstrate:

- Accurate calculations.
- Clear separation of observation and inference.
- Appropriate treatment of uncertainty.
- Recognition of functional continuity without assuming intent.
- Willingness to revise conclusions when evidence changes.

Students should not receive additional credit for labeling an account suspicious.

The purpose is disciplined observation, not aggressive classification.

---

## 15. Instructor Reference

This section provides the expected numerical results.

Students should complete the exercise before consulting it.

### Historical baseline

| Measurement | Expected Result |
|---|---:|
| Posts | 9 |
| Intervals | 8 |
| Observation duration | 32 hours |
| Minimum interval | 4 hours |
| Maximum interval | 4 hours |
| Mean interval | 4 hours |
| Median interval | 4 hours |

### Recent observations

| Measurement | Expected Result |
|---|---:|
| Posts | 5 |
| Intervals | 4 |
| Observation duration | 32 hours |
| Minimum interval | 8 hours |
| Maximum interval | 8 hours |
| Mean interval | 8 hours |
| Median interval | 8 hours |

### Drift results

| Measurement | Expected Result |
|---|---:|
| Absolute median change | +4 hours |
| Relative median change | +100% |
| Change in post count | −4 posts |
| Static threshold exceeded | No |
| Observable cadence drift | Yes |
| Apparent functional continuity | Provisionally supported |
| Deliberate evasion established | No |

### Expected interpretation

The account's median inter-post interval doubled.

The account continued sharing educational resources according to the supplied synthetic classifications.

The static posting threshold was not exceeded.

The evidence supports a change in observable cadence.

It does not establish why the change occurred.

### Appropriate AA conclusion

> Account-X demonstrates measurable cadence drift relative to its historical baseline.
>
> Its median posting interval increased from four hours to eight hours, representing a 100% increase.
>
> The supplied content classifications suggest that its resource-sharing function continued.
>
> The evidence establishes behavioral change but does not establish deliberate evasion, harmful intent, or a policy violation.

This is an AA observation.

It is not a risk classification or enforcement recommendation.

---

## 16. OpenLoop Integration

This exercise belongs to the Observe module within the OpenLoop Suite.

Its scope is intentionally limited to Awareness and Alignment.

| Component | Exercise Relationship |
|---|---|
| Observe | Baseline construction and drift observation |
| OpenIAM | Identity context, not exercised |
| OpenGeo | Additional grounding, not exercised |
| OpenLLM | Optional interpretation support, not required |
| OpenRisk | Downstream risk evaluation, not exercised |
| OpenGPU | Computational scaling, not required |
| OpenData | Future evidence-lineage integration |

The student worksheet is a local educational record.

It does not claim to invoke live OpenLoop services or persist records in OpenData.

No new canonical operators are introduced.

---

## 17. Connection to Exercise 02

Exercise 01 establishes the foundational observation process.

Students now understand how to:

- Establish a baseline.
- Measure recent behavior.
- Calculate simple drift.
- Evaluate apparent functional continuity.
- Identify uncertainty.
- Produce an AA observation.

Exercise 02 will introduce statistical detection methods.

Students will investigate whether observed differences are distinguishable from ordinary variation under appropriate statistical assumptions.

The next exercise expands the observational depth toward AACC:

**Awareness → Alignment → Coherence → Clarity**

Students will learn that statistical significance and operational importance are different questions.

---

## 18. Framework Context

This exercise applies the proposed AACCC framework within the TriadicFrameworks OpenLoop Suite.

**Declared context:**

`rtt=1 | coherence=declared | drift=bounded | paradox=structural`

The RTT relationship is conceptual.

The calculations demonstrate behavioral comparison, not empirical validation of Resonance-Time Theory.

### References

- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*
- [Resonance-Time Theory](https://www.triadicframeworks.org/_ideas/Resonance-Time_Theory.html)
- [TriadicFrameworks Spine](https://www.triadicframeworks.org/spine/)

---

## 19. Closing Principle

The account satisfied the static rule.

Its observable behavior nevertheless changed.

The student measured that change.

The student examined whether the apparent function continued.

Neither observation required an accusation.

That is the purpose of Awareness and Alignment.

> **Awareness identifies the change.**
>
> **Alignment examines what remains continuous.**
>
> **Neither requires assuming why the change occurred.**

Before a system can evaluate what action is justified, it must first understand what its observations actually establish.

**Observe first. Measure carefully. Interpret responsibly.**

---

*TriadicFrameworks · OpenLoop Suite · Observe*  
*Exercise 01: Baseline and Drift · v0.1.0*  
*Author: Nawder Loswin*  
*Status: Educational Exercise*
