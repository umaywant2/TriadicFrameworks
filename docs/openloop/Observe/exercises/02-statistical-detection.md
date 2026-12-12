<img width="1024" height="682" alt="openloop_Observe_exercises_02_statistical_detection_" src="https://github.com/user-attachments/assets/0029065a-8ae9-4b59-93f8-ef0dbb24acc4" />

# Exercise 02: Statistical Detection
## Measuring Behavioral Drift, Testing Evidence, and Establishing Clarity

**Suite:** TriadicFrameworks · OpenLoop  
**Module:** Observe  
**Module ID:** `openloop-observe`  
**Exercise:** 02 · Statistical Detection  
**Version:** 0.1.0  
**Status:** Educational Exercise  
**Author:** Nawder Loswin  
**Operating Level:** AACC  
**AACCC Emphasis:** Awareness + Alignment + Coherence + Clarity  
**Data:** Synthetic  
**Difficulty:** Intermediate  
**Estimated Time:** 60–90 minutes  

---

## 1. Purpose

Exercise 01 demonstrated that an account can remain within a static rule while exhibiting measurable behavioral drift.

Students established historical baselines, calculated changes, and evaluated apparent functional continuity.

However, a measured difference raises another question:

**How much confidence should an observer place in the difference?**

Real systems contain natural variation.

Posting intervals fluctuate. Engagement changes. Activity follows daily and weekly rhythms.

A difference between two observation windows may reflect:

- Ordinary variation.
- A temporary disruption.
- A sustained behavioral shift.
- Measurement error.
- Changes in the operating environment.
- A combination of several conditions.

This exercise introduces statistical methods that help students evaluate observed differences.

The objective is not to automate judgment.

The objective is to strengthen the evidence supporting an observation.

> Statistical analysis can strengthen an observation.
>
> It cannot independently establish why the observed condition occurred.

---

## 2. Learning Objectives

By completing this exercise, students should be able to:

1. Distinguish descriptive drift from statistical evidence.
2. Explain the purpose of hypothesis testing.
3. Select statistical methods according to data structure.
4. Apply the Kolmogorov–Smirnov test.
5. Apply the Mann–Whitney U test.
6. Apply the Wilcoxon signed-rank test.
7. Understand the sign test.
8. Estimate uncertainty using paired bootstrap resampling.
9. Understand paired permutation testing.
10. Interpret statistical significance and effect magnitude separately.
11. Recognize statistical assumptions and limitations.
12. Produce an inspectable AACC observation record.

The central learning objective is:

**Use statistics to evaluate evidence without confusing evidence with interpretation.**

---

## 3. Prerequisites

Complete:

[Exercise 01: Baseline and Drift](01-baseline-and-drift.md)

Review:

*A potentially unsafe link has been removed*

Students should understand:

- Historical baselines.
- Recent observation windows.
- Inter-post intervals.
- Median and mean calculations.
- Relative behavioral drift.
- Apparent functional continuity.
- The distinction between observation and intent attribution.

### Required materials

- Python 3.
- NumPy.
- SciPy.
- A notebook or Python execution environment.
- A place to record findings.

A spreadsheet may be used for descriptive calculations.

The Python examples are educational and do not connect to live platform services.

---

## 4. AACCC Operating Context

Exercise 01 operated at AA:

**Awareness → Alignment**

Exercise 02 expands the observation process to AACC:

**Awareness → Alignment → Coherence → Clarity**

### Awareness

Identify measurable differences between observation windows.

### Alignment

Determine whether the observable function appears continuous.

### Coherence

Evaluate whether measurements, statistical methods, and interpretations remain mutually consistent.

### Clarity

Produce a reproducible record of the methods, results, assumptions, and uncertainty.

### Continuity

Continuity remains outside the required operating level for this exercise.

Students will preserve their findings for Exercise 03, where full AACCC review will be introduced.

---

## 5. Scenario: Account-X Revisited

Account-X is a fictional account that publishes links to educational resources.

In Exercise 01, its median posting interval increased from four hours to eight hours.

The original example used perfectly regular intervals to make the change easy to recognize.

Real activity is less predictable.

For this exercise, the account's observations contain variation.

The supplied values represent synthetic inter-post intervals measured in hours.

### Baseline observations

