<img width="1024" height="682" alt="Research_case_studies_Ransomware_Encryption_Regime_Awareness_Study_" src="https://github.com/user-attachments/assets/5147d806-111f-437d-831e-8c20e5404f97" />

- [`Ransomware_Encryption_Regime_Awareness_Study.json`](Ransomware_Encryption_Regime_Awareness_Study.json) — Agentic module schema role assignments

# Ransomware Encryption Regime Awareness Study

**Status:** Research Study  
**Domain:** Cryptography · Post-Quantum Cryptography · Network Transport · Regime Awareness  
**Framework:** TriadicFrameworks / Resonance-Time Theory (RTT)  
**Study Type:** Controlled simulation and comparative protocol study  
**Source lineage:** Derived from `Ransomware_Encryption_Regime_Awareness_capture.md`

---

## Abstract

Ransomware encryption is often described as though a single cryptographic algorithm determines the security or recoverability of an encrypted system. In practice, ransomware can combine distinct cryptographic functions: symmetric encryption for bulk data, asymmetric or key-establishment mechanisms for protecting keys, protocol behavior for transmitting cryptographic material, and implementation choices that determine how those components interact.

The transition from classical public-key cryptography to post-quantum cryptography introduces another regime boundary. Algorithms that occupy the same functional role may rely on different mathematical assumptions and may produce different key, ciphertext, computational, and transport characteristics.

This study develops a controlled framework for examining those differences without treating post-quantum algorithms as interchangeable labels.

The primary comparison centers on ML-KEM and HQC as two post-quantum key-establishment families with different mathematical foundations. The study then observes how cryptographic choice interacts with transport conditions, especially QUIC address validation, packet loss, packet reordering, Retry, and loss recovery.

The goal is not to develop ransomware or improve malicious encryption. The ransomware scenario serves as a defensive regime-awareness case study for understanding cryptographic dependency, recoverability assumptions, protocol behavior, and resilience under changing computational and transport regimes.

The study asks a broader structural question:

> **When the cryptographic regime changes, which relationships remain stable, which relationships change, and which observations can distinguish those changes?**

---

# 1. Research Purpose

The study has four goals:

1. distinguish the functional roles of symmetric encryption and public-key or key-establishment cryptography in a ransomware-style encryption model;
2. examine the transition from classical to post-quantum key establishment without assuming that all post-quantum algorithms behave identically;
3. measure how cryptographic artifacts interact with network transport behavior under controlled impairment;
4. develop a repeatable Regime Awareness method that separates observed evidence from interpretation.

The study is intentionally defensive.

It does not attempt to construct ransomware, evade detection, improve malicious encryption, or provide an operational deployment procedure.

---

# 2. Research Questions

## RQ1 — Functional role

Which parts of a ransomware-style encryption model are affected when the asymmetric or key-establishment layer changes while the symmetric bulk-encryption layer remains constant?

---

## RQ2 — Computational regime

How does the interpretation of recoverability change when the assumed adversarial regime moves from classical computation to a future cryptographically relevant quantum regime?

---

## RQ3 — Assumption diversity

Does replacing one post-quantum KEM with another merely change implementation properties, or can it also change the underlying mathematical assumption on which key establishment depends?

---

## RQ4 — Transport behavior

How do changes in cryptographic handshake material interact with QUIC behavior under:

- normal delivery;
- packet loss;
- packet reordering;
- address validation limits;
- Retry;
- retransmission and loss recovery?

---

## RQ5 — Hybridization

What additional dependency and failure relationships appear when two KEM families are combined rather than evaluated independently?

---

## RQ6 — Regime awareness

Can observable changes in handshake behavior distinguish:

- cryptographic effects;
- transport effects;
- implementation effects;
- network impairment effects?

---

# 3. Scope Boundary

This study models the **cryptographic and transport structure** surrounding an encryption event.

It does not model:

- malware delivery;
- exploitation;
- privilege escalation;
- persistence;
- command-and-control infrastructure;
- evasion;
- credential theft;
- destructive behavior;
- ransom negotiation;
- operational ransomware deployment.

