# Provenance Map: Anthropic’s Four Lattice-Cryptography Papers

**Status:** Initial provenance reconstruction  
**Lens:** RTT Regime Awareness  
**Session:** `rtt=1 | coherence=declared | drift=bounded | paradox=structural`  
**Scope:** Research origin, paper relationships, formal-verification lineage, interpretive boundaries, and unresolved provenance questions

---

## Read This First

This document maps the provenance and dependencies of four lattice-cryptography papers released by Anthropic. It separates what is **declared**, what is visible in the **published artifacts**, what is **formally checked**, and what is added later as **interpretation**.

The central finding is not that lattice cryptography is “broken.” Paper 1 changes the known asymptotic picture for some structured lattice problems under specific quantum and parameter regimes. Papers 2–4 develop or strengthen relationships among other lattice problems and cryptographic foundations. These results can coexist because they concern different structures, assumptions, parameters, and computational regimes.

Formal verification strengthens confidence that the encoded proofs establish the encoded statements. It does **not**, by itself, establish that the formal statements perfectly match the printed papers, that the algorithms are practical attacks on deployed systems, or that the complete discovery history is known.

The provenance rule used throughout this map is simple:

**Shared structure is not direct dependency. Direct dependency is not historical derivation. Formal proof is not practical cryptanalysis. Interpretation is not evidence.**

RTT is therefore kept downstream. It is used here to ask **what changed, under which regime, and with what evidence**. It is not used as evidence for the mathematical claims in the four papers.

---

## 1. Provenance Boundary

This map distinguishes five evidence classes:

1. **Declared provenance**  
   Information explicitly stated by Anthropic or encoded in the released repository.

2. **Artifact provenance**  
   Relationships established by repository structure, file identity, commit state, theorem indexing, and formalization layout.

3. **Mathematical dependency provenance**  
   Relationships among the problems, reductions, algorithms, and cryptographic constructions described by the four papers.

4. **Review provenance**  
   Claims made by external reviewers, cryptographers, reporting organizations, or later analysis.

5. **Interpretive provenance**  
   RTT, Regime Awareness, structural-resilience, or ransomware-related interpretations applied after publication.

Interpretive provenance must not be presented as evidence that the mathematical results are correct.

## Read This First

This document maps the provenance and dependencies of four lattice-cryptography papers released by Anthropic:

1. [**Paper 1 — Galactic quasi-polynomial quantum algorithms for integral and module lattices**](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)
2. [**Paper 2 — Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP**](https://github.com/anthropics/formal-math/blob/main/lattices/papers/02-search-svp-to-sis-and-lwe.pdf)
3. [**Paper 3 — A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates**](https://github.com/anthropics/formal-math/blob/main/lattices/papers/03-converse-of-the-dual-attack.pdf)
4. [**Paper 4 — Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus**](https://github.com/anthropics/formal-math/blob/main/lattices/papers/04-pke-from-gapsvp-classical.pdf)

The map separates what is **declared**, what is visible in the **published artifacts**, what is **formally checked**, and what is added later as **interpretation**.

The central finding is not that lattice cryptography is “broken.” Paper 1 changes the known asymptotic picture for some structured lattice problems under specific quantum and parameter regimes. Papers 2–4 develop or strengthen relationships among other lattice problems and cryptographic foundations. These results can coexist because they concern different structures, assumptions, parameters, and computational regimes.

Formal verification strengthens confidence that the encoded proofs establish the encoded statements. It does **not**, by itself, establish that the formal statements perfectly match the printed papers, that the algorithms are practical attacks on deployed systems, or that the complete discovery history is known.

The provenance rule used throughout this map is simple:

**Shared structure is not direct dependency. Direct dependency is not historical derivation. Formal proof is not practical cryptanalysis. Interpretation is not evidence.**

RTT is therefore kept downstream. It is used here to ask **what changed, under which regime, and with what evidence**. It is not used as evidence for the mathematical claims in the four papers.

## Citation Table

| ID | Source | Primary link |
|---|---|---|
| **P1** | *Galactic quasi-polynomial quantum algorithms for integral and module lattices* | [Paper 1](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) |
| **P2** | *Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP* | [Paper 2](https://github.com/anthropics/formal-math/blob/main/lattices/papers/02-search-svp-to-sis-and-lwe.pdf) |
| **P3** | *A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates* | [Paper 3](https://github.com/anthropics/formal-math/blob/main/lattices/papers/03-converse-of-the-dual-attack.pdf) |
| **P4** | *Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus* | [Paper 4](https://github.com/anthropics/formal-math/blob/main/lattices/papers/04-pke-from-gapsvp-classical.pdf) |
| **R1** | Repository documentation | [Lattices README](https://github.com/anthropics/formal-math/blob/main/lattices/README.md) |
| **F1** | `PaperDefs` | [PaperDefs](https://github.com/anthropics/formal-math/tree/main/lattices/PaperDefs) |
| **F2** | `PaperDetails` | [PaperDetails](https://github.com/anthropics/formal-math/tree/main/lattices/PaperDetails) |
| **F3** | `CryptoDefs` | [CryptoDefs](https://github.com/anthropics/formal-math/tree/main/lattices/CryptoDefs) |
| **F4a** | `proof/QLStatement` | [QLStatement](https://github.com/anthropics/formal-math/tree/main/lattices/proof/QLStatement) |
| **F4b** | `proof/QL` | [QL proofs](https://github.com/anthropics/formal-math/tree/main/lattices/proof/QL) |
| **V1a** | `Challenge` | [Challenge](https://github.com/anthropics/formal-math/tree/main/lattices/Challenge) |
| **V1b** | `Solution` | [Solution](https://github.com/anthropics/formal-math/tree/main/lattices/Solution) |
| **V1c** | Comparator configurations and project files | [Lattices project](https://github.com/anthropics/formal-math/tree/main/lattices) |
### Citation Key

- **P** = Primary paper
- **R** = Repository documentation
- **F** = Formalization artifact
- **V** = Verification artifact

### Evidence Rule

A citation identifies the source supporting a claim. It does not increase the claim beyond what that source establishes.

In particular:

- **P1–P4** support claims about the printed research.
- **R1** supports claims about the released research artifact and its declared provenance.
- **F1–F4** support claims about the structure and content of the formalization.
- **V1** supports claims about the released checking infrastructure.
- **RTT interpretations remain downstream analysis and should not be cited as evidence for the four papers themselves.**

---

## 2. Root Lineage

### Declared discovery lineage

```text
Internal research Claude model
        |
        | discovered mathematical results
        v
Four lattice-cryptography papers
```

### Declared formalization lineage

```text
Printed mathematical papers
        |
        | translated into formal statements and proofs
        v
AI-written Lean 4 formalization
        |
        +--> PaperDefs
        +--> PaperDetails
        +--> CryptoDefs
        +--> ConsistencyDefs
        +--> Challenge
        +--> Solution
        +--> proof/QLStatement
        +--> proof/QL
```

### Validation lineage

```text
Lean source
   |
   +--> lake build
   |
   +--> Comparator
   |       |
   |       +--> compares Challenge and Solution
   |
   +--> Lean kernel
   |
   +--> independent nanoda kernel
```

### Residual trust boundary

Machine checking establishes that formal proofs satisfy their formal statements under the declared definitions, axioms, and checking environment.

It does not independently establish that:

- the formal statements perfectly reproduce the printed papers;
- the definitions model the intended cryptographic objects without distortion;
- every cited or substituted subroutine preserves the intended claim;
- the asymptotic results determine security at deployed parameter sizes;
- the research model originated every conceptual component without prior-source influence;
- external reviewers have reproduced the entire result independently.

---

## 3. Paper-Level Provenance

## Paper 1

**Title:** *Galactic quasi-polynomial quantum algorithms for integral and module lattices*

**Primary role:** Algorithmic result affecting the theoretical understanding of structured lattices.

**Artifact path:**

```text
papers/01-quasi-polynomial-quantum-algorithms.pdf
        |
        +--> PaperDefs/P01.lean
        +--> PaperDefs/P01/
        +--> PaperDetails/P01/
        +--> proof/QLStatement/P01/
        +--> proof/QL/P01/
```

**Declared formal coverage:**

- 81 main statements
- 104 further statements

**Structural subject lineage:**

```text
Integral lattices
        |
        +--> dual-lattice Gaussian sampling
        +--> lattice decomposition and decoding
        |
Power-of-two cyclotomic structure
        |
        +--> module lattices
                |
                +--> approximate SVP
                +--> approximate SIVP
                +--> approximate CVP
                +--> Module-LWE
                +--> Module-SIS
                +--> selected NTRU relationships
```

**Cryptographic relationship:**

```text
Structured module-lattice assumptions
        |
        +--> ML-KEM relevance
        +--> ML-DSA relevance
```

This relationship is theoretical and parameter-bounded. It is not a demonstrated practical break of either standardized system.

**Formalization departures and boundaries:**

- Running time is expressed in steps of the repository’s quantum-word-RAM model.
- Some printed bit-operation or gate bounds are translated into machine-step bounds.
- Simplified cases use explicit success probabilities.
- Some thresholds left implicit in the paper become explicit in Lean.
- Advice-string conditions are stated for every admissible advice string.
- Certain cited tasks use project-supplied subroutines.
- Open-question material is not fully formalized.

**Provenance classification:**  
Declared + artifact-backed + formally represented.

**RTT interpretation:**  
Paper 1 is the principal regime-transition artifact. It changes the known asymptotic relationship between structured lattice dimension, rank, quantum computation, and expected hardness.

**RTT boundary:**  
The paper does not establish a present transition from “secure” to “broken.” It establishes a changed theoretical relationship under a declared asymptotic quantum regime.

---

## Paper 2

**Title:** *Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP*

**Primary role:** Reduction lineage connecting geometric search problems to lattice assumptions used in cryptography.

**Artifact path:**

```text
papers/02-search-svp-to-sis-and-lwe.pdf
        |
        +--> PaperDefs/P02.lean
        +--> PaperDetails/P02/
        +--> proof/QLStatement/P02/
        +--> proof/QL/P02/
```

**Declared formal coverage:**

- 24 main statements
- 35 further statements

**Mathematical dependency lineage:**

```text
Approximate search SVP
        |
        +-- classical reductions --> SIS
        |
        +-- classical reductions --> SIVP
        |
        +-- quantum reductions ----> LWE
        |
        +-- quantum reductions ----> GapSVP
```

**Structural contribution:**

Paper 2 does not primarily introduce another direct attack on deployed structured-lattice standards. It strengthens or extends relationships among foundational lattice problems under specified parameters and computational regimes.

**Formalization departures and boundaries:**

- A stated equivalence is represented as two directional results.
- Some suitable parameters are asserted to exist rather than supplied canonically.
- Quantum algorithms can be represented as classical programs that generate or invoke quantum circuits.
- Detailed machine-level forms are separated from higher-level statements.

**Provenance classification:**  
Declared + artifact-backed + reduction lineage.

**RTT interpretation:**  
Paper 2 maps how a change in solvability propagates across related problems. It is therefore a relationship-provenance paper rather than simply a new object-provenance paper.

**RTT boundary:**  
A reduction transfers conditional hardness or solvability relationships. It does not automatically transfer practical exploitability.

---

## Paper 3

**Title:** *A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates*

**Primary role:** Bidirectional relationship analysis between distinguishing behavior, dual-lattice structure, LWE, and SIVP.

**Artifact path:**

```text
papers/03-converse-of-the-dual-attack.pdf
        |
        +--> PaperDefs/P03.lean
        +--> PaperDetails/P03/
        +--> proof/QLStatement/P03/
        +--> proof/QL/P03/
```

**Declared formal coverage:**

- 19 main statements
- 35 further statements

**Mathematical dependency lineage:**

```text
LWE distinguishing capability
        |
        +--> converse of dual attack
        |        |
        |        +--> recovery of short dual-lattice structure
        |
        +--> small-noise regime
                 |
                 +--> quantum relationship with SIVP
```

**Structural contribution:**

Paper 3 investigates whether an observable distinguishing capability implies recoverable geometric structure. It also establishes a quantum equivalence between selected forms of SIVP and LWE in a bounded noise regime.

**Formalization departures and boundaries:**

- Some machine-time results contain additional polylogarithmic factors.
- Some coherent calls are counted through a second program that writes circuits.
- Certain circuit-level solvers are represented as programs.
- Some reductions are explicitly deterministic in the formal version.
- Detailed machine forms are separated from the primary theorem statements.

**Provenance classification:**  
Declared + artifact-backed + converse-reduction lineage.

**RTT interpretation:**  
Paper 3 is the strongest bidirectional-awareness artifact in the set:

```text
observed distinguishing behavior
        <->
recoverable geometric structure
```

It makes visible when an apparently one-way attack relation can be structurally reversed under declared conditions.

**RTT boundary:**  
The equivalence is regime-specific. It must not be generalized beyond the stated noise rates, computational model, approximation factors, or oracle conditions.

---

## Paper 4

**Title:** *Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus*

**Primary role:** Classical reduction lineage from a worst-case lattice problem to decision LWE and public-key encryption.

**Artifact path:**

```text
papers/04-pke-from-gapsvp-classical.pdf
        |
        +--> PaperDefs/P04.lean
        +--> PaperDetails/P04/
        +--> proof/QLStatement/P04/
        +--> proof/QL/P04/
```

**Declared formal coverage:**

- 8 main statements
- 16 further statements

**Mathematical dependency lineage:**

```text
GapSVP
        |
        | classical adaptive reduction
        v
Decision LWE
        |
        | construction and security relationship
        v
Public-key encryption
```

**Structural contribution:**

Paper 4 strengthens the lineage between a worst-case geometric lattice problem and a public-key encryption construction through decision LWE under a specified dimension and modulus regime.

**Formalization departures and boundaries:**

- Soft-asymptotic expressions are replaced by explicit factors.
- The printed time expression is represented through an explicit power involving `n` and `log n`.
- The program receives certain derived values as declared inputs.
- One remark remains conditional on Bost’s open question.
- One heuristic remark is not formalized.

**Provenance classification:**  
Declared + artifact-backed + construction lineage.

**RTT interpretation:**  
Paper 4 is the clearest continuity paper in the set:

```text
worst-case lattice relation
        ->
average-case decision relation
        ->
cryptographic construction
```

Its importance lies in preserving a traceable derivation path from an assumed hard problem to a concrete cryptographic function.

**RTT boundary:**  
A reduction-based security argument is conditional. It does not prove that the underlying problem is hard, nor that every implementation of the resulting construction is secure.

---

## 4. Cross-Paper Dependency Map

```text
                              FOUR-PAPER SET
                                    |
              +---------------------+---------------------+
              |                                           |
       STRUCTURED LATTICES                         UNSTRUCTURED LATTICES
              |                                           |
              v                                           v
          Paper 1                                  Papers 2, 3, and 4
              |                                           |
      New asymptotic quantum                      New or strengthened
      algorithmic relationships                   reduction relationships
              |                                           |
              v                                           v
  Long-term confidence reduced                    Confidence increased
  in one structured regime                        in selected unstructured
                                                  foundations
```

More detailed lineage:

```text
Paper 1
  structured integral/module lattices
        |
        +--> quantum algorithms
        +--> Module-LWE / Module-SIS implications
        +--> theoretical relevance to ML-KEM and ML-DSA
        |
        v
  identifies a changed asymptotic attack regime

Paper 2
  approximate search SVP
        |
        +--> SIS / SIVP
        +--> quantum LWE / GapSVP reductions
        |
        v
  broadens hardness-transfer relationships

Paper 3
  LWE distinguishing
        |
        +--> converse dual attack
        +--> quantum SIVP/LWE equivalence
        |
        v
  strengthens bidirectional structural relationships

Paper 4
  GapSVP
        |
        +--> decision LWE
        +--> public-key encryption
        |
        v
  strengthens construction-level derivation
```

---

## 5. Shared Formal-Provenance Spine

All four papers inherit a common formal substrate:

```text
CryptoDefs
   |
   +--> programs
   +--> circuits
   +--> quantum word RAM
   +--> resource accounting
   +--> running-time semantics
   |
ConsistencyDefs
   |
   +--> Turing-machine relationships
   +--> circuit relationships
   +--> complexity-class consistency
   |
PaperDefs
   |
   +--> main theorem statements
   |
PaperDetails
   |
   +--> intermediate results
   +--> detailed forms
   +--> remarks and variants
   |
Challenge
   |
   +--> target statements with proof placeholders
   |
Solution
   |
   +--> imports proofs without adding new claims
   |
proof/QLStatement
   |
   +--> explicit program statements
   |
proof/QL
   |
   +--> cited results
   +--> algorithms
   +--> lattice mathematics
   +--> paper-specific proofs
```

Formal verification chain:

```text
Printed theorem
      |
      | human/AI interpretation
      v
Formal proposition
      |
      | Lean proof construction
      v
Kernel-checked proof
      |
      | Comparator correspondence check
      v
Challenge/Solution agreement
```

The highest-risk provenance transition is:

```text
Printed theorem
      ->
Formal proposition
```

The kernels can validate the formal proposition and its proof. They cannot independently determine whether the proposition is the correct mathematical translation of the printed theorem.

---

## 6. Source and Citation Lineage

The papers cite prior mathematical work and use earlier results as subroutines or proof components.

The repository states that cited results used by the main proofs are also formalized with proofs, but the provenance map must still distinguish:

```text
Earlier published theorem
        |
        +--> cited in printed paper
        |
        +--> restated in formal environment
        |
        +--> proved or reconstructed in repository
        |
        +--> consumed by paper-specific proof
```

Where the printed paper cites a task without supplying an algorithm, the formal project may substitute a project-authored method.

That substitution should be recorded as:

```text
Printed dependency
        |
        +--> cited capability
                 |
                 +--> no complete printed algorithm
                          |
                          +--> repository-supplied implementation
```

This is not necessarily a defect, but it is a distinct provenance branch and should remain visible.

---

## 7. Authorship and Agency Map

### Explicitly declared

- An internal research Claude model discovered the results.
- AI models wrote the formalization.
- Anthropic published the research artifact.
- The repository does not identify the internal model by a public model name.
- The artifact is described as unmaintained and not accepting contributions.

### Not yet established by the repository alone

- The exact prompts, system instructions, tools, or scaffolding used during discovery.
- Which model produced which theorem, section, proof, or revision.
- Whether different models were used for discovery, drafting, formalization, criticism, and repair.
- The extent of human mathematical intervention.
- The complete sequence of failed conjectures or discarded drafts.
- The exact provenance of every idea adapted from the literature.
- Whether the model had retrieval access to unpublished or nonpublic material.
- How novelty was checked before publication.
- Whether every cited source influenced the model directly or was attached later during paper preparation.

### Recommended provenance labels

```text
[D] Declared by repository or publisher
[A] Artifact-observable
[F] Formally checked
[E] Externally reviewed
[I] Interpretive
[U] Unresolved
```

Example:

```text
[D] Internal research Claude model discovered the results.
[D] AI models wrote the Lean formalization.
[A] Four PDFs and associated Lean artifacts exist in the repository.
[F] Formal proofs replay under the declared checking environment.
[U] Exact model-to-theorem contribution history is not public.
[I] RTT characterizes Paper 1 as a regime-boundary result.
```

---

## 8. RTT Regime-Awareness Overlay

### Before

```text
Declared regime:
Structured module lattices provide efficient post-quantum constructions.

Observed relationship:
Increasing lattice parameters is expected to preserve or increase hardness.

Coherence:
Declared within known classical and quantum attack models.
```

### Transition

```text
New artifact:
Quasi-polynomial quantum algorithms for selected integral and
module-lattice problems under specified asymptotic conditions.

Changed relationship:
Some structured-lattice hardness grows differently than previously
represented when degree grows under fixed-rank conditions.
```

### After

```text
Practical deployed regime:
No demonstrated break of current ML-KEM or ML-DSA parameters.

Asymptotic research regime:
A previously assumed relationship has changed.

Unstructured-lattice regime:
Companion reductions strengthen selected hardness relationships.

Provenance regime:
AI-generated discovery and AI-written formalization require a richer
lineage record than conventional author-paper citation alone.
```

### Structural paradox

```text
Paper 1 lowers confidence in one structured-lattice regime.
Papers 2–4 raise confidence in selected unstructured-lattice regimes.
```

This is not a contradiction.

The four papers inspect different structures, assumptions, parameter regimes, and reduction relationships. The apparent paradox disappears when those regimes remain declared.

---

## 9. Connection to the Ransomware Regime-Awareness Study

The ransomware capture predates this map as an interpretive and exploratory lineage source within TriadicFrameworks.

Its relevant path is:

```text
Ransomware recovery question
        |
        +--> hybrid encryption regime analysis
        |
        +--> AES versus RSA role separation
        |
        +--> classical versus quantum regime distinction
        |
        +--> ML-KEM / ML-DSA / SLH-DSA / HQC mapping
        |
        +--> parameter diversity versus assumption diversity
        |
        +--> crypto-agility and hybridization
        |
        v
Anthropic four-paper provenance review
```

This establishes an intellectual continuity in the TriadicFrameworks analysis, but not a causal relationship with Anthropic’s research.

Valid claim:

> The earlier TriadicFrameworks study developed a regime-aware vocabulary that can now be applied to the four papers.

Invalid without further evidence:

> The four papers derived from, copied, validated, or were influenced by TriadicFrameworks or RTT.

---

## 10. Provenance Gaps Requiring Further Inspection

### High priority

1. Extract the bibliography from each PDF.
2. Build a citation graph linking every cited work to the theorem or section that uses it.
3. Compare the printed statements with their corresponding `PaperDefs` declarations.
4. Trace each main theorem to its supporting `PaperDetails` and `proof/QL` files.
5. Record every repository-supplied substitute for a cited but unspecified algorithm.
6. Identify theorem dependencies shared across two or more papers.
7. Record the repository commit and blob identity for every artifact.
8. Separate proof verification from statement-faithfulness review.

### Medium priority

1. Separate AI discovery, AI drafting, AI formalization, human review, and external review.
2. Record which claims have been independently reproduced.
3. Track corrections, pull requests, amended statements, and changed bounds.
4. Preserve negative results and failed extension attempts where available.
5. Compare the release claims with NIST, CIRG, and independent cryptographers.

### Unresolved authorship questions

1. What constituted “discovered by” the internal Claude model?
2. Was the model given the target open problems directly?
3. Which prior papers, notes, or theorem databases were in context?
4. Which model generated the initial conjectures?
5. Which model or person selected the final four-paper organization?
6. Who verified novelty before release?
7. Who decided which departures from the printed papers were acceptable?
8. Are complete prompt and revision traces preserved internally?

---

## 11. Compact Provenance Graph

```text
Prior lattice literature
        |
        +----------------------------------------------+
        |                                              |
        v                                              v
Published theorems and open questions          Cryptographic standards
        |                                      ML-KEM / ML-DSA context
        |                                              |
        +--------------------+-------------------------+
                             |
                             v
              Internal research Claude model
                             |
                   mathematical discovery
                             |
         +-------------------+-------------------+
         |                   |                   |
         v                   v                   v
      Paper 1             Paper 2             Paper 3
         |                   |                   |
         +-------------------+-------------------+
                             |
                             v
                          Paper 4
                             |
                             v
                  AI-written Lean formalization
                             |
         +-------------------+-------------------+
         |                   |                   |
     PaperDefs          PaperDetails        proof/QL
         |                   |                   |
         +-------------------+-------------------+
                             |
                             v
                    Comparator + kernels
                             |
                             v
                  Public research artifact
                             |
            +----------------+----------------+
            |                                 |
            v                                 v
   External mathematical review        Public interpretation
            |                                 |
            v                                 v
 Reproduction / criticism / repair     RTT regime-awareness map
```

---

## 12. Provenance Judgment

### Strongly supported

- Four distinct papers exist in the released repository.
- The repository connects each paper to designated Lean definitions and proof structures.
- The project declares AI involvement in both discovery and formalization.
- The formal environment provides an inspectable verification pathway.
- The repository explicitly documents differences between printed and formal statements.
- The results are presented as asymptotic rather than practical attacks on deployed ML-KEM or ML-DSA parameters.

### Supported with qualification

- Machine checking provides strong evidence that the formal proofs establish the formal propositions.
- The four papers form a coherent research family around structured and unstructured lattice relationships.
- Paper 1 and Papers 2–4 have different security implications and should not be collapsed into a single “lattice cryptography broken” claim.

### Not established

- Complete idea-level lineage.
- Exact model contribution per result.
- Full prompt and revision provenance.
- Independent reproduction of every theorem.
- Perfect correspondence between printed text and formal statements.
- Any causal relationship between the Anthropic papers and RTT or TriadicFrameworks.
- A practical break of current ransomware encryption, ML-KEM, ML-DSA, RSA, or AES.

---

## 13. Final Regime-Aware Statement

The provenance of the four papers is best represented as a layered chain rather than a single authorship claim:

```text
prior literature
    → machine-assisted mathematical discovery
    → four printed papers
    → AI-produced formal statements and proofs
    → kernel and comparator checking
    → external review
    → public interpretation
```

Each transition changes what has been established.

Discovery is not publication.  
Publication is not formalization.  
Formalization is not semantic fidelity.  
Proof checking is not practical cryptanalysis.  
External review is not permanent consensus.  
RTT interpretation is not cryptographic evidence.

The coherent provenance record preserves every layer without collapsing one into another.

---

# Dependency Matrix: Four Lattice-Cryptography Papers

**Purpose:** Map mathematical, reduction, formal-artifact, provenance, and cross-paper dependencies across the four Anthropic lattice-cryptography papers.

**Matrix direction:** Each row **depends on, reuses, or structurally overlaps with** the column.

---

## 1. Legend

- **D** = Direct dependency explicitly documented
- **S** = Shared mathematical substrate
- **R** = Related result or reusable reduction interface
- **C** = Cryptographic consequence connection
- **I** = Interpretive relationship only
- **U** = Unresolved provenance relationship
- **—** = No direct dependency established

---

## 2. Cross-Paper Dependency Matrix

| From ↓ / To → | Paper 1 | Paper 2 | Paper 3 | Paper 4 |
|---|---:|---:|---:|---:|
| **Paper 1** | — | S | S | S |
| **Paper 2** | R | — | S | R |
| **Paper 3** | S | **D** | — | R |
| **Paper 4** | S | R | R | — |

### Primary finding

The strongest explicitly identified paper-to-paper dependency is:

**Paper 3 → Paper 2**

Paper 3 states that results from its Sections 1–4 are quoted from Paper 2.

The remaining connections should be treated primarily as mathematical, reduction, cryptographic, or infrastructural relationships rather than demonstrated proof-import dependencies.

---

# 3. Expanded Dependency Matrix

| Paper | Primary inputs | Structural mediator | Depends on solver/oracle for | Produces or establishes | Downstream consequence |
|---|---|---|---|---|---|
| **P1: Galactic quantum algorithms** | Integral lattices; module lattices; dual-lattice samples; cyclotomic module structure | Canonical filtration; dual Gaussian samples; short-vector and decomposition certificates | Sampling capabilities in classical formulations; quantum sampling implementation | Quasi-polynomial algorithms for lattice decomposition, decoding, Gaussian sampling, approximate SVP/SIVP/CVP, Module-LWE and Module-SIS variants | Changes the theoretical attack regime for selected structured lattice families |
| **P2: Search-SVP reductions** | Worst-case lattice bases; approximation parameters; success advantage | Minima filtration; smoothing filtration; independent short-vector families | SIS, SIVP, Hermite-SVP, LWE, or GapSVP depending on theorem | Reductions from SVP/SIVP/SMP/SAP/CVP to average-case or decision problems | Supplies a general filtration-recovery interface and results subsequently used by Paper 3 |
| **P3: Converse dual attack** | Gaussian-noise distinguisher; LWE solver or distinguisher; short dual vectors; SIVP solver | Fourier structure; short dual witness; critical rank; root-Hermite relationships | Gaussian distinguisher, LWE circuit, SIVP solver, or SVP solver depending on result | Distinguisher-to-dual-vector recovery; SIVP-to-LWE and LWE-to-SIVP relationships; encryption-security consequences | Converts observable distinguishing behavior into geometric witnesses and establishes parameter-bounded LWE/SIVP relationships |
| **P4: PKE from GapSVP** | Lattice basis; GapSVP instance; decision-LWE test; encryption adversary | Classical adaptive reduction; determinant and smoothing relationships | Decision-LWE distinguisher or public-key encryption adversary | GapSVP-to-decision-LWE reduction and public-key encryption security consequence | Constructs a classical derivation path from worst-case lattice hardness through decision LWE to public-key encryption |

---

# 4. Mathematical Object Dependency Matrix

| Object or capability | P1 | P2 | P3 | P4 |
|---|:---:|:---:|:---:|:---:|
| Integral lattices | ● | ● | ● | ● |
| Module lattices | **●** | ◐ | — | — |
| Dual lattice | **●** | ● | **●** | ◐ |
| Discrete Gaussian sampling | **●** | ◐ | ● | ◐ |
| Minima filtration | ● | **●** | ● | — |
| Smoothing filtration / parameter | ● | **●** | ◐ | ● |
| Short dual vectors | ● | ◐ | **●** | — |
| SVP | ● | **●** | ● | ◐ |
| SIVP | ● | **●** | **●** | — |
| CVP | ● | **●** | ● | — |
| SIS | ● | **●** | ● | — |
| Module-SIS | **●** | ● | — | — |
| LWE | ● | ● | **●** | **●** |
| Module-LWE | **●** | ◐ | — | — |
| GapSVP | — | ● | ● | **●** |
| Public-key encryption | — | — | ● | **●** |
| Quantum computation | **●** | ● | **●** | — |
| Classical adaptive reduction | — | ◐ | ◐ | **●** |

### Key

- **●** = Central
- ● = Substantial
- ◐ = Supporting or indirect
- — = Not a material focus

---

# 5. Directional Reduction Matrix

Read each entry as:

> **The row problem is reduced to or solved using the column capability.**

| Target ↓ / Available capability → | SIS | SIVP | LWE | GapSVP | Short dual vector | Noise distinguisher | Decision-LWE |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Search-SVP** | P2 | P2 | P2 quantum | P2 quantum | — | P3 indirectly | — |
| **SIVP** | P2 | P2 | P3 quantum | — | — | P3 through recovered structure | — |
| **CVP** | P2 | P2 | P3 consequence | — | — | P3 consequence | — |
| **Minima filtration** | P2 | P2 | P2/P3 | P2 | — | P3 | — |
| **Short dual vector** | — | — | P3 specialization | — | Identity | P3 quantum | — |
| **LWE secret recovery** | — | P3 | Identity | — | Dual-attack route | — | — |
| **GapSVP decision** | — | — | — | Identity | — | — | P4 classical adaptive |
| **Public-key security reduction** | — | — | P3/P4 | P4 foundation | — | — | P4 |

---

# 6. Formal-Artifact Dependency Matrix

| Artifact layer | P1 | P2 | P3 | P4 | Function |
|---|:---:|:---:|:---:|:---:|---|
| `CryptoDefs` | ● | ● | ● | ● | Shared programs, circuits, machine model, cryptographic definitions |
| `ConsistencyDefs` | ● | ● | ● | ● | Connections among machine, circuit, and complexity definitions |
| `PaperDefs.Common` | ● | ● | ● | ● | Common lattice, program, circuit, and encoding notions |
| `PaperDefs/P01` | ● | — | — | — | Main and further statements for Paper 1 |
| `PaperDefs/P02` | — | ● | **D** | — | Paper 2 definitions; selected results are reused by Paper 3 |
| `PaperDefs/P03` | — | — | ● | — | Paper 3 statements |
| `PaperDefs/P04` | — | — | — | ● | Paper 4 statements |
| `PaperDetails` | ● | ● | ● | ● | Intermediate theorems, detailed forms, remarks |
| `proof/QLStatement` | ● | ● | ● | ● | Statements concerning explicit programs |
| `proof/QL` | ● | ● | ● | ● | Mathematical and algorithmic proofs |
| `Challenge` / `Solution` | ● | ● | ● | ● | Separation of target statements from supplied proofs |
| Comparator | ● | ● | ● | ● | Correspondence checking between challenge and solution statements |
| `lake build` | ● | ● | ● | ● | Formal proof compilation |

---

# 7. Provenance Dependency Matrix

| Provenance layer | P1 | P2 | P3 | P4 | Confidence |
|---|:---:|:---:|:---:|:---:|---|
| Internal research Claude discovery | D | D | D | D | Publisher-declared |
| Printed PDF | A | A | A | A | Artifact-observable |
| AI-written formalization | D | D | D | D | Publisher-declared |
| Formal theorem statement | F | F | F | F | Machine-inspectable |
| Formal proof | F | F | F | F | Kernel-checkable |
| Printed-to-formal semantic fidelity | U | U | U | U | Requires expert comparison |
| Complete prompt and derivation history | U | U | U | U | Not publicly established |
| Independent reproduction | U | U | U | U | Must be tracked separately |
| RTT interpretation | I | I | I | I | Downstream analytical layer |

### Provenance Key

- **D** = Declared by repository/publisher
- **A** = Artifact-observable
- **F** = Formally checkable
- **U** = Unresolved
- **I** = Interpretive

---

# 8. Cross-Paper Relationship Matrix

| Relationship | Strength | Meaning |
|---|---|---|
| **P1 ↔ P2** | Structural overlap | Both use filtration-like representations and connect short-vector structure to multiple lattice problems; direct proof dependency should not be assumed |
| **P2 → P3** | **Direct** | Paper 3 explicitly identifies results taken from Paper 2 |
| **P2 ↔ P4** | Reduction overlap | Both relate GapSVP and LWE through different targets, parameters, directions, and computational regimes |
| **P3 ↔ P4** | Cryptographic overlap | Both connect LWE with cryptographic security foundations; P3 emphasizes quantum/converse relationships while P4 develops a classical adaptive reduction |
| **P1 ↔ P3** | Geometric overlap | Both recover useful lattice structure from computational capabilities, using different mechanisms |
| **P1 ↔ P4** | Regime complement | P1 examines improved algorithms against structured lattices while P4 strengthens a worst-case security foundation for LWE-based encryption |

---

# 9. Dependency Topology

The papers should **not** be modeled as a simple linear sequence:

`P1 → P2 → P3 → P4`

A more accurate representation is:

                         Shared mathematical
                         and formal substrate
                                 |
             +-------------------+-------------------+
             |                   |                   |
             v                   v                   v
      P1: Algorithms      P2: Reductions      P4: Foundation
                                 |
                                 | direct reuse
                                 v
                      P3: Converse / Equivalence

This distinction is important for provenance.

The common substrate establishes **family resemblance**.

It does not establish **derivation**.

---

# 10. Structural Layers

The dependency graph can be separated into five layers.

## Layer A: Mathematical substrate

Shared objects include:

- lattices;
- dual lattices;
- Gaussian distributions;
- short-vector problems;
- smoothing parameters;
- LWE-family problems;
- computational reductions.

These establish mathematical continuity across the collection.

---

## Layer B: Structural representations

The papers introduce or exploit representations such as:

- canonical filtration;
- minima filtration;
- smoothing filtration;
- short dual witnesses;
- independent short-vector families;
- distinguishing advantage.

These act as intermediate structures between computational capability and final theorem.

Conceptually:

`capability → structural representation → consequence`

This is one of the strongest recurring patterns across the four-paper set.

---

## Layer C: Computational regimes

The papers operate under different regimes.

### Paper 1

Primarily quantum.

### Paper 2

Classical and quantum reductions depending on theorem.

### Paper 3

Strongly quantum in its converse and equivalence results.

### Paper 4

Classical adaptive reduction.

Therefore:

`shared mathematical object ≠ shared computational regime`

Any dependency map that removes the computational regime risks producing false equivalences.

---

## Layer D: Cryptographic consequences

The cryptographic paths differ substantially.

### Paper 1

`structured lattices → improved asymptotic algorithms`

### Paper 2

`worst-case geometry → average-case / decision relationships`

### Paper 3

`distinguishing capability → geometric witness → hardness relationship`

### Paper 4

`worst-case GapSVP → decision-LWE → public-key encryption`

These represent different forms of dependency:

- attack dependency;
- reduction dependency;
- equivalence dependency;
- construction dependency.

They should not be collapsed into a generic category called "security impact."

---

# 11. Regime-Aware Dependency Matrix

| Dimension | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| Structured lattice emphasis | High | Medium/Low | Low/Medium | Low |
| Worst-case geometry | Medium | High | High | High |
| Average-case cryptographic relationship | High | High | High | High |
| Quantum dependence | High | Conditional | High | None for primary reduction |
| Classical reduction | Supporting | Yes | Supporting | Central |
| Filtration/recovered structure | Central | Central | Significant | Limited |
| Attack interpretation | Significant but bounded | Low | Medium | Low |
| Security-foundation interpretation | Secondary | High | High | Central |
| Practical deployed break established | No | No | No | No |

---

# 12. Provenance Flow

A high-level provenance path is:

Prior lattice literature
        |
        v
Mathematical definitions and known reductions
        |
        v
Internal AI-assisted discovery
        |
        +----------------+----------------+----------------+
        |                |                |                |
        v                v                v                v
       P1               P2               P3               P4
        |                |                |                |
        +----------------+----------------+----------------+
                         |
                         v
                 Formal statements
                         |
                         v
                    Lean proofs
                         |
                         v
              Kernel / comparator checks
                         |
                         v
               Published artifacts
                         |
                         v
             Independent evaluation
                         |
                         v
              RTT interpretation

---

# 13. Evidence Boundary

The matrix deliberately separates four claims:

### 1. Mathematical relationship

Two papers discuss the same or related mathematical objects.

This may establish **structural overlap**.

### 2. Formal dependency

One paper's formal artifact imports or explicitly quotes another result.

This can establish **direct dependency**.

### 3. Historical derivation

One result caused or enabled discovery of another result.

This requires historical or discovery-provenance evidence.

### 4. Interpretive relationship

RTT or another framework identifies a common regime pattern.

This establishes an **analytical relationship**, not mathematical or historical derivation.

These should remain separate.

---

# 14. Key Dependency Findings

## Finding 1: Paper 3 has the clearest direct relationship to Paper 2

The P2 → P3 relationship is stronger than the other cross-paper relationships because Paper 3 explicitly reuses results identified with Paper 2.

---

## Finding 2: Filtration is a recurring structural mediator

Across Papers 1 and 2 especially, and extending conceptually into Paper 3, a recurring method is:

`computational capability → recover structural hierarchy → solve multiple lattice problems`

This is more informative than treating each final theorem independently.

---

## Finding 3: P1 and P4 occupy different cryptographic directions

Paper 1 primarily examines what becomes more computationally accessible in a structured-lattice regime.

Paper 4 primarily examines how a worst-case hardness assumption can support a public-key construction.

Therefore:

`improved attack theory ≠ weakened foundation everywhere`

The two results can coexist without contradiction.

---

## Finding 4: Computational regime is part of the dependency

Quantum and classical relationships must remain distinct.

Removing that attribute can make a conditional reduction appear universal.

For provenance purposes, computational regime should therefore be stored as part of every dependency edge.

---

## Finding 5: Formal dependency is stronger than thematic similarity

A useful provenance hierarchy is:

`thematic overlap < shared mathematical substrate < explicit reduction < formal import/reuse`

This prevents a citation graph from accidentally becoming a causal graph.

---

# 15. Recommended Dependency Edge Schema

Each relationship in a machine-readable provenance graph should preserve at least:

- **source**
- **target**
- **dependency_type**
- **mathematical_object**
- **computational_regime**
- **parameter_regime**
- **direction**
- **evidence_type**
- **formal_reference**
- **source_reference**
- **confidence**
- **interpretive_layer**

Example conceptual record:

`P3 → P2`

with:

`dependency_type = direct_result_reuse`

rather than merely:

`P3 related-to P2`

That distinction makes the graph useful for provenance reconstruction rather than simple topic clustering.

---

# 16. RTT Dependency Interpretation

Under the declared session frame:

`rtt=1 | coherence=declared | drift=bounded | paradox=structural`

the four-paper system can be represented as:

          STRUCTURED REGIME
                 |
                 v
                P1
                 |
        changed algorithmic
            relationship
                 |
                 v
       REGIME BOUNDARY SIGNAL
                 |
                 |
     +-----------+-----------+
     |                       |
     v                       v
    P2                      P4
reduction map          foundation map
     |
     v
    P3
converse /
equivalence map

The structural paradox is:

- Paper 1 can lower confidence in selected structured-lattice asymptotics;
- Papers 2–4 can strengthen relationships supporting other lattice hardness foundations.

This is coherent when the parameter, structure, computational, and reduction regimes remain explicit.

The paradox appears primarily when those boundaries are erased.

---

# 17. Matrix Judgment

The four papers form a **dependency network**, not a four-step chain.

The strongest currently identified direct cross-paper dependency is:

`P2 → P3`

The broader collection is unified by:

- lattice geometry;
- short-vector structure;
- Gaussian behavior;
- filtration;
- LWE-family relationships;
- worst-case/average-case reductions;
- shared formal infrastructure.

The most important provenance distinction is:

**Shared structure is not evidence of direct derivation.**

A defensible dependency graph should therefore distinguish:

`shared substrate`
        from
`mathematical reduction`
        from
`formal dependency`
        from
`historical derivation`
        from
`RTT interpretation`

That separation keeps the dependency model inspectable, preserves uncertainty, and prevents structural similarity from drifting into unsupported claims of lineage.

---

<img width="1579" height="2268" alt="image" src="https://github.com/user-attachments/assets/b02036ae-1059-47a4-9706-e2eea112f47a" />