| Observation | Interval |
|---|---:|
| B01 | 3.5 |
| B02 | 4.2 |
| B03 | 3.8 |
| B04 | 4.5 |
| B05 | 4.0 |
| B06 | 3.7 |
| B07 | 4.3 |
| B08 | 4.1 |
| B09 | 3.9 |
| B10 | 4.4 |
| B11 | 3.6 |
| B12 | 4.0 |

### Recent observations

| Observation | Interval |
|---|---:|
| R01 | 6.5 |
| R02 | 7.2 |
| R03 | 8.1 |
| R04 | 7.8 |
| R05 | 8.5 |
| R06 | 6.9 |
| R07 | 7.5 |
| R08 | 8.3 |
| R09 | 7.1 |
| R10 | 8.0 |
| R11 | 7.6 |
| R12 | 8.2 |

These are synthetic measurements.

The two collections are not matched observations.

They represent separate observation windows.

For the initial statistical demonstration, students will treat them as independent samples.

That assumption will be examined later.

---

## 6. Part A: Descriptive Statistical Analysis

### Awareness Task 1

Before conducting hypothesis tests, describe the data.

Calculate:

- Sample size.
- Mean.
- Median.
- Minimum.
- Maximum.
- Standard deviation.
- Absolute median difference.
- Relative median difference.

### Python example

```python
import numpy as np

baseline = np.array([
    3.5, 4.2, 3.8, 4.5,
    4.0, 3.7, 4.3, 4.1,
    3.9, 4.4, 3.6, 4.0
])

recent = np.array([
    6.5, 7.2, 8.1, 7.8,
    8.5, 6.9, 7.5, 8.3,
    7.1, 8.0, 7.6, 8.2
])

def summarize(values):
    return {
        "count": len(values),
        "mean": np.mean(values),
        "median": np.median(values),
        "minimum": np.min(values),
        "maximum": np.max(values),
        "std": np.std(values, ddof=1)
    }

print("Baseline:", summarize(baseline))
print("Recent:", summarize(recent))

median_change = (
    np.median(recent) - np.median(baseline)
)

relative_change = (
    median_change / np.median(baseline)
) * 100

print("Median change:", median_change)
print("Relative change:", relative_change)
```

### Student worksheet

| Measurement | Baseline | Recent |
|---|---|---|
| Sample size | | |
| Mean | | |
| Median | | |
| Minimum | | |
| Maximum | | |
| Standard deviation | | |

### Questions

1. Which window has the longer typical interval?
2. Do the observed ranges overlap?
3. Does the median describe the change adequately?
4. Could the difference be detected without a hypothesis test?
5. What additional information might statistical testing provide?

### Interpretation principle

A large descriptive difference does not automatically establish a statistically reliable population-level difference.

Statistical inference requires assumptions about how observations were generated.

---

## 7. Part B: Kolmogorov–Smirnov Test

### Awareness Task 2

The two-sample Kolmogorov–Smirnov test compares empirical distributions.

Its statistic measures the maximum absolute difference between their cumulative distribution functions.

The test can detect differences involving:

- Location.
- Distributional shape.
- Spread.
- Other differences in the cumulative distributions.

### Hypotheses

**Null hypothesis:**

The two independent samples originate from the same continuous distribution.

**Alternative hypothesis:**

The underlying distributions differ.

### Python example

```python
from scipy.stats import ks_2samp

ks_result = ks_2samp(
    baseline,
    recent,
    alternative="two-sided"
)

print("KS statistic:", ks_result.statistic)
print("p-value:", ks_result.pvalue)
```

### Student tasks

1. Execute the test.
2. Record the KS statistic.
3. Record the p-value.
4. Explain what the statistic measures.
5. Determine whether the result falls below an illustrative significance threshold of 0.05.
6. Explain why the result does not establish deliberate adaptation.

### Interpretation worksheet

| Field | Student Result |
|---|---|
| Statistical method | Kolmogorov–Smirnov |
| Null hypothesis | |
| KS statistic | |
| p-value | |
| Illustrative alpha | 0.05 |
| Statistical interpretation | |
| Important limitation | |

### Important limitation

The classical two-sample KS test assumes independent observations from continuous distributions.

Posting intervals can exhibit temporal dependence.