The ransomware context is used only to motivate the distinction between:

1. bulk data encryption;
2. protection or establishment of encryption keys;
3. transport of associated cryptographic material;
4. later recoverability under different computational assumptions.

This boundary is important.

The object of study is **encryption-regime behavior**, not ransomware capability.

---

# 4. Cryptographic Model

A simplified encryption model is:

```text
Data
  |
  v
Symmetric encryption
  |
  +--> encrypted data

Symmetric key
  |
  v
Key protection / key establishment
  |
  +--> classical public-key regime
  |
  +--> post-quantum KEM regime
```

The core distinction is functional:

> **The algorithm encrypting bulk data does not have to be the same algorithm protecting or establishing the key used for that encryption.**

Changing the public-key or KEM layer therefore does not automatically imply changing the symmetric-data layer.

This distinction is held constant throughout the study.

---

# 5. Cryptographic Regimes

## 5.1 Classical baseline

The classical baseline represents a conventional asymmetric key-protection or key-establishment regime.

Its purpose is comparative.

The study does not assume that changing the asymmetric regime changes the symmetric bulk-encryption algorithm.

---

## 5.2 ML-KEM regime

ML-KEM is the key-encapsulation mechanism standardized in NIST FIPS 203.

Its security is related to the Module Learning with Errors problem.

The three standardized parameter sets are:

- ML-KEM-512;
- ML-KEM-768;
- ML-KEM-1024.

For this study, ML-KEM represents the standardized structured-lattice KEM regime.

---

## 5.3 HQC regime

HQC represents a second post-quantum KEM family based on different mathematics.

NIST selected HQC for standardization as a second post-quantum KEM and as a backup to ML-KEM.

This distinction matters structurally:

```text
ML-KEM
   |
   +--> structured-lattice assumption

HQC
   |
   +--> code-based assumption
```

Therefore, varying ML-KEM and HQC tests more than parameter diversity.

It introduces **assumption diversity**.

HQC should not be represented in this study as replacing ML-KEM. The two occupy complementary positions in the post-quantum portfolio.

---

# 6. Regime Model

The study distinguishes three broad computational regimes.

## Regime A — Classical

```text
classical adversary
      |
      v
classical public-key assumptions
```

---

## Regime B — Post-quantum migration

```text
classical systems
      |
      v
PQC adoption
      |
      +--> ML-KEM
      |
      +--> HQC
```

---

## Regime C — Cryptographically relevant quantum adversary

```text
quantum-capable adversary
      |
      v
classical public-key assumptions change
      |
      v
post-quantum assumptions become critical
```

The study does not claim that such a quantum adversary presently exists.

It treats the quantum case as a **declared computational regime**.

---

# 7. Core Principle: Regime Awareness

The study uses the following analytical sequence:

```text
1. Identify the regime.
2. Identify the assumption.
3. Identify the relationship.
4. Change one controlled variable.
5. Observe what changes.
6. Separate observation from interpretation.
7. Test whether the interpretation survives another regime.
```

This prevents a statement valid in one regime from being silently generalized into another.

---

# 8. Primary Hypotheses

## H1 — Cryptographic-size effect

Changing the KEM regime will change the amount and distribution of cryptographic handshake material.

The experiment measures this rather than assuming the size of the resulting transport effect.

---

## H2 — Transport interaction

When cryptographic handshake material changes, QUIC packetization and handshake timing may also change.

The magnitude and direction of the effect are empirical questions.

---

## H3 — Loss sensitivity

Packet loss will not necessarily affect all cryptographic regimes identically because the handshake material and packet layout can differ.

---

## H4 — Reordering sensitivity

Packet reordering can delay acknowledgment-based loss decisions or cause packets to cross configured loss-detection thresholds.

The resulting behavior must be distinguished from actual packet loss.

---

## H5 — Address-validation interaction