Therefore, students must distinguish the numerical test result from the strength of the real-world inference.

---

## 8. Part C: Mann–Whitney U Test

### Awareness Task 3

The Mann–Whitney U test evaluates relative ordering between two independent samples.

It is useful when the research question concerns whether observations in one group tend to be larger or smaller than observations in another.

Unlike the KS test, it focuses on rank ordering rather than the maximum distance between cumulative distributions.

### Hypotheses

For the two-sided test:

**Null hypothesis:**

The underlying distributions are equal.

**Alternative hypothesis:**

The distributions differ in their relative ordering.

Under additional assumptions about distributional shape, results may be interpreted as evidence of a location shift.

### Python example

```python
from scipy.stats import mannwhitneyu

mw_result = mannwhitneyu(
    recent,
    baseline,
    alternative="two-sided"
)

print("U statistic:", mw_result.statistic)
print("p-value:", mw_result.pvalue)
```

### Student tasks

1. Run the test.
2. Record the U statistic.
3. Record the p-value.
4. Compare the result with the KS test.
5. Explain what each test emphasizes.

### Effect magnitude

A useful companion is the common-language effect estimate.

For the sample ordering used above:

```python
n_recent = len(recent)
n_baseline = len(baseline)

common_language_effect = (
    mw_result.statistic /
    (n_recent * n_baseline)
)

print(
    "Common-language effect:",
    common_language_effect
)
```

This estimates the proportion of recent-versus-baseline comparisons in which the recent observation is larger, counting ties as one-half.

It describes the observed ordering rather than proving a cause.

### Comparison worksheet

| Question | KS | Mann–Whitney |
|---|---|---|
| What does the statistic measure? | | |
| What assumptions are relevant? | | |
| What difference is emphasized? | | |
| What does the result establish? | | |
| What remains unknown? | | |

---

## 9. Part D: Paired Observations

### Coherence Task 1

The previous tests treated observations as independent samples.

Some behavioral comparisons have a different structure.

For example:

- Monday activity compared with Monday activity.
- Tuesday activity compared with Tuesday activity.
- Matching hourly observation slots.
- Corresponding content categories.

When observations are meaningfully matched, paired statistical methods may be appropriate.

### Synthetic paired dataset

The following values represent posting counts in eight matched observation slots.

Each row is an explicitly defined pair.

| Pair | Baseline | Recent |
|---|---:|---:|
| 1 | 12 | 8 |
| 2 | 10 | 7 |
| 3 | 14 | 9 |
| 4 | 11 | 8 |
| 5 | 13 | 10 |
| 6 | 9 | 7 |
| 7 | 15 | 11 |
| 8 | 12 | 9 |

The data are synthetic and separate from the earlier interval dataset.

The pairing is defined for educational purposes.

### Student tasks

1. Calculate the difference for every pair.
2. Identify positive, negative, and zero differences.
3. Calculate the mean paired difference.
4. Calculate the median paired difference.
5. Explain why these observations should not automatically be analyzed as unrelated samples.

### Paired difference convention

Throughout this exercise:

**Difference = Recent − Baseline**

Negative differences indicate reduced activity.

---

## 10. Part E: Wilcoxon Signed-Rank Test

### Coherence Task 2

The Wilcoxon signed-rank test evaluates paired differences.

It uses both the direction and relative magnitude of nonzero differences.

Its conventional interpretation requires suitable assumptions about the distribution of paired differences, including symmetry for a median-shift interpretation.

### Python example

```python
from scipy.stats import wilcoxon

paired_baseline = np.array([
    12, 10, 14, 11, 13, 9, 15, 12
])

paired_recent = np.array([
    8, 7, 9, 8, 10, 7, 11, 9
])

w_result = wilcoxon(
    paired_recent,
    paired_baseline,
    alternative="two-sided"
)

print("Wilcoxon statistic:", w_result.statistic)
print("p-value:", w_result.pvalue)
```

### Student tasks

1. Execute the test.
2. Record the statistic and p-value.
3. Explain the role of pairing.
4. Identify the direction of the observed shift.
5. Explain why the test does not establish the reason for reduced posting.

### Reflection

Would the test remain appropriate if the baseline and recent observations were paired arbitrarily?

Explain why meaningful pairing matters.