Before address validation, QUIC's anti-amplification rule constrains how much data can be sent toward an unvalidated address.

Larger server-side handshake material may interact with this constraint.

Whether this produces a measurable difference is an experimental question.

---

## H6 — Retry interaction

QUIC Retry can alter the path to address validation and therefore change handshake behavior.

The effect may differ across cryptographic regimes if their handshake sizes differ.

---

## H7 — Assumption diversity

ML-KEM and HQC should not be treated as equivalent merely because both are KEMs.

Their different mathematical foundations create a distinct security-assumption dimension.

---

## H8 — Hybrid cost

A hybrid construction is expected to introduce additional protocol material or computation relative to a single KEM.

The study will measure the effect rather than assume its magnitude.

---

# 9. Independent Variables

The core study varies three dimensions.

## 9.1 Cryptographic regime

Three levels:

1. classical baseline;
2. ML-KEM regime;
3. HQC regime.

---

## 9.2 Packet-loss condition

Three levels:

1. no injected loss;
2. lower controlled loss;
3. higher controlled loss.

Exact impairment values must be recorded in the run manifest rather than inferred after execution.

---

## 9.3 Packet-reordering condition

Three levels:

1. no injected reordering;
2. lower controlled reordering;
3. higher controlled reordering.

Again, the precise values belong in the experiment manifest.

---

# 10. Core Factorial Matrix

The core design is:

```text
3 cryptographic regimes
×
3 loss conditions
×
3 reordering conditions
×
2 address-validation modes
=
54 conditions
```

The address-validation modes are:

1. normal handshake validation path;
2. Retry-enabled path.

This yields **54 experimental conditions before replication**.

Replication count is deliberately not hard-coded here. It must be declared before execution and preserved with the dataset.

---

# 11. Hybrid Sub-Study

Hybridization is evaluated separately so that the main factorial experiment remains interpretable.

Candidate comparison:

```text
ML-KEM
HQC
ML-KEM + HQC
```

The hybrid result must not be interpreted solely as:

> bigger is worse

Instead, the study records:

- transmitted bytes;
- packet count;
- handshake timing;
- CPU time where measurable;
- memory where measurable;
- retransmissions;
- validation state;
- loss-recovery events.

The purpose is to expose the tradeoff between **assumption diversity** and **implementation/transport cost**.

---

# 12. QUIC Transport Layer

QUIC is used because its handshake behavior exposes several useful protocol boundaries.

Important state includes:

```text
Initial
   |
   v
Address unvalidated
   |
   +--> anti-amplification limit
   |
   +--> ordinary validation path
   |
   +--> Retry path
   |
   v
Address validated
   |
   v
Handshake completion
```

The transport analysis must not treat all delay as cryptographic delay.

Observed handshake time can contain contributions from:

- cryptographic computation;
- transmission time;
- packetization;
- congestion control;
- acknowledgment timing;
- packet loss;
- packet reordering;
- Retry;
- address validation;
- loss recovery.

---

# 13. QUIC Anti-Amplification Boundary

QUIC requires an endpoint to limit the amount of data it sends toward an unvalidated address to three times the amount of data it has received from that address.

The study therefore records, before validation:

```text
bytes_received
bytes_sent
validation_state
```

and checks the invariant:

```text
bytes_sent <= 3 × bytes_received
```

until the applicable address becomes validated.

This boundary is particularly relevant when comparing cryptographic regimes that generate different handshake sizes.

The study does not assume that a larger cryptographic artifact necessarily triggers the limit.

It observes whether the limit becomes operationally relevant.

---

# 14. Retry Sub-Study

Retry is examined as a separate transport-state transition.

Experimental comparison:

```text
Retry disabled
      vs.
Retry enabled
```

Record:

- Initial bytes received;
- Retry sent;
- token returned;
- second Initial received;
- validation state;
- time to validation;
- time to handshake completion;
- total bytes in each direction;
- packet count;
- retransmissions;
- loss events.

The intended question is:

> **Does an explicit address-validation step alter the transport effect associated with different cryptographic regimes?**

---

# 15. Loss and Reordering

Loss and reordering must be treated as separate phenomena.

A delayed packet is not necessarily a lost packet.

The study therefore keeps three event categories distinct:

```text
packet dropped
packet delayed/reordered
packet declared lost by endpoint
```

These are separate measurements.

Endpoint loss detection should be reconstructed from endpoint telemetry rather than inferred solely from packet captures.

---

# 16. QUIC Loss Detection

RFC 9002 defines acknowledgment-based loss detection and a Probe Timeout mechanism.

The experiment should record the implementation's actual loss-detection configuration and behavior.

Important measurements include:

- packet number;
- packet-number space;
- send time;
- acknowledgment time;
- loss declaration;
- retransmitted data;
- PTO events;
- RTT estimates.

A PTO event must not automatically be labeled as proof that the corresponding packet was lost.

The study maintains:

```text
network ground truth
        !=
endpoint loss inference
```

This distinction is essential for evaluating reordering.

---

# 17. ACK Behavior

Acknowledgment behavior can modify observed loss and reordering outcomes.

If an implementation uses an ACK-frequency extension or experimental acknowledgment policy, the exact specification and implementation version must be pinned in the run manifest.

The study must not silently assume that one draft or extension version represents all QUIC implementations.

---

# 18. Controlled Variables

The following should remain constant within a comparison set where practical:

- hardware;
- operating system;
- QUIC implementation;
- implementation version;
- TLS implementation;
- certificate configuration;
- symmetric cipher configuration;
- network namespace or simulation topology;
- MTU;
- baseline latency;
- bandwidth;
- congestion-control algorithm;
- server configuration;
- client configuration;
- logging level;
- measurement clock;
- application payload;
- connection setup procedure.

Any variable that cannot be held constant must be recorded.

---

# 19. Measurements

## 19.1 Cryptographic measurements

Record:

- KEM family;
- parameter set;
- public-key size;
- ciphertext size;
- encapsulation time;
- decapsulation time;
- failure status;
- implementation identity.

---

## 19.2 Transport measurements

Record:

- total bytes client → server;
- total bytes server → client;
- packets client → server;
- packets server → client;
- Initial packet count;
- Handshake packet count;
- retransmitted data;
- Retry occurrence;
- validation time;
- handshake completion time;
- PTO count;
- loss declarations;
- reordered packets;
- dropped packets.

---

## 19.3 Resource measurements

Where the environment permits reliable measurement:

- CPU time;
- wall-clock time;
- peak memory;
- process memory;
- allocation counts;
- system load.

Resource metrics must not be compared across incompatible measurement environments.

---

# 20. Ground-Truth Event Model

Each run should produce a ground-truth event stream.

Suggested event vocabulary:

```text
RUN_START
PACKET_SENT
PACKET_DELAYED
PACKET_REORDERED
PACKET_DROPPED
PACKET_RECEIVED
ACK_SENT
ACK_RECEIVED
PACKET_DECLARED_LOST
PTO_FIRED
RETRY_SENT
RETRY_RECEIVED
ADDRESS_VALIDATED
HANDSHAKE_COMPLETE
RUN_END
```

This creates a separation between:

```text
what the network did
what the endpoint inferred
what the researcher concluded
```

That separation is central to the study.

---

# 21. Run Record

Every run should receive a unique identifier.

A minimal run record contains:

```text
run_id
crypto_regime
kem
parameter_set
implementation
implementation_version
quic_version
retry_mode
loss_condition
reordering_condition
latency_condition
bandwidth_condition
mtu
random_seed
start_time
end_time
result
```

Exact schema implementation is left to the experimental environment.

---

# 22. Simulator Architecture

A conceptual test environment is:

```text
        +----------------+
        |     Client     |
        +-------+--------+
                |
                v
        +----------------+
        | Network Fault  |
        |    Layer       |
        +-------+--------+
                |
                v
        +----------------+
        |     Server     |
        +-------+--------+
                |
                v
        +----------------+
        | Telemetry /    |
        | Event Logger   |
        +----------------+
```