---

## 11. Part F: Sign Test

### Coherence Task 3

The sign test evaluates the direction of paired differences.

Unlike Wilcoxon, it does not use their magnitudes.

It asks whether positive and negative differences occur with equal probability under the null hypothesis.

### Python example

```python
from scipy.stats import binomtest

differences = paired_recent - paired_baseline

nonzero = differences[differences != 0]

positive_count = np.sum(nonzero > 0)

sign_result = binomtest(
    positive_count,
    n=len(nonzero),
    p=0.5,
    alternative="two-sided"
)

print("Positive differences:", positive_count)
print("Nonzero pairs:", len(nonzero))
print("Sign-test p-value:", sign_result.pvalue)
```

### Student tasks

1. Count positive differences.
2. Count negative differences.
3. Identify zero differences.
4. Run the sign test.
5. Compare its interpretation with Wilcoxon.

### Discussion

Which method uses more information about the magnitude of change?

Why might a simpler test still be useful?

---

## 12. Part G: Paired Bootstrap Confidence Interval

### Clarity Task 1

A hypothesis test provides evidence about a specified null hypothesis.

It does not necessarily communicate the practical magnitude of a change.

Confidence intervals can help describe uncertainty in an estimated effect.

A paired bootstrap resamples the observed paired differences.

### Python example

```python
rng = np.random.default_rng(42)

differences = (
    paired_recent - paired_baseline
)

observed_mean = np.mean(differences)

bootstrap_means = []

for _ in range(10000):
    sample = rng.choice(
        differences,
        size=len(differences),
        replace=True
    )

    bootstrap_means.append(
        np.mean(sample)
    )

ci_low, ci_high = np.percentile(
    bootstrap_means,
    [2.5, 97.5]
)

print("Observed mean difference:", observed_mean)
print("95% bootstrap CI:", ci_low, ci_high)
```

### Student tasks

1. Run the bootstrap.
2. Record the observed mean difference.
3. Record the confidence interval.
4. Explain what the interval estimates.
5. Explain why a narrow interval is not proof of causal attribution.

### Important limitation

The percentile bootstrap is an introductory method.

Its coverage may be unreliable for small samples, extreme skewness, or dependent observations.

The eight-pair dataset is intentionally small.

The resulting interval illustrates the method rather than establishing production-grade uncertainty.

---

## 13. Part H: Paired Permutation Test

### Clarity Task 2

A paired sign-flip permutation test constructs a reference distribution by changing the signs of paired differences.

Under an appropriate exchangeability or symmetry assumption, this provides a way to evaluate the observed paired shift.

### Python example

```python
rng = np.random.default_rng(42)

differences = (
    paired_recent - paired_baseline
)

observed = abs(np.mean(differences))

n_permutations = 10000

extreme_count = 0

for _ in range(n_permutations):
    signs = rng.choice(
        [-1, 1],
        size=len(differences)
    )

    permuted = abs(
        np.mean(signs * differences)
    )

    if permuted >= observed:
        extreme_count += 1

p_value = (
    extreme_count + 1
) / (
    n_permutations + 1
)

print("Observed absolute mean:", observed)
print("Permutation p-value:", p_value)
```

### Student tasks

1. Run the permutation test.
2. Record the estimated p-value.
3. Compare it with the Wilcoxon result.
4. Explain why random sign changes construct a reference distribution.
5. Identify the assumptions required for the procedure.

### Important distinction

Bootstrap confidence intervals and permutation tests answer different questions.

The bootstrap example estimates uncertainty around an effect.

The permutation example evaluates evidence against a specified null hypothesis.

Students should not assume the methods are interchangeable.

---

## 14. Part I: Statistical Method Selection

### Coherence Task 4

Complete the following table.

| Method | Independent or Paired? | Main Question |
|---|---|---|
| Kolmogorov–Smirnov | Independent | |
| Mann–Whitney U | Independent | |
| Wilcoxon signed-rank | Paired | |
| Sign test | Paired | |
| Paired bootstrap | Paired | |
| Paired permutation | Paired | |

### Selection scenarios

**Scenario A**

Two independent observation windows contain posting intervals with potentially different distributional shapes.

Which method would you select?

**Scenario B**

Recent engagement values appear consistently larger than historical values, and the samples are independent.