The fault layer controls only declared network conditions.

It must not alter cryptographic results or fabricate endpoint events.

---

# 23. Experimental Procedure

For each declared condition:

1. initialize a clean run;
2. record software, cryptographic, and network configuration;
3. initialize the declared network impairment;
4. initiate the handshake;
5. capture packet-level observations;
6. capture endpoint telemetry;
7. record address-validation transitions;
8. record loss and PTO events;
9. record handshake completion or failure;
10. terminate the run;
11. store the run manifest and measurements;
12. reset state before the next run.

The randomized or blocked ordering of conditions should be declared before execution.

---

# 24. Analysis Plan

The study compares distributions rather than relying solely on averages.

Primary outcome groups:

## Handshake cost

```text
completion time
bytes transferred
packet count
```

## Recovery behavior

```text
retransmission
loss declaration
PTO events
completion under impairment
```

## Address validation

```text
time to validation
bytes before validation
Retry effect
```

## Cryptographic cost

```text
encapsulation
decapsulation
memory
```

where measurable.

---

# 25. Comparison Structure

Each comparison should answer a narrow question.

Examples:

```text
ML-KEM vs HQC
under identical network conditions
```

```text
Retry off vs Retry on
under identical KEM and impairment
```

```text
loss vs reordering
at equal declared impairment class
```

```text
single KEM vs hybrid
under identical transport conditions
```

Multi-variable differences should not be attributed to one cause without a design or analysis that supports that attribution.

---

# 26. Success Criteria

The study succeeds if it can reliably distinguish:

1. cryptographic-regime effects;
2. transport-regime effects;
3. network-impairment effects;
4. address-validation effects;
5. assumption diversity from parameter diversity.

Success does **not** require finding that one algorithm is globally better.

A null result is valid.

For example:

> No measurable transport difference was observed under the tested conditions.

would still be an informative result.

---

# 27. Falsification Criteria

The hypotheses should be considered unsupported where the measurements fail to show the predicted relationship.

Examples:

### H1 weakened

If changing KEM regime produces no meaningful difference in the measured handshake artifacts under the tested implementation.

### H2 weakened

If cryptographic-regime changes do not produce measurable transport differences after controlling other variables.

### H3 weakened

If loss affects all tested cryptographic regimes equivalently within experimental uncertainty.

### H4 weakened

If controlled reordering does not measurably alter endpoint loss inference or completion behavior.

### H5 weakened

If the anti-amplification boundary never becomes relevant under any tested KEM condition.

### H6 weakened

If Retry produces no meaningful cross-regime difference beyond its general protocol cost.

### H8 weakened

If the hybrid regime introduces no measurable additional cost under the chosen implementation and conditions.

Falsification is a feature of the study, not a failure of it.

---

# 28. Regime Awareness Analysis

Each finding should be reported using the following structure.

## Regime

What computational, cryptographic, and network conditions were active?

## Observation

What was directly measured?

## Relationship

What variables changed together?

## Interpretation

What explanation is proposed?

## Boundary

Under what conditions does that interpretation stop being justified?

## Alternative

What competing explanation remains possible?

This creates a disciplined path:

```text
measurement
   ↓
relationship
   ↓
interpretation
   ↓
boundary
```

rather than:

```text
measurement
   ↓
universal claim
```

---

# 29. Expected Structural Findings

The study begins with several structural expectations, not conclusions.

## 29.1 Role separation

Bulk symmetric encryption and public-key/key-establishment mechanisms occupy different roles.

A weakness in one layer should not automatically be described as a weakness in every layer.

---

## 29.2 Assumption diversity

ML-KEM and HQC provide a useful comparison because their security foundations arise from different mathematical families.

This is structurally different from comparing only parameter sets within one family.

---

## 29.3 Transport coupling

Cryptographic artifacts exist inside protocols.

Changes in their size or computation may therefore become visible through:

- packets;
- bytes;
- timing;
- validation behavior;
- recovery behavior.

The strength of this coupling is an empirical result.

---

## 29.4 Hybridization

Combining cryptographic mechanisms can increase assumption diversity while also increasing system complexity or resource cost.

The study measures that tradeoff rather than presuming that hybridization is automatically safer or automatically too expensive.

---

# 30. Ransomware Interpretation

The ransomware framing exposes an important conceptual distinction.

Suppose bulk data is encrypted with a symmetric algorithm, while the data-encryption key is protected through a public-key mechanism.

Then:

```text
bulk encryption security
        !=
key-protection security
```

A future change in public-key cryptanalysis does not automatically imply a direct break of the symmetric cipher.

Instead, it may change the ability to recover or derive the key that protects access to the encrypted data.

That difference is central to regime-aware analysis.

---

# 31. Defender Relevance

For defenders, the study encourages inventory at the level of **cryptographic function**, not merely algorithm name.

Useful distinctions include:

```text
What encrypts the data?
What protects the key?
What establishes the shared secret?
What authenticates the peer?
What protocol carries the exchange?
What assumption supports each mechanism?
What migration path exists if that assumption changes?
```

This produces a more useful cryptographic inventory than a single label such as:

```text
uses PQC
```

---

# 32. Crypto-Agility

Crypto-agility is treated here as an architectural property.

A system is easier to migrate when cryptographic functions can be changed without requiring unrelated components to be redesigned.

The study therefore records boundaries between:

```text
application
transport
authentication
key establishment
symmetric encryption
cryptographic provider
```

The goal is not simply algorithm replacement.

It is preservation of **clear substitution boundaries**.

---

# 33. Reproducibility Requirements

A published result should include, where applicable:

- source revision;
- implementation revision;
- build configuration;
- compiler version;
- operating system;
- hardware;
- cryptographic library;
- QUIC implementation;
- TLS implementation;
- packet impairment configuration;
- random seeds;
- run manifest;
- raw measurements;
- analysis procedure.

If any component cannot be published, that limitation should be declared.

---

# 34. Evidence Classes

Every final claim should be classified.

## E1 — Standard-defined

Directly supported by a published standard or authoritative specification.

## E2 — Implementation-observed

Observed in a specific implementation.

## E3 — Experiment-observed

Measured in this study.

## E4 — Derived

Calculated from observed results.

## E5 — Interpretive

A structural explanation applied to the evidence.

## E6 — Speculative

A proposed relationship not yet established.

Claims should not silently move upward in confidence.

---

# 35. Provenance Rule

The study follows a strict provenance rule:

> **Observation is not interpretation.  
> Interpretation is not causation.  
> Simulation is not deployment.  
> Formal security is not implementation security.  
> Post-quantum is not assumption-free.**

Every major conclusion should preserve these distinctions.

---

# 36. Relationship to RTT

RTT is used as an interpretive framework for detecting changes in relationships across regimes.

It is not evidence for any cryptographic claim.

The analytical pattern is:

```text
Regime A
   |
   +--> relationship holds

transition
   |
   v

Regime B
   |
   +--> relationship changes
```

The question becomes:

> **Did the object change, or did the regime governing its relationships change?**

In this study, that question applies to:

- classical versus post-quantum key establishment;
- lattice-based versus code-based assumptions;
- single versus hybrid KEMs;
- validated versus unvalidated QUIC addresses;
- normal delivery versus loss;
- loss versus reordering.

RTT remains downstream of measurement.

---

# 37. Structural Paradoxes

The study deliberately preserves several apparent paradoxes.

## Paradox 1

A stronger cryptographic assumption can produce higher transport cost.

Both can be true because security and transport efficiency are different dimensions.

---

## Paradox 2

Two algorithms can serve the same cryptographic function while depending on different mathematical assumptions.

Functional equivalence does not imply assumption equivalence.

---

## Paradox 3

A packet can arrive late enough to affect endpoint inference without having been dropped by the network.

Transport inference is not identical to network ground truth.

---

## Paradox 4

A formally secure cryptographic construction can still participate in a system with poor operational behavior.

Proof scope and system scope are different regimes.

---

# 38. Study Output

The final study package should contain:

```text
Study.md
run-manifest
raw measurements
event logs
packet captures where appropriate
analysis outputs
figures
results table
limitations
provenance record
```

Each derived artifact should identify the source data from which it was produced.

---

# Methods and Results Table

The following table links each study question to its method, measurements, and eventual result. **No empirical result should be entered until the corresponding experiment has been completed.**

| ID | Question | Method | Main Measures | Result |
|---|---|---|---|---|
| **MR1** | Does the cryptographic regime change handshake cost? | Compare the classical baseline, ML-KEM, and HQC under the same network conditions | Bytes, packets, handshake time, encapsulation/decapsulation time | **Pending experiment** |
| **MR2** | Does packet loss affect the regimes differently? | Apply the declared loss conditions while holding the cryptographic and other network variables constant | Completion time, retransmitted data, loss declarations, PTO events, completion/failure | **Pending experiment** |
| **MR3** | Does packet reordering affect the regimes differently? | Apply the declared reordering conditions without intentionally dropping packets | Reordered packets, loss declarations, PTO events, retransmitted data, completion time | **Pending experiment** |
| **MR4** | Does QUIC address validation interact with cryptographic size? | Record bytes sent and received before address validation across cryptographic regimes | Pre-validation bytes, validation state, validation time, handshake completion | **Pending experiment** |
| **MR5** | Does Retry change cross-regime behavior? | Compare Retry-disabled and Retry-enabled runs under otherwise matching conditions | Retry events, bytes, packets, validation time, handshake time, retransmissions | **Pending experiment** |
| **MR6** | Does KEM choice change the security-assumption regime? | Compare ML-KEM and HQC by cryptographic family and declared security basis | KEM family, parameter set, underlying assumption, implementation | **Structural comparison; empirical transport result pending** |
| **MR7** | What changes when KEMs are combined? | Compare single-KEM conditions with the declared hybrid condition | Bytes, packets, timing, CPU, memory, retransmissions | **Pending hybrid sub-study** |
| **MR8** | Can network behavior be separated from endpoint inference? | Compare injected network events with endpoint telemetry | Dropped packets, delayed/reordered packets, endpoint loss declarations, PTO events | **Pending experiment** |
| **MR9** | Can cryptographic effects be separated from transport effects? | Compare matched runs while changing one declared variable at a time | Cryptographic timing, transport timing, bytes, packets, recovery events | **Pending analysis** |

## Result Entry Rule

Each completed result should preserve the full evidence chain:

```text
Method
  ↓
Measurement
  ↓
Observation
  ↓
Relationship
  ↓
Interpretation
  ↓
Boundary
```

The **Result** column should contain the measured finding, not the expected finding.

For example, do not enter:

> ML-KEM performs better under loss.

unless the experiment actually establishes that relationship under the declared conditions.

Instead, record the bounded observation:

> Under condition X, implementation Y showed measurement Z.

Then classify the interpretation separately.

## Result Status

Use one of the following labels:

| Status | Meaning |
|---|---|
| **Pending experiment** | No measurement has been performed |
| **Pending analysis** | Measurements exist but analysis is incomplete |
| **Observed** | Directly measured in this study |
| **Derived** | Calculated from study measurements |
| **Not observed** | Predicted relationship was not detected |
| **Inconclusive** | Evidence does not support a stable interpretation |
| **Replicated** | Result was reproduced under the declared replication procedure |

A null or negative finding remains a valid result. **“Not observed” should never be silently converted into “no relationship exists.”**

## Evidence Link

When results are added, each row should be traceable to:

`run_id → run manifest → event log → raw measurement → analysis → result`

This keeps the table useful as both a student-facing summary and a machine-readable index into the study evidence.

# 39. Results Template