Which method would you select?

**Scenario C**

Posting counts are matched by corresponding observation slots.

Which method would you select?

**Scenario D**

You want an uncertainty interval for the average change in paired posting counts.

Which method would you select?

**Scenario E**

You only trust the direction of each paired difference, not its magnitude.

Which method would you select?

### Required explanation

For each scenario, identify:

- The proposed method.
- The measurement being evaluated.
- The required assumptions.
- The expected output.
- One limitation.

---

## 15. Part J: Statistical Coherence

### Coherence Task 5

Statistical results must be evaluated together with their assumptions.

A small p-value is not automatically a coherent interpretation.

Consider the following conditions.

### Condition 1: Temporal dependence

Posting intervals are derived from sequential account activity.

Adjacent intervals may be related.

### Condition 2: Baseline selection

The historical window may not represent typical activity.

### Condition 3: Repeated testing

A monitoring system may evaluate many metrics and observation windows.

Repeated testing increases the opportunity for false-positive findings unless the analysis accounts for multiplicity.

### Condition 4: Small samples

A small dataset may produce unstable estimates.

### Condition 5: External influences

Platform changes, holidays, outages, or scheduling changes may affect activity.

### Student tasks

For each condition:

1. Describe the potential statistical problem.
2. Explain how it could affect interpretation.
3. Propose a reasonable validation step.

### Additional challenge

Suppose a monitoring system tests 100 independent null hypotheses using an unadjusted significance threshold of 0.05.

Under the simplified assumption that every null hypothesis is true and each test has a 5% false-positive probability, the expected number of false positives is five.

Explain why this matters when monitoring large numbers of accounts or metrics.

### Coherence principle

> Statistical coherence requires agreement between the question, data structure, method, assumptions, and interpretation.

---

## 16. Part K: Produce an AACC Observation Record

Students will now produce an inspectable record using four AACCC dimensions.

### Observation identity

**Observation ID:** EX02-ACCOUNT-X-001

**Subject:** Account-X

**Operating Level:** AACC

**Data Source:** Synthetic observations

**Analysis Environment:** Python + NumPy + SciPy

### Awareness

Record:

- Baseline interval distribution.
- Recent interval distribution.
- Descriptive statistics.
- Observed cadence drift.

**Awareness statement:**

What changed?

### Alignment

Record:

- Historical observable function.
- Recent apparent function.
- Evidence of continuity.
- Alternative explanations.
- Missing functional evidence.

**Alignment statement:**

What appears continuous, and what remains uncertain?

### Coherence

Record:

- Statistical methods selected.
- Independent versus paired data structure.
- Assumptions.
- Agreement or disagreement between methods.
- Potential confounding conditions.
- Limitations.

**Coherence statement:**

Are the statistical methods and resulting interpretations consistent with the supplied evidence?

### Clarity

Record:

- Statistical test names.
- Test statistics.
- p-values.
- Effect estimates.
- Confidence intervals where applicable.
- Sample sizes.
- Significance threshold.
- Reproducibility details.
- Interpretation boundaries.

**Clarity statement:**

What can another observer independently verify?

---

## 17. Detection Note Template

Students must produce one concise detection note.

### Required structure

**Observation:** EX02-ACCOUNT-X-001

**Observed condition:** Cadence drift

**Baseline:** Historical synthetic intervals

**Recent:** Recent synthetic intervals

**Methods:** KS and Mann–Whitney U

**Supporting paired demonstration:** Wilcoxon, sign test, bootstrap, and permutation

**Statistical evidence:** Student-calculated results

**Functional continuity:** Provisionally supported by the scenario's content classifications

**Uncertainty:** Statistical assumptions, baseline quality, and limited functional evidence

**Interpretation:** Evidence of measurable behavioral change

**Unsupported conclusions:** Deliberate evasion, malicious intent, or policy violation

### Final paragraph

Write a paragraph that:

1. Identifies the measured drift.
2. Reports relevant statistical evidence.
3. Describes the apparent functional continuity.
4. States the limitations.
5. Avoids unsupported causal claims.

The note must be understandable to someone who has not executed the Python code.

---

## 18. Part L: Challenge the Statistical Conclusion

A statistical result should remain open to revision.