Results should not be written before measurements exist.

Use:

## Result R1

**Regime:**  
[declared conditions]

**Observation:**  
[measured result]

**Evidence class:**  
[E1–E6]

**Relationship:**  
[observed association]

**Interpretation:**  
[bounded explanation]

**Alternative explanation:**  
[credible alternative]

**Boundary:**  
[where the result should not be generalized]

Repeat for each major result.

---

# 40. Limitations

Before execution, known limitations include:

1. simulator behavior may not reproduce all public-network conditions;
2. implementation-specific behavior may limit generalization;
3. post-quantum implementations may differ in optimization maturity;
4. resource measurements may contain platform-specific effects;
5. network impairment models approximate rather than reproduce all real failures;
6. formal cryptographic security does not guarantee correct implementation;
7. an experimental hybrid does not automatically represent a standardized deployment profile;
8. future cryptanalysis can change the interpretation of present assumptions.

These limitations should remain attached to the results.

---

# 41. Standards Baseline

The study should pin the exact specifications used during execution.

At minimum, the standards baseline includes:

- **NIST FIPS 203** for ML-KEM;
- the applicable NIST HQC specification or standardization artifact;
- **RFC 9000** for QUIC transport and address validation;
- **RFC 9002** for QUIC loss detection and congestion control;
- the exact TLS/QUIC post-quantum or hybrid specification implemented by the test environment.

Draft specifications must be identified by exact revision.

A later draft must not silently replace the one actually tested.

---

# 42. Interpretation Ladder

The full Regime Awareness ladder for this study is:

```text
           CLAIM
             |
             v
         ASSUMPTION
             |
             v
           REGIME
             |
             v
        MEASUREMENT
             |
             v
        RELATIONSHIP
             |
             v
       INTERPRETATION
             |
             v
          BOUNDARY
             |
             v
       REPLICATION
```

A claim that cannot be traced through this ladder should be treated cautiously.

---

# 43. Study Judgment

This study does not begin from the proposition that one cryptographic algorithm will defeat another.

It begins from a more conservative proposition:

> **Cryptographic security exists inside a regime of assumptions, implementations, protocols, and computational capabilities.**

Changing the regime can change the relationship between components without changing every component itself.

For ransomware-defense analysis, this means separating:

```text
data encryption
     from
key protection

mathematical hardness
     from
implementation behavior

cryptographic cost
     from
transport cost

packet loss
     from
loss inference

algorithm diversity
     from
assumption diversity

formal security
     from
operational resilience
```

The purpose of the experiment is to make those relationships observable.

The purpose of Regime Awareness is to prevent those observations from being generalized beyond the regime in which they were obtained.

---

# 44. Current Standards Notes

ML-KEM is specified by NIST FIPS 203 as a KEM whose security is related to Module Learning with Errors. FIPS 203 specifies ML-KEM-512, ML-KEM-768, and ML-KEM-1024.

NIST selected HQC for standardization as a second post-quantum KEM and describes it as a backup to ML-KEM based on different mathematics. HQC is not treated in this study as a replacement for ML-KEM.

RFC 9000 defines QUIC's address-validation and anti-amplification behavior. An endpoint sending to an unvalidated address is limited to three times the amount of data received from that address.

RFC 9002 defines QUIC loss detection and congestion control. The study therefore distinguishes packet loss, packet reordering, endpoint loss declarations, and Probe Timeout events rather than treating them as interchangeable observations.

---

# 45. Final Boundary Statement

This study is a **research protocol**, not a completed empirical result.

Until the experiment is executed:

- hypotheses remain hypotheses;
- expected effects remain expectations;
- simulated conditions remain simulated conditions;
- no performance ranking is established;
- no cryptographic break is established;
- no ransomware capability is demonstrated.

The study becomes evidentiary only when measured results, configurations, provenance, and reproducible analysis are attached.

Until then, its contribution is the structure of the question:

> **Declare the regime. Preserve the boundary. Measure the relationship. Then interpret what changed.**