### Challenge 1: Expanded baseline

A longer historical window reveals that eight-hour intervals were previously common.

Would this weaken the interpretation of unusual drift?

### Challenge 2: Missing timestamps

Several historical posts were not captured.

How could this affect the interval distribution?

### Challenge 3: Temporal dependence

Posting intervals follow a strong daily schedule.

Would ordinary independent-sample p-values necessarily provide reliable uncertainty estimates?

### Challenge 4: Functional change

A content review reveals that the recent posts no longer serve the same apparent function.

Would the cadence finding remain valid?

Would the functional-continuity interpretation remain valid?

### Challenge 5: Conflicting methods

One statistical method produces a small p-value while another does not.

Does this automatically mean one method is incorrect?

### Required response

Choose three challenges.

For each:

- Identify the affected conclusion.
- Explain the statistical or interpretive limitation.
- Describe additional evidence needed.
- State whether the original interpretation should be preserved, qualified, or revised.

---

## 19. Student Deliverables

Submit the following.

### Deliverable 1: Descriptive Analysis

Completed baseline and recent statistical summaries.

### Deliverable 2: Independent-Sample Tests

Results and interpretations for:

- Kolmogorov–Smirnov.
- Mann–Whitney U.

### Deliverable 3: Paired-Sample Analysis

Results and interpretations for:

- Wilcoxon signed-rank.
- Sign test.

### Deliverable 4: Resampling Analysis

- Paired bootstrap confidence interval.
- Paired permutation result.

### Deliverable 5: Method Selection

Completed method-selection table and scenario explanations.

### Deliverable 6: Statistical Coherence Review

Discussion of assumptions, uncertainty, and potential confounding conditions.

### Deliverable 7: AACC Observation Record

A complete Awareness, Alignment, Coherence, and Clarity trace.

### Deliverable 8: Evidence Challenge

Three examples demonstrating how additional evidence could alter the interpretation.

### Submission format

Students may submit:

- A Markdown report.
- A Jupyter notebook.
- Python code with a written interpretation.
- A spreadsheet supplemented by the required statistical results.

All reported numerical results must be reproducible.

---

## 20. Evaluation Rubric

| Criterion | Points |
|---|---:|
| Descriptive statistical analysis | 10 |
| KS implementation and interpretation | 10 |
| Mann–Whitney implementation and interpretation | 10 |
| Paired Wilcoxon and sign tests | 15 |
| Bootstrap and permutation analysis | 15 |
| Statistical method selection | 10 |
| Assumptions and coherence evaluation | 10 |
| AACC observation record | 15 |
| Evidence challenges | 5 |
| **Total** | **100** |

### Evaluation principles

High-quality submissions demonstrate:

- Correct statistical implementation.
- Appropriate method selection.
- Recognition of data assumptions.
- Clear separation of statistical significance and effect magnitude.
- Appropriate uncertainty reporting.
- Reproducible evidence.
- No unsupported intent attribution.

Students should not receive additional credit for producing more statistically significant results.

The objective is sound reasoning, not maximizing detection flags.

---

## 21. Instructor Reference

### Descriptive results

For the independent interval dataset:

| Measurement | Baseline | Recent |
|---|---:|---:|
| Sample size | 12 | 12 |
| Mean interval | 4.00 | 7.64 |
| Median interval | 4.00 | 7.70 |
| Minimum interval | 3.50 | 6.50 |
| Maximum interval | 4.50 | 8.50 |

The recent median interval is approximately 92.5% greater than the baseline median.

The two observed interval ranges do not overlap.

### Expected KS result

The two empirical distributions are completely separated.

**KS statistic: 1.000**

The exact p-value is small under the classical independent-sample model.

Students should calculate and report the value returned by their installed SciPy version.

### Expected Mann–Whitney result

All recent observations exceed all baseline observations.

With recent observations supplied as the first sample:

**U statistic: 144**

The corresponding common-language effect estimate is:

**1.000**

This describes complete observed ordering.

It does not establish why the difference occurred.

### Expected paired analysis

For the eight matched posting-count observations:

- Every paired difference is negative.
- The mean paired difference is −3.375 posts.
- The median paired difference is −3 posts.
- The sign test identifies zero positive differences among eight nonzero pairs.

For the two-sided sign test:

**p = 0.0078125**

For the two-sided Wilcoxon signed-rank test, the statistic is zero, with p-value calculation depending on the selected method and tie handling.

### Bootstrap interpretation

The bootstrap confidence interval should describe uncertainty around the estimated mean paired difference.

Results are reproducible when the supplied random seed and implementation are preserved.

### Permutation interpretation

The sign-flip permutation test evaluates the paired shift under its exchangeability assumptions.

Monte Carlo estimates may vary slightly across implementations or random seeds.

### Expected AACC conclusion

The synthetic evidence demonstrates a substantial change in posting cadence.

The independent-sample tests identify a strong difference between the supplied interval distributions under their assumed sampling model.

The paired demonstration separately illustrates a reduction in matched posting counts.

These are distinct synthetic datasets and must not be presented as independent confirmation of one empirical event.

The scenario's content classifications provisionally support functional continuity.

The statistical evidence does not establish intent, causation, or a policy violation.

---

## 22. OpenLoop Integration

Exercise 02 operates within the Observe module.

| Component | Exercise Relationship |
|---|---|
| Observe | Statistical behavioral comparison |
| OpenIAM | Identity context, not exercised |
| OpenGeo | Optional temporal grounding |
| OpenLLM | Optional interpretation assistance |
| OpenRisk | Downstream risk assessment, not exercised |
| OpenGPU | Potential computational scaling |
| OpenData | Intended evidence-lineage integration |

The exercise uses local synthetic data.

It does not invoke live OpenLoop services.

It does not create production account-review decisions.

No new canonical operators are introduced.

### Evidence preservation

The student's AACC record should retain:

- Dataset definitions.
- Analysis code.
- Statistical methods.
- Numerical outputs.
- Assumptions.
- Interpretations.
- Known limitations.

These records will become inputs for Exercise 03.

---

## 23. Connection to Exercise 03

Exercise 01 established:

**Awareness + Alignment**

Exercise 02 adds:

**Coherence + Clarity**

Exercise 03 will introduce:

**Continuity**

The final exercise will ask students to assemble the complete AACCC observation trace.

Students will consider:

- Whether an observation persists.
- Whether additional evidence changes the interpretation.
- What should be preserved.
- When downstream review is justified.
- What would falsify a recommendation.
- How observation records support later accountability.

The emphasis will shift from statistical detection toward responsible operational interpretation.

---

## 24. Framework Context

This exercise belongs to the TriadicFrameworks OpenLoop Suite.

It applies AACCC as a proposed structural framework for observation, evidence evaluation, and reproducibility.

**Declared context:**

`rtt=1 | coherence=declared | drift=bounded | paradox=structural`

The RTT relationship is conceptual.

Statistical results do not constitute empirical validation of Resonance-Time Theory.

### References

**TriadicFrameworks**

- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*
- [Exercise 01: Baseline and Drift](01-baseline-and-drift.md)
- *A potentially unsafe link has been removed*
- [Resonance-Time Theory](https://www.triadicframeworks.org/_ideas/Resonance-Time_Theory.html)
- [TriadicFrameworks Spine](https://www.triadicframeworks.org/spine/)

**Statistical documentation**

- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*
- *A potentially unsafe link has been removed*

---

## 25. Closing Principle

Exercise 01 taught students to recognize behavioral drift.

Exercise 02 teaches them to evaluate the evidence supporting that observation.

Statistical methods can identify differences.

They can estimate uncertainty.

They can test specific hypotheses.

But they do not independently determine why a system changed.

A statistically significant result is not automatically an operationally important result.

An operationally important result is not automatically evidence of wrongdoing.

And a reproducible observation is not automatically justification for intervention.

> **Awareness identifies the condition.**
>
> **Alignment examines functional continuity.**
>
> **Coherence evaluates consistency and assumptions.**
>
> **Clarity makes the evidence reproducible.**

The next responsibility is determining how the observation should be preserved and revisited.

That is the work of Continuity.

**Observe first. Measure carefully. Test assumptions. Preserve clarity.**

---

*TriadicFrameworks · OpenLoop Suite · Observe*  
*Exercise 02: Statistical Detection · v0.1.0*  
*Author: Nawder Loswin*  
*Status: Educational Exercise*
