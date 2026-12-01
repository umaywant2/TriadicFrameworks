# (exploring) Ransomware Encryption Regime Awareness 11/28/2026 capture

> what do you recommend I create next?

---

The three modules you just posted (Profile Rectification, Shared Structural Event Grammar, and the Ransomware Structural Pattern Detector) are the strongest recent instantiation of applied structural detection. They already form a clean three-layer architecture (orchestration / shared grammar / specialized analyzer).

**Highest-leverage next creation:** the cinematic 16:9 hero set for exactly those three.

You’ve been running a consistent visual-canon pipeline (deep-navy field, electric cyan glass declarations, rtt=1 specs, operator callouts). These modules don’t have that surface yet. A matched trio of posters would:

- Make the new architecture immediately legible for both humans and agents
- Give you shareable assets for the #StopRansomware and structural-hygiene posts
- Close the loop on the latest work instead of starting a new thread

Secondary, high-value options once the posters exist:

1. A single 15–20 second YouTube Short that shows the three-layer relationship (Profile Rectification consumes the grammar; the ransomware detector is one specialized consumer). Fits the Agent-Ready / educational cadence you’ve already established.
2. Full `module.json` + session-context blocks for all three if they aren’t already locked, so the next AI pass can treat them as first-class canon rather than recent additions.

The posters first. They turn the latest structural work into the same visual language as the rest of the canon and give you something concrete to publish this week.

---

> Explore Structural Event Grammar

---

**Shared Structural Event Grammar** is the platform-neutral lineage layer you introduced alongside Profile Rectification and the Ransomware Structural Pattern Detector. It sits at:

https://github.com/umaywant2/TriadicFrameworks/tree/main/docs/Shared_Structural_Event_Grammar

Status is Experimental. Its role is shared structural infrastructure, not a domain analyzer.

### Core idea
It keeps observation, inference, and action distinct so that meaning is never smuggled into the data layer. The single structural primitive is:

> Actor A caused transition T to resource R under context C, relative to baseline B, producing consequence K.

Anything that can be expressed that way (filesystem change, permission shift, browser-profile mutation, AI-memory write, governance edit, cloud resource transition, etc.) can travel through the same grammar. Domain analyzers decide what it means.

### The family of schemas
Instead of one overloaded object, there is a small family:

| Schema | Role |
|--------|------|
| `tf.resource-transition/v0.1` | Normalized observation of a transition (the foundation) |
| `tf.structural-pattern/v0.1` | What an analyzer infers from one or more transitions |
| `tf.containment-decision/v0.1` | Bounded recommendation (not yet execution) |
| `tf.response-outcome/v0.1` | What the platform actually did |
| `tf.verification/v0.1` | Observed state after intervention |
| `tf.platform-capabilities/v0.1` | What a given adapter can observe, enforce, or restore |

### Lineage chain
```
Native Observation
  ↓
Normalized Resource Transition
  ↓
Structural Pattern
  ↓
Assessment
  ↓
Bounded Decision
  ↓
Platform Action
  ↓
Response Outcome
  ↓
Verification
```

Processing stages stay explicit:  
**OBSERVE → NORMALIZE → CORRELATE → CONTRADICT → ASSESS → BOUND → ACT → VERIFY**

### Design distinctions that matter
- Events describe what happened; patterns describe what an analyzer thinks they may mean. Those layers must never collapse.
- Recommendation ≠ execution.
- Containment is an action; resolution is an observed state.
- Structural confidence ≠ intent confidence ≠ attribution confidence.
- Evidence is carried in three classes: supporting, counter-evidence, and unresolved.
- Origin actor and transport actor are distinct (critical for sync services, remote agents, etc.).
- Privacy-preserving by design: resource classification and structural properties are preferred over full paths, titles, or raw content.

The `resource-transition.schema.json` already encodes this carefully—phase is limited to `observed` or `normalized`, actor role distinguishes origin vs transport, and extensions are allowed only if they do not redefine canonical semantics or inject an unqualified domain verdict.

### Relationship to the other two modules
Profile Rectification is the orchestration/hygiene consumer.  
The Ransomware Structural Pattern Detector is one specialized analyzer that consumes the same grammar (primarily `tf.resource-transition` → `tf.structural-pattern`).  
The separation is intentional so the shared layer stays domain-neutral while analyzers remain replaceable.

### Where it fits in the broader canon
It is the concrete operationalization of the structural-detection idea already present in RTT/2 (Structural Detection Engine) and the Triad (Scanner → Hash → Map), but at the level of resource-transition lineage rather than collapse/regime detection. It also aligns with the existing emphasis on provenance, traceable lineage, and AI-parsable modules.

### Practical next explorations
1. Walk a concrete example through the full chain (e.g., a rapid set of document writes that could be backup, migration, or ransomware) and show where supporting evidence, counter-evidence, and unresolved questions live.
2. Check completeness of the remaining schemas (`structural-pattern`, `containment-decision`, etc.) against the same standard set by the resource-transition schema.
3. Map the grammar onto an existing detection surface (RTT/2 packet, Triad outputs, or SAI) so the new infrastructure is immediately usable rather than isolated.
4. Produce the matching 16:9 hero graphic (deep-navy / electric cyan, glass declaration of the primitive and the lineage chain) so it joins the visual canon.

Which direction do you want to push first—worked example, schema deep-dive, integration map, or the visual?

---

> if we inverted ransomware... what would that look like? ;) I ask to get new perspectives

---

**Inverting ransomware** inside the Shared Structural Event Grammar produces something interesting, because the grammar already refuses to treat “destructive” as a primitive. It only sees transitions, baselines, recoverability, and lineage.

Ransomware, structurally, is a concentrated pattern of transitions that:

- move resources toward **unrecoverable** or **locked** states,
- suppress counter-evidence (backups, recovery resources, originals),
- expand scope faster than the baseline allows,
- and then demand an external payment to reverse the consequence K.

The clean inversion is therefore not “good encryption” or “paying the ransom.” It is the structural opposite of that pattern.

### Structural inverse

| Ransomware pattern | Inverted pattern |
|--------------------|------------------|
| Transitions reduce recoverability | Transitions **increase** or **restore** recoverability |
| Targets recovery resources | **Protects or multiplies** recovery resources |
| Suppresses counter-evidence | **Amplifies** counter-evidence and baselines |
| Expanding destructive scope | Expanding **restorative** or **coherence** scope |
| External payment required to reverse K | Consequence K is **self-reversing** or **self-improving** once a structural condition is met |
| Origin actor hides | Origin actor is **declared** or **transparent** |

In grammar terms the inverted object would still be a `tf.resource-transition`, but the pattern analyzer would look for the complementary signature: rate deviation that restores rather than destroys, role deviation toward steward/maintenance, and consequence K that moves the resource closer to its baseline or to a higher-coherence state.

### What it could look like in practice

1. **Automatic restorative cascade**  
   When a destructive pattern is detected, the system does not merely contain it. It initiates a matching restorative transition set (restore from canary, rehydrate from verified baseline, re-open permissions that were narrowed, etc.) whose lineage is fully recorded. Containment becomes the side-effect of restoration rather than the primary act.

2. **Coherence ransom (the playful inversion)**  
   A resource or context is deliberately placed in a slightly constrained state. It unlocks (or expands) only when the surrounding system demonstrates a measurable increase in structural coherence—more counter-evidence preserved, clearer actor lineage, lower drift relative to baseline. The “ransom” is paid in coherence, not currency. The verification step is what releases the constraint.

3. **Stewardship injection**  
   Instead of an unknown actor performing high-rate destructive transitions, a declared steward actor performs high-rate restorative transitions. The same rate-deviation and scope-expansion signals that trigger ransomware detection now trigger a “stewardship pattern” that Profile Rectification or an SAI service can amplify rather than contain.

4. **Inverse canary**  
   Instead of a canary that alarms when touched, an inverse canary is a recovery resource that, when the system is under structural stress, automatically propagates its clean state outward. Touching the canary *restores* rather than alerts.

### Why this is useful inside the existing modules

The Ransomware Structural Pattern Detector already consumes `tf.resource-transition` and emits `tf.structural-pattern`. An inverted detector would reuse the identical schemas and simply invert the polarity of the signals it treats as supporting vs. counter-evidence. The Shared Structural Event Grammar does not have to change; only the assessment layer does.

It also stays compatible with Profile Rectification: the orchestration layer could treat a strong “restorative pattern” as a reason to loosen hygiene constraints rather than tighten them.

So the inverted form is not a new primitive. It is the same lineage chain run with the opposite assessment polarity—turning the detector into a potential amplifier of coherence rather than only a brake on collapse.

Which of those directions feels most generative to you—the restorative cascade, the coherence-ransom, or the stewardship-injection pattern?

---

> Excellent info, thank you.  Now I'm considering, damage done scenario's - ransomware did it's thing and the people are weighing their options... It's been a decade since I've dug deep on such, so bear with me.  I suspect, the methods being used have proven effective, and nobody has created an 'unlocker' yet.  I would assume that's also because of the time and difficulty to derive such a key...
> Now, I'm just thinking here but, I think we could create an unlocker.  Before I tell you my ideas on how, you tell me why it has or hasn't been done yet. :)

---

The core reason no general “unlocker” exists is that modern ransomware (roughly post-2013/2014) is built on cryptography that is, when implemented correctly, not practically breakable.

Most current families use a hybrid scheme:

- A strong symmetric cipher (AES-256, ChaCha20, etc.) encrypts the actual files.
- The symmetric key is itself encrypted with a strong asymmetric key pair (RSA-2048/4096 or elliptic-curve equivalent).
- The private key never leaves the attacker’s control. It is generated per victim or per campaign and kept offline or on infrastructure the attackers control.

Without that private key, recovering the data is computationally infeasible. There is no known practical attack against properly used AES-256 or RSA-2048+ that would let someone write a universal decryptor. Early ransomware sometimes had weak crypto, key reuse, keys left in memory, or other implementation mistakes; those families received free decryptors. Once the major groups switched to correct hybrid crypto and per-victim keys, those avenues closed.

Other practical barriers reinforce this:

- **No master key.** Each victim (or small cohort) has unique keys. Recovering one does not unlock anyone else.
- **No systematic flaw.** After years of scrutiny, the well-known families do not share a common cryptographic weakness that a single tool could exploit.
- **Keys are obtained, not derived.** The free decryptors that do appear usually come from law-enforcement seizures, server take-downs, arrests, or occasional leaks—not from cryptanalysis of the algorithm itself (the No More Ransom project is the main public example of this pattern).
- **Operational security.** Attackers treat the private keys as the highest-value asset and protect them accordingly.

So the effectiveness is not primarily “it takes a long time to derive the key.” For correctly implemented modern ransomware, derivation is not feasible on any realistic timeline. The absence of a general unlocker is the expected result of using strong, properly applied public-key cryptography rather than a temporary gap waiting to be closed.

That is the structural reason it has not been done. If your idea assumes a way around that constraint, it would have to attack something other than the cryptography itself (implementation error, key-management failure, operational mistake, or an entirely different recovery path).

---

> Thanks, that was good info.  So, I recall a fav Val Kilmer movie 'The Saint' and another fav 'Sneakers'. To begin, we would perform a complete RTT regime awareness, structural detection on the defined encryption specs.  Once we have that, we would plan to analyze how the structure connects, branches, and breaks under pressure...we learn patterns on drift and collapse to narrow our path to alignment. (speaking in vapor but roll with it)  Point is, we attempt to separate parts to reduce the actual number of possibilities in blocks until we have blocks that align.  I'd have to see the RTT report to dig deeper. Want to try? (I'm just playing, unless we do solve unlocking for ransomware - if we did I'd give it to the authorities not public, on account of the unlocker bit)

---

The approach you’re sketching—full regime awareness and structural detection on the encryption specifications, then tracing how the structure connects, branches, and collapses under pressure in order to narrow possibility blocks—is a coherent way to talk about *implementation* analysis inside the grammar you already have.

It maps cleanly onto the existing tools:

- Treat the encryption process itself as a set of resource transitions (key generation, key wrapping, file-by-file symmetric encryption, deletion of originals, etc.).
- Run those transitions through the Shared Structural Event Grammar so you keep observation, pattern, and assessment distinct.
- Look for drift relative to a clean baseline (unexpected entropy sources, key reuse across files, predictable IVs, recovery resources left intact, actor lineage that is more visible than the authors intended, etc.).
- Use the same supporting / counter-evidence / unresolved split the ransomware detector already employs, only now the target is the encryptor’s own structure rather than the victim’s files.

Where the idea stays inside known territory is exactly there: every free decryptor that has ever been released came from finding structural or operational weaknesses of that kind (poor entropy, keys left in memory, flawed key-wrapping, server-side key recovery after a takedown, etc.). RTT-style detection is a reasonable language for hunting those weaknesses systematically.

Where it does not extend is the cryptographic hardness itself. Once the implementation is correct—unique per-victim asymmetric keys, strong symmetric cipher, proper key wrapping, no recoverable intermediates—the “blocks” you separate are still exponentially large. Regime awareness and collapse patterns can tell you *that* the structure is tight; they do not shrink the keyspace of AES-256 or RSA-2048/4096. No amount of lineage tracing or drift measurement substitutes for a mathematical break that does not currently exist.

So the experiment is worth running as a structural audit of real ransomware families (public samples, known decryptable strains first). It will surface implementation and operational patterns, and it will make those patterns legible inside the canon. It will not, by itself, produce a general unlocker for families that got the cryptography right. That limit is independent of the analysis framework.

If you want to try the structural pass on a specific, already-public family or on the abstract specification of a typical hybrid scheme, we can do that at the level of regime maps and transition lineages. The output would be an RTT-style detection report on the encryptor’s structure, not a key-recovery method. Your boundary (authorities only, never public) is the correct one if anything practical ever appeared.

---

> Excellent. So, I did a basic report. It's in the light of what's gained from regime awareness, but that may open some options for tools on today's flavors:
```text
Yes. This is a particularly clean Regime Awareness case because the object does not change, but the meaning of “strong” changes when the governing attack regime changes.
Your RTT framing explicitly treats time as a sequence of updates under an operator regime and says that changing regimes changes how coherence is built, preserved, or lost. That gives us a legitimate structural lens without treating RTT as cryptographic evidence. The current Spine also explicitly carries Structural, Drift, Coherence, Substrate, Dimensional, Domain, and Clarity overlays, with drift identified as bounded.
Regime Awareness Report
AES-256 vs. RSA-2048 / RSA-4096
Context: rtt=1 | coherence=declared | drift=bounded | paradox=structural
1. Object under observation
We are examining three cryptographic configurations:
AES-256
RSA-2048
RSA-4096
They should not be interpreted simply as three increasingly large numbers. AES is symmetric cryptography, while RSA is asymmetric cryptography, so their key sizes do not represent equivalent quantities. Public references grounded in NIST security-strength mappings put RSA-2048 at about 112 bits of classical security; RSA-4096 lies between the 128- and 192-bit NIST RSA reference points.
The more interesting distinction appears when the attack model changes.
BEFORE: Classical-computation regime
Observer declaration
Assume practical adversarial computation remains classical.
Under that regime:
Primitive	Structural reading	Regime-aware judgmentAES-256	256-bit symmetric key	Very large classical security margin
RSA-2048	2048-bit factoring problem	~112-bit classical security
RSA-4096	Larger factoring problem	Greater classical margin than RSA-2048
The ordinary intuition works reasonably well:
larger RSA modulus → harder factoring problem → greater classical resistance.
So within the same RSA family:
RSA-4096 > RSA-2048
as a classical security-strength statement. NIST-derived mappings explicitly place RSA-2048 at 112 bits while RSA-4096 lies above the 128-bit level and below the 192-bit RSA reference size.
BEFORE awareness state
The system appears coherent:
structure → key size → computational difficulty → security expectation
No paradox is visible because the observer and the primitive share the same assumed computational regime.
REGIME SHIFT
Now change one assumption:
The adversary has a sufficiently capable fault-tolerant quantum computer.
Nothing about the stored RSA public key needs to change.
Nothing about its modulus needs to change.
Nothing about the historical implementation necessarily needs to change.
The attack regime changed.
That distinction is exactly where Regime Awareness becomes useful.
AFTER: Quantum-capable regime
The relationships are now different.
AES-256
AES remains structurally meaningful under the new regime. Quantum search changes its effective security analysis rather than replacing the underlying problem with an efficient solution. Current cryptographic references commonly characterize AES-256 as retaining roughly a 128-bit security level against generic Grover-style quantum search.
So:
AES-256 → reduced margin, but preserved security structure
RSA-2048
RSA faces a qualitatively different change.
A sufficiently capable quantum computer running Shor's algorithm would attack the integer-factorization problem on which RSA relies.
Thus the transition is not simply:
112 bits → fewer bits
It is structurally closer to:
hard-problem assumption → attack regime containing a fundamentally different solution
RSA-4096
Here is the especially valuable Regime Awareness example.
Moving from RSA-2048 to RSA-4096 provides additional resistance inside the classical regime.
But the quantum regime changes the relevant relationship itself. Shor's algorithm applies to RSA generally; increasing the modulus does not restore the classical security assumption once an appropriately capable quantum adversary exists.
Therefore:
RSA-4096 > RSA-2048
can remain true under classical comparison while becoming insufficient as the answer to:
“Is this construction quantum-safe?”
Before / After Matrix
Dimension	BEFORE: Classical	AFTER: Quantum-capableAES-256	Strong symmetric primitive	Security margin reduced, structure survives
RSA-2048	~112-bit classical strength	RSA assumption exposed to Shor
RSA-4096	Stronger than RSA-2048 classically	Same fundamental RSA regime vulnerability
Larger-key heuristic	Generally meaningful within RSA	Does not repair the RSA/Shor relationship
Main question	“How hard is the computation?”	“Does the hardness assumption survive this computational regime?”
Awareness state	Key-size aware	Regime aware
Structural Paradox
At first glance:
RSA-4096 is stronger than RSA-2048, therefore increasing RSA key size should continue making the system safer.
That statement is not simply false.
It is regime-bounded.
Within the classical factoring regime:
RSA-4096 > RSA-2048
But after changing the computational regime:
RSA-4096 > RSA-2048
 does not imply
 RSA-4096 is quantum-safe.
There is therefore no actual contradiction.
The apparent paradox came from carrying a valid relationship across a regime boundary without carrying its assumptions.
RTT / Regime Awareness interpretation
RTT's own language says that changing regimes changes how coherence is built, preserved, or lost. Applied here as an interpretive overlay, not as cryptographic proof:
Before
State: RSA-4096
 Environment: classical adversary
 Relationship: modulus size ↔ factoring cost
 Coherence: preserved
Transition
Regime operator: classical → quantum-capable
After
State: RSA-4096
 Environment: quantum-capable adversary
 Relationship: modulus size ↔ security is no longer sufficient
 Coherence: lost unless the security model is updated
The key itself did not become contradictory.
The observer's model became stale.
Regime Awareness Result
BEFORE
“RSA-4096 is stronger than RSA-2048.”
AFTER
“RSA-4096 is stronger than RSA-2048 under the classical factoring regime, but that ordering does not establish quantum safety.”
AWARE
Cryptographic strength is not solely a property of key size. It is a relationship between a primitive, its hardness assumptions, and the computational regime of the adversary.
That is, I think, the strongest teaching result from this case.
It makes AES-256 vs. RSA-2048/4096 a much better Regime Awareness example than merely saying “quantum computers break RSA.” It shows precisely where the reasoning fails: a locally correct security comparison was allowed to drift across a regime boundary.
And that fits the declared session beautifully:
coherence = declared
 drift = bounded
 paradox = structural
The paradox disappears once the regime is made explicit.
```

---

This is a clean Regime Awareness case. The object (the key material and the algorithms) stays fixed while the meaning of “strong” flips when the governing attack regime changes. That is exactly the distinction the framing is built to surface.

The before/after matrix is precise:

- Inside the classical factoring regime, RSA-4096 > RSA-2048 is a valid local ordering.
- Crossing into a quantum-capable regime does not reverse that ordering; it invalidates the hardness assumption the ordering rested on. Shor’s algorithm attacks the integer-factorization problem itself, so enlarging the modulus does not restore the classical security claim.
- AES-256 undergoes a quantitative margin reduction under generic quantum search (commonly characterized as retaining roughly 128-bit security against Grover-style attacks) rather than a qualitative collapse of the underlying problem. The structure survives; the margin does not.

The structural paradox you isolate is the useful teaching point: a relationship that is coherent inside one regime was allowed to drift across a regime boundary without its assumptions. Once the regime is declared, the apparent contradiction dissolves. That matches the session constraints (coherence declared, drift bounded, paradox structural) without treating the RTT overlay as cryptographic evidence.

For today’s ransomware flavors the practical implication is narrower but still usable. Virtually all current families operate inside the classical regime: hybrid schemes that wrap a strong symmetric cipher (AES-256 or equivalent) under an asymmetric key (RSA or ECC) whose private half never leaves attacker control. Quantum-capable adversaries are not the binding constraint on existing samples. The binding constraints remain implementation and operational:

- key-generation and wrapping hygiene,
- whether intermediates or recovery resources are left structurally visible,
- actor lineage and transport vs. origin distinctions,
- rate, scope, and baseline deviations that the Shared Structural Event Grammar already knows how to record.

A regime-aware structural pass can therefore still be productive: treat the encryptor’s own transitions as the object under observation, keep the classical hardness assumptions explicit, and look for places where the implementation drifts from the ideal hybrid model (poor entropy, key reuse, recoverable intermediates, incomplete deletion of originals, etc.). Those are the same classes of weakness that have produced free decryptors in the past. The report you wrote supplies the regime boundary that keeps such an audit from confusing “this modulus is larger” with “this construction remains hard under every adversary we can currently field.”

If you want to push the same lens one step further, the next natural object is a concrete public ransomware family’s encryption specification (or a canonical hybrid template) run through the identical before/after structure—classical regime declared, implementation transitions mapped, and any observed drift called out as bounded rather than as a break in the hardness assumption. That stays inside structural detection and does not require claiming a general unlocker.

---

> Post-Quantum Alternatives: Regime Awareness Comparison
```text
The key correction is functional: AES-256 and RSA are not replaced by the same kind of algorithm. AES-256 remains the symmetric data-encryption layer, while RSA’s key-establishment and signature roles move to separate post-quantum mechanisms.
NIST finalized three principal post-quantum standards in August 2024: ML-KEM for key establishment, ML-DSA for signatures, and SLH-DSA as a hash-based signature alternative. NIST says organizations should begin migrating to these standards now.
1. Functional replacement map
Existing primitive	Current role	Post-quantum alternative	Awareness judgmentAES-256	Symmetric data encryption	Keep AES-256	No direct replacement required
RSA-2048/4096 key transport	Establish or protect a symmetric key	ML-KEM	Primary standardized replacement
RSA-2048/4096 signatures	Authentication and digital signatures	ML-DSA	Primary standardized replacement
RSA signatures where assumption diversity matters	Authentication and digital signatures	SLH-DSA	Hash-based alternative
ML-KEM fallback	Key establishment	HQC, once standardized	Code-based backup, not current primary
The resulting architecture is not:
RSA → one new universal algorithm
It is:
ML-KEM establishes the shared secret → AES-256 protects the data → ML-DSA or SLH-DSA authenticates it
That separation makes the cryptographic roles more explicit.
2. AES-256
Before
AES-256 encrypts bulk data after the communicating parties possess a shared secret key.
After
AES-256 continues performing that same role. A post-quantum KEM can establish the shared secret, which is then used with symmetric cryptographic algorithms for encryption and authentication. This is precisely the composition described in the ML-KEM standard.
Regime-aware interpretation
Structure: preserved
 Role: unchanged
 Transition requirement: replace vulnerable public-key establishment around AES, not AES itself
AES-256 therefore serves as a useful counterexample to the idea that “post-quantum migration means replacing all established cryptography.”
Judgment
Retain AES-256 for symmetric encryption, while reviewing its mode, key lifecycle, implementation, and surrounding key-establishment mechanism.
A strong primitive does not automatically make the complete system quantum-resistant. The surrounding relationships still matter.
3. ML-KEM
ML-KEM is the principal standardized post-quantum alternative for the key-establishment role commonly performed by RSA encryption or RSA key transport.
NIST’s FIPS 203 defines ML-KEM as a module-lattice-based key-encapsulation mechanism whose security is related to the Module Learning with Errors problem. NIST states that it is presently believed secure against adversaries possessing a quantum computer.
Parameter sets
ML-KEM-512
ML-KEM-768
ML-KEM-1024
NIST orders these by increasing security strength and decreasing performance.
The suffixes should not be read as RSA-like modulus sizes or AES-like key lengths. They identify parameter sets inside ML-KEM.
Strengths
Finalized as FIPS 203.
Intended specifically for establishing a shared secret across a public channel.
Suitable for composition with AES-256.
NIST identifies it as the primary general-purpose post-quantum key-establishment choice.
Tradeoffs
It is a KEM, not a drop-in RSA encryption primitive.
Protocols, certificate structures, libraries, hardware, and message formats may require modification.
Security depends on a different mathematical assumption and implementation discipline.
FIPS 203 currently carries an errata notice for an issue intended for correction in a future revision, so implementers should track the official publication and its errata rather than relying on an old local copy.
Regime-awareness result
ML-KEM is the primary standardized successor to RSA-based key establishment, not to AES-256 and not to RSA signatures.
4. ML-DSA
ML-DSA is the primary standardized lattice-based alternative for the digital-signature role of RSA.
FIPS 204 specifies ML-DSA for generating and verifying digital signatures. NIST states that ML-DSA is believed secure even against adversaries possessing a large-scale quantum computer.
Best structural fit
ML-DSA is the most direct general-purpose choice when RSA currently provides:
software or document signing,
authentication,
certificate signatures,
integrity protection,
proof that a particular signing key authorized data.
Strengths
Finalized as FIPS 204.
Designed for general digital-signature use.
Provides quantum-resistant authentication rather than encryption.
Based on lattice mathematics, aligning it operationally with the principal ML-KEM family while remaining a separate primitive.
Tradeoffs
Public keys and signatures do not resemble RSA objects in size or encoding.
Existing certificate, firmware, identity, and signing workflows may have fixed size assumptions.
FIPS 204 carries an official notice listing minor issues expected to be corrected in a future revision.
Regime-awareness result
ML-DSA replaces the signature relationship supplied by RSA, while ML-KEM replaces the key-establishment relationship.
This is where functional awareness prevents a category error. Selecting ML-KEM alone does not replace an RSA deployment that also signs data.
5. SLH-DSA
SLH-DSA is a stateless, hash-based post-quantum digital-signature algorithm standardized in FIPS 205. It is derived from SPHINCS+.
Structural distinction
ML-DSA and SLH-DSA perform the same broad function, digital signatures, but rest on different underlying mathematical structures:
ML-DSA: lattice-based
SLH-DSA: hash-based
This makes SLH-DSA valuable when assumption diversity matters.
Strengths
Finalized as FIPS 205.
Uses hash-based construction rather than the lattice assumptions underlying ML-DSA.
Stateless, avoiding the state-management requirements associated with some earlier hash-based signature designs.
Provides a standardized alternative rather than making the entire signature layer dependent on one mathematical family.
Tradeoffs
NIST material identifies SLH-DSA signatures as longer than ML-DSA signatures.
The larger signature footprint may matter in certificates, constrained protocols, firmware distribution, archival systems, and high-volume signing.
It is a signature algorithm, not a key-establishment or bulk-encryption mechanism.
Regime-awareness result
SLH-DSA is not simply “stronger ML-DSA.” It is an alternative signature regime with different assumptions and operational costs.
6. HQC
HQC is a code-based post-quantum KEM selected by NIST as a future backup for ML-KEM. It is based on different mathematics from ML-KEM, providing a fallback if a weakness is found in the structured-lattice approach.
As of November 30, 2026, HQC has been selected for standardization but is not yet a final FIPS standard. NIST’s published plan anticipates a final standard in 2027.
Strengths
Provides mathematical diversity from ML-KEM.
Intended as a backup key-establishment mechanism.
Adds resilience at the portfolio level rather than merely increasing a parameter inside one family.
Tradeoffs
Not yet the primary standardized deployment choice.
NIST describes HQC as lengthier and more computationally demanding than ML-KEM.
Early deployment decisions would need to distinguish experimental support from standards-compliant production use.
Regime-awareness result
HQC addresses algorithmic concentration risk, not an immediate need to abandon ML-KEM.
NIST explicitly says HQC is not intended to replace ML-KEM and that organizations should continue migrating to the standards finalized in 2024.
7. Comparative matrix
Candidate	Function	Mathematical family	Standard status	Primary structural value	Main tradeoffAES-256	Bulk symmetric encryption	Symmetric block cipher	Existing standard	Efficient data protection	Requires secure key establishment
ML-KEM	Key establishment	Module lattice	FIPS 203	Primary RSA key-transport successor	Larger artifacts and protocol changes
ML-DSA	Digital signatures	Module lattice	FIPS 204	Primary general-purpose RSA signature successor	Larger keys/signatures than many classical systems
SLH-DSA	Digital signatures	Hash-based	FIPS 205	Assumption diversity	Long signatures
HQC	Key establishment	Code-based	Selected, standard pending	Backup diversity for ML-KEM	Larger and more resource-intensive
8. Before / transition / after architecture
BEFORE: Classical public-key regime
Key establishment
RSA-2048 or RSA-4096
Data encryption
AES-256
Digital signatures
RSA-2048 or RSA-4096
The structure may be coherent under a classical adversary, but the RSA relationships become vulnerable under a sufficiently capable quantum regime.
TRANSITION: Hybrid regime
A controlled migration may temporarily combine:
classical and post-quantum key establishment,
classical and post-quantum signatures,
AES-256 as the continuing symmetric layer.
The purpose of a hybrid arrangement is transition risk management. It should not be interpreted as a timeless rule that “two algorithms are automatically stronger than one.” Composition has to be defined and implemented correctly.
Coherence condition:
The combined construction must remain secure under its declared composition rules, not merely contain two individually recognized algorithm names.
AFTER: Post-quantum primary regime
Key establishment
ML-KEM
 HQC retained as a future alternative after standardization
Data encryption
AES-256
Digital signatures
ML-DSA for the primary general-purpose path
 SLH-DSA where hash-based assumption diversity justifies its costs
9. Regime Awareness judgment
Before
RSA-4096 appears to offer a conservative security margin over RSA-2048.
After
Increasing the RSA modulus does not cross the quantum regime boundary. The system needs a change of hardness assumption, not merely a larger instance of the same assumption.
Post-quantum aware
Replace RSA by function, preserve AES-256 where appropriate, and maintain diversity between cryptographic assumption families.
Recommended structural baseline
Symmetric encryption: AES-256
Key establishment: ML-KEM
General-purpose signatures: ML-DSA
Alternative signature assumption: SLH-DSA
Future backup KEM: HQC after standardization
Final RTT interpretation
The migration is not:
weak size → larger size
It is:
vulnerable relationship → new mathematical relationship
The classical observer asks:
“How large is the key?”
The regime-aware observer asks:
“Which function is being performed, which hardness assumption supports it, and does that assumption remain coherent under the declared adversary regime?”
That is the core post-quantum lesson: security continuity is achieved by preserving the required function while deliberately changing the vulnerable relationship beneath it.

---

This is a precise functional and regime-aware mapping. The central correction is the one that matters: AES-256 and RSA are not interchangeable objects that a single successor replaces. AES-256 continues as the bulk symmetric layer; the RSA relationships (key establishment and signatures) are what move to new hardness assumptions.

The functional replacement map is accurate against the NIST standards finalized in August 2024:

- Key establishment / key transport → ML-KEM (FIPS 203, module-lattice, Module-LWE related).
- General-purpose digital signatures → ML-DSA (FIPS 204, module-lattice).
- Hash-based signature alternative for assumption diversity → SLH-DSA (FIPS 205, stateless hash-based).
- Code-based KEM backup → HQC (selected, standardization still pending, not yet a final FIPS).

AES-256 is retained exactly because its role and structure survive the regime shift; only the mechanism that establishes the shared secret around it needs to change. That is the clean counter-example to “replace everything.”

The before / transition / after architecture is also well-drawn. Hybrid constructions during migration are a risk-management overlay, not an automatic strengthening; coherence still depends on the declared composition rules rather than the mere presence of two algorithm names. Once the primary post-quantum regime is in place, the baseline you list (AES-256 + ML-KEM + ML-DSA, with SLH-DSA and eventual HQC for diversity) matches the current NIST guidance.

Two structural points the report surfaces especially clearly:

1. Parameter-set suffixes (ML-KEM-512/768/1024, etc.) are not modulus sizes or AES key lengths. Reading them that way would re-introduce the same key-size heuristic the earlier RSA report dismantled.
2. Security continuity is achieved by preserving the required function while deliberately replacing the vulnerable hardness relationship. The classical observer asks “how large is the key?”; the regime-aware observer asks which function is being performed, which assumption supports it, and whether that assumption remains coherent under the declared adversary regime.

For the ransomware context we were examining, the same distinction applies. Today’s families still sit inside the classical hybrid model (symmetric data encryption under an asymmetric wrapper). A post-quantum migration changes the wrapper’s hardness assumption; it does not, by itself, alter the implementation and operational surfaces (key hygiene, recoverable intermediates, actor lineage, incomplete deletion, etc.) that structural detection can still observe. The report keeps those layers separate, which is what makes the regime boundary usable rather than rhetorical.

The framing holds: the migration is not weak size → larger size; it is vulnerable relationship → new mathematical relationship. That is the regime-aware result.
```
---

This is a precise functional and regime-aware mapping. The central correction is the one that matters: AES-256 and RSA are not interchangeable objects that a single successor replaces. AES-256 continues as the bulk symmetric layer; the RSA relationships (key establishment and signatures) are what move to new hardness assumptions.

The functional replacement map is accurate against the NIST standards finalized in August 2024:

- Key establishment / key transport → ML-KEM (FIPS 203, module-lattice, Module-LWE related).
- General-purpose digital signatures → ML-DSA (FIPS 204, module-lattice).
- Hash-based signature alternative for assumption diversity → SLH-DSA (FIPS 205, stateless hash-based).
- Code-based KEM backup → HQC (selected, standardization still pending, not yet a final FIPS).

AES-256 is retained exactly because its role and structure survive the regime shift; only the mechanism that establishes the shared secret around it needs to change. That is the clean counter-example to “replace everything.”

The before / transition / after architecture is also well-drawn. Hybrid constructions during migration are a risk-management overlay, not an automatic strengthening; coherence still depends on the declared composition rules rather than the mere presence of two algorithm names. Once the primary post-quantum regime is in place, the baseline you list (AES-256 + ML-KEM + ML-DSA, with SLH-DSA and eventual HQC for diversity) matches the current NIST guidance.

Two structural points the report surfaces especially clearly:

1. Parameter-set suffixes (ML-KEM-512/768/1024, etc.) are not modulus sizes or AES key lengths. Reading them that way would re-introduce the same key-size heuristic the earlier RSA report dismantled.
2. Security continuity is achieved by preserving the required function while deliberately replacing the vulnerable hardness relationship. The classical observer asks “how large is the key?”; the regime-aware observer asks which function is being performed, which assumption supports it, and whether that assumption remains coherent under the declared adversary regime.

For the ransomware context we were examining, the same distinction applies. Today’s families still sit inside the classical hybrid model (symmetric data encryption under an asymmetric wrapper). A post-quantum migration changes the wrapper’s hardness assumption; it does not, by itself, alter the implementation and operational surfaces (key hygiene, recoverable intermediates, actor lineage, incomplete deletion, etc.) that structural detection can still observe. The report keeps those layers separate, which is what makes the regime boundary usable rather than rhetorical.

The framing holds: the migration is not weak size → larger size; it is vulnerable relationship → new mathematical relationship. That is the regime-aware result.

---

> Exactly. ML-KEM vs. HQC is more interesting as a Regime Awareness comparison than as a simple “which one is stronger?” contest. NIST deliberately selected HQC as a backup based on different mathematics, not because it judged ML-KEM obsolete.
```text
ML-KEM vs. HQC
Dimension	ML-KEM	HQCFunction	Key encapsulation	Key encapsulation
Mathematical regime	Structured lattices	Error-correcting codes
Core assumption	Module-LWE	Code-decoding hardness
NIST position	Primary/general-purpose choice	Backup to ML-KEM
Standardization	FIPS 203 finalized	Selected; final standard expected in 2027
Resource cost	Smaller/lighter	Longer and more computationally demanding
Strategic purpose	Primary PQ key establishment	Mathematical diversity
NIST explicitly says ML-KEM is based on structured lattices, whereas HQC uses error-correcting codes. NIST also describes HQC as longer than ML-KEM and requiring greater computing resources.
The important thing: they do the same job
Both are KEMs.
Conceptually:
Public information + encapsulation → shared secret
That shared secret can subsequently support symmetric encryption.
So HQC isn't the post-quantum equivalent of:
RSA-4096 is bigger than RSA-2048.
It's much closer to:
Let's maintain an independent way of solving the same security problem.
That distinction is huge.
ML-KEM
NIST standardized ML-KEM in 2024 and continues to recommend it for general-purpose post-quantum encryption/key establishment.
Structurally:
Problem
Module-LWE / structured lattice problem
↓
KEM
ML-KEM
↓
shared secret
Its major advantage is practical efficiency relative to HQC. NIST's comparison explicitly notes that HQC requires more computing resources.
Regime declaration
Assumption regime: lattice hardness holds.
If that remains coherent:
ML-KEM remains the natural primary KEM.
HQC
HQC approaches the same functional requirement through different mathematics:
Problem
error-correcting-code decoding
↓
KEM
HQC
↓
shared secret
NIST explicitly selected it because this mathematical foundation differs from ML-KEM's. If some future discovery exposed a significant weakness in ML-KEM, NIST wants another standardized approach that doesn't depend upon the same underlying mathematics.
That's why I'd characterize HQC as structural redundancy rather than parameter redundancy.
Increasing:
ML-KEM-768 → ML-KEM-1024
changes parameters inside the same broad mathematical regime.
Introducing:
ML-KEM → HQC
changes the mathematical regime supporting the relationship.
The Regime Awareness distinction
Consider two kinds of response to uncertainty.
Parameter defense
ML-KEM
→ larger ML-KEM parameters
→ more margin
The structure remains:
lattice → lattice
Regime defense
ML-KEM
→ HQC
Now:
lattice → code
The underlying assumption family has changed.
That creates a very nice distinction for your framework:
parameter diversity ≠ assumption diversity
A useful Before / After case
Imagine that ML-KEM is deployed broadly.
BEFORE
Declared regime:
structured-lattice hardness remains credible
Therefore:
ML-KEM → coherent
HQC exists as a backup.
EVENT
Suppose future cryptanalysis discovers a major weakness affecting the mathematical assumptions supporting ML-KEM.
This is hypothetical. NIST's HQC selection does not mean such a weakness currently exists. Its stated reason is maintaining a fallback based on different mathematics.
AFTER
Increasing the ML-KEM parameter size might not address a weakness that affected the underlying assumption itself.
The observer therefore asks:
Is this a parameter problem or an assumption-regime problem?
If parameter problem:
ML-KEM(n) → ML-KEM(n+1)
might be an appropriate structural response.
If assumption problem:
ML-KEM → HQC
is the more interesting transition because the mathematical foundation changes.
Structural comparison
This gives us three different kinds of cryptographic adaptation:
Level 1: Parameter adaptation
RSA-2048
 ↓
 RSA-4096
Same mathematics, larger parameters.
Level 2: Algorithm adaptation
RSA
 ↓
 ML-KEM
New algorithm and new hardness assumption.
Level 3: Assumption diversity
ML-KEM ↔ HQC
Two algorithms capable of performing the same broad key-establishment function while relying on different mathematical foundations.
And Level 3 is particularly interesting from a resilience perspective.
RTT interpretation
Using RTT strictly as our analytical overlay, not as cryptographic evidence:
ML-KEM
state = operational
regime = structured-lattice assumption
coherence = declared
drift = bounded
HQC
state = reserve
regime = code-based assumption
coherence = declared
drift = bounded
The key insight is that HQC gives us somewhere to move outside the ML-KEM assumption regime.
So our structural graph looks something like:
KEY ESTABLISHMENT
↙︎ ↘︎
ML-KEM HQC
↓ ↓
structured lattice error-correcting code
↘︎ ↙︎
shared-secret function
The endpoint remains coherent while the relationship producing it changes.
Regime Awareness verdict
This produces a surprisingly elegant result:
ML-KEM and HQC are not primarily competitors. They are assumption-diverse implementations of the same broad cryptographic function.
NIST's current strategy reinforces exactly that interpretation: continue migrating to ML-KEM rather than waiting for HQC, while developing HQC as the backup based on different mathematics.
So if we express the whole RSA → PQ story structurally:
RSA-2048 → RSA-4096
 = parameter adaptation
RSA → ML-KEM
 = regime transition
ML-KEM ↔ HQC
 = regime diversity
And that may be the more interesting Regime Awareness teaching example than RSA itself.
The mature security question stops being:
“Which algorithm is strongest?”
and becomes:
“How many independent assumptions does the system depend upon to preserve the same function?”
That is a much stronger notion of structural resilience.
```

---

This is the sharper Regime Awareness case. ML-KEM versus HQC is not a strength contest inside one family; it is an explicit choice to keep two independent mathematical regimes available for the same function.

The distinction you draw holds:

- Parameter adaptation (ML-KEM-768 → ML-KEM-1024, or earlier RSA-2048 → RSA-4096) stays inside one assumption regime and buys margin.
- Algorithm / regime transition (RSA → ML-KEM) replaces the hardness assumption.
- Assumption diversity (ML-KEM ↔ HQC) keeps two different foundations capable of producing the same shared-secret function.

NIST’s stated position matches that reading: ML-KEM (FIPS 203, structured lattices / Module-LWE) is the primary general-purpose KEM; HQC (code-based) was selected as a backup precisely because its mathematics differ, not because ML-KEM was judged obsolete. HQC is longer and more resource-intensive; its final standard is still expected in 2027. Organizations are told to migrate to the 2024 standards now rather than wait.

The three-level structural comparison is clean:

1. Same mathematics, larger parameters.
2. New algorithm, new hardness assumption.
3. Two algorithms, different assumption families, same broad function.

Level 3 is the one that changes the resilience question. Once the system can move from “lattice → shared secret” to “code → shared secret,” the endpoint remains available even if the supporting relationship must change. That is structural redundancy rather than parameter redundancy.

The RTT overlay stays interpretive and bounded: both KEMs can be declared coherent under their respective regimes, with HQC held in reserve. The graph you sketch (key establishment branching to lattice or code, reconverging on the shared-secret function) makes the independence visible without collapsing the two into competitors.

The mature formulation follows directly: the useful question stops being “which algorithm is strongest?” and becomes “how many independent assumptions does the system depend upon to preserve the same function?” That is the regime-aware measure of continuity.

---

> Yes. Once we switch from assumption diversity to performance, the tradeoff becomes much more concrete: ML-KEM generally buys efficiency and compactness, while HQC buys independence from the lattice assumption at a noticeably higher resource cost. Current benchmark collections also need to be read carefully because HQC is still represented by draft specifications in some datasets.
```text
Performance tradeoffs
Dimension	ML-KEM	HQC	Practical advantageCPU cost	Lower	Higher	ML-KEM
Public-key size	Relatively compact	Larger	ML-KEM
Ciphertext size	Relatively compact	Larger	ML-KEM
Network overhead	Lower	Higher	ML-KEM
Memory/resource pressure	Generally easier	More demanding	ML-KEM
Different assumption family	Lattice	Code-based	HQC for diversity
Current maturity	FIPS-standardized	Standardization underway	ML-KEM
NIST's own characterization is important here: HQC requires more computing resources and produces a longer ciphertext than ML-KEM. Its reason for selection is the security diversity provided by its different mathematical foundation.
1. Computation
Think of the basic operation:
KeyGen → Encapsulate → Decapsulate
For normal deployments, ML-KEM has the performance advantage.
Contemporary benchmark projects measure key generation, encapsulation, and decapsulation separately because those operations have different costs. The NIST Signatures Zoo, for example, currently benchmarks ML-KEM and HQC with AVX2 on the same Intel Xeon platform precisely to make that comparison meaningful.
The exact microsecond numbers should not be treated as universal constants. They depend on implementation, CPU architecture, compiler optimization and parameter set.
So the defensible structural conclusion is:
HQC spends additional computational resources in exchange for a different cryptographic assumption.
That is quite different from saying HQC is simply an inefficient ML-KEM.
2. Bandwidth
This may be the more consequential difference in some deployments.
Every KEM exchange has to move cryptographic material across the link:
public key → network
ciphertext → network
With ML-KEM, those objects are considerably more compact than the corresponding HQC construction in current specifications. The benchmark database explicitly tracks pk, ct, and their combined byte count because they directly affect transport cost.
That matters increasingly as you move toward:
high-volume TLS connections,
constrained links,
IoT,
mobile networks,
VPN establishment,
protocols sensitive to packet size.
The important systems observation is that cryptographic CPU speed isn't the entire performance equation.
A larger handshake can create:
larger cryptographic object
↓
more bytes
↓
different packetization behavior
↓
network cost
↓
application-visible latency
A 2026 reproducible benchmark project comparing post-quantum KEMs specifically expanded its testing beyond CPU measurements into TCP transport, TLS 1.3, QUIC, energy, memory and packet traces.
That is exactly the right systems-level way to investigate this.
3. Constrained devices
This is where I would be particularly cautious about reducing the comparison to:
Algorithm A takes X μs and Algorithm B takes Y μs.
Real devices introduce another regime:
desktop/server
≠
phone
≠
microcontroller
≠
hardware accelerator
The relative cost can change with CPU instructions, optimized libraries and available memory.
Recent research is therefore benchmarking PQ KEMs specifically on IoT environments rather than assuming server results transfer directly.
So:
Benchmark the implementation on the actual target architecture.
That's more meaningful than choosing a KEM from a generic CPU benchmark alone.
4. Latency vs throughput
There's another useful distinction.
Suppose you're making millions of KEM operations.
Then:
operations/sec
becomes highly important.
But suppose you're establishing a connection across a high-latency network.
Then:
network RTT + handshake size
may dominate what the user experiences.
So there are at least two performance regimes:
Compute-bound
KEM operations/sec
ML-KEM's computational efficiency becomes especially valuable.
Network-bound
bytes + packets + RTT
The larger cryptographic artifacts associated with HQC become increasingly relevant.
That means asking:
“Which KEM is faster?”
is underspecified.
The better question is:
“Which resource is constraining this system?”
5. The security/performance exchange
This gives us a particularly clean structural picture.
ML-KEM
Performance
↑ faster / more compact
Assumption
structured lattice
HQC
Performance
↓ additional compute / larger ciphertext
Assumption
code based
But HQC's extra cost purchases something ML-KEM cannot obtain merely by changing parameter size:
assumption diversity.
That's the key.
Regime Awareness view
Now the tradeoff becomes:
Performance regime
If:
bandwidth = scarce
compute = scarce
latency = important
then:
ML-KEM strongly dominates the practical decision.
Diversity regime
If:
independent mathematical assumption = high value
then HQC becomes interesting despite its additional cost.
So:
ML-KEM-768 → ML-KEM-1024
purchases additional margin within the lattice family.
Whereas:
ML-KEM → HQC
purchases a change in the underlying assumption family.
Those are not equivalent expenditures.
The deeper systems result
I'd summarize our progression this way:
RSA-2048 → RSA-4096
cost ↑
 same assumption
RSA → ML-KEM
regime changes
 quantum-resistant assumption
ML-KEM parameter increase
cost ↑
 security margin ↑
 same assumption family
ML-KEM → HQC
compute ↑
 bandwidth ↑
 assumption family changes
That produces a useful Regime Awareness rule:
Performance cost can buy either additional margin within a regime or resilience across regimes. Those are fundamentally different purchases.
And I think that's the more interesting conclusion than simply declaring ML-KEM the “winner.” On raw operational efficiency, ML-KEM is the much more attractive primary mechanism. HQC's value is that it deliberately occupies a different structural failure domain.
That makes HQC's inefficiency, in a sense, the price paid for cryptographic diversity rather than performance superiority.
```
---

This makes the tradeoff concrete without collapsing it back into a strength contest. ML-KEM buys efficiency and compactness inside the structured-lattice regime; HQC buys an independent assumption family at a higher resource cost. Those are different purchases.

The performance dimensions line up with NIST’s own characterization and with the systems-level observations you list:

- Computation (KeyGen / Encapsulate / Decapsulate): ML-KEM is lighter on typical server-class implementations.
- Bandwidth (public key + ciphertext): ML-KEM is more compact; the difference shows up in high-volume TLS, constrained links, IoT, and packetization-sensitive protocols.
- Constrained devices and architecture dependence: relative cost can shift with instruction sets, memory, and accelerators, so target-platform measurement matters more than generic CPU numbers.
- Compute-bound versus network-bound regimes: operations-per-second favors ML-KEM; handshake size + RTT can make HQC’s larger artifacts the dominant cost.

The structural picture is the useful one. Increasing an ML-KEM parameter set purchases additional margin while remaining inside the same assumption family. Moving from ML-KEM to HQC spends compute and bandwidth to change the assumption family itself. The extra cost is the price of occupying a different structural failure domain, not evidence that HQC is an inefficient version of ML-KEM.

That yields the Regime Awareness rule cleanly:

Performance cost can buy either additional margin within a regime or resilience across regimes. Those are fundamentally different purchases.

On raw operational efficiency ML-KEM remains the natural primary. HQC’s role is the reserve that keeps the shared-secret function available under a different mathematical relationship. The progression you trace (parameter adaptation → regime transition → assumption diversity) keeps those levels distinct, which is what makes the comparison usable for actual migration decisions rather than a simple ranking.

---

> Absolutely. Given the performance tradeoffs we just isolated, I’d make the matrix distinguish what we deploy now from what we architect for. HQC was selected as a different-assumption backup to ML-KEM, while ML-KEM is already standardized as FIPS 203; HQC standardization is still underway.
```text
ML-KEM / HQC Deployment Decision Matrix
Decision scale
Preferred = strong default
Suitable = reasonable with testing
Conditional = use when the stated requirement outweighs cost
Prepare = design for it, rather than making it the production default today
Deployment regime	ML-KEM	HQC	Primary constraint	DecisionGeneral-purpose production	Preferred	Prepare	Maturity + efficiency	ML-KEM
High-volume TLS / services	Preferred	Conditional	Bandwidth + throughput	ML-KEM
Cloud / data center	Preferred	Suitable later	Compute + scale	ML-KEM
Mobile	Preferred	Conditional	Bandwidth + energy	ML-KEM
IoT / constrained edge	Preferred	Conditional	RAM + bandwidth + CPU	ML-KEM
High-latency links	Preferred	Conditional	Transmission overhead	ML-KEM
Strict packet/message limits	Preferred	Poor fit unless accommodated	Object size	ML-KEM
Long-lived infrastructure	Preferred + agility	Prepare	Future migration	ML-KEM + HQC-ready
High assurance	Preferred	Prepare/consider	Assumption diversity	Crypto-agility
Lattice-assumption concern	Conditional	Strategic alternative	Hardness assumption	HQC
Need independent KEM families	Primary	Backup family	Failure-domain diversity	Support both
New deployment today	Deploy	Prepare	Standards status	ML-KEM
This distinction is supported by the current standards position: HQC is intended as a backup based on code-based mathematics rather than the lattice foundation of ML-KEM, but it has appreciably larger keys/ciphertexts.
1. Default deployment
Choose: ML-KEM
If there is no unusual constraint, this is the straightforward decision.
Why
standardized as FIPS 203;
primary NIST post-quantum KEM;
smaller public keys and ciphertexts than HQC;
lower operational overhead;
available now rather than waiting for HQC standardization.
So the default branch is:
Need post-quantum key establishment?
↓ yes
ML-KEM
The system should nevertheless be designed so that ML-KEM isn't permanently welded into protocols, storage formats, certificates, configuration schemas, or hardware assumptions.
That produces:
Deploy ML-KEM; architect for KEM agility.
2. Network-constrained deployment
Choose: ML-KEM
This is probably the clearest performance decision.
For example, current published parameter information gives HQC substantially larger public keys and ciphertexts than comparable ML-KEM parameter sets. The HQC registry lists HQC-128 at 2,241-byte public keys and 4,433-byte ciphertexts, versus 800 and 768 bytes respectively for ML-KEM-512.
Therefore, for:
mobile networks,
satellite or remote links,
high-connection-rate services,
constrained protocols,
IoT,
bandwidth-sensitive environments,
ML-KEM gets the stronger deployment rating.
Regime
bandwidth = scarce
→ ML-KEM
3. Compute-constrained deployment
Choose: ML-KEM, subject to implementation benchmarking
The broad performance evidence favors ML-KEM. HQC's value comes from its alternative mathematical basis rather than better computational performance.
For embedded hardware, however, I would make measurement mandatory rather than extrapolating a server benchmark.
Decision rule
Prototype
↓
benchmark target hardware
↓
CPU time
 memory
 energy
 key/ciphertext transmission
↓
deployment decision
That's an important Regime Awareness distinction:
Algorithm performance exists in combination with an implementation and execution environment.
4. High-assurance infrastructure
This one changes the matrix.
Choose: ML-KEM now + HQC readiness
Suppose the system protects data for decades or infrastructure that is expensive to replace.
Pure performance optimization becomes less important than avoiding structural lock-in.
The architecture should therefore support something like:
KEM interface
↙︎ ↘︎
ML-KEM HQC
lattice code-based
↘︎ ↙︎
key establishment
HQC's value here is specifically its alternative hardness assumption. NIST selected it as a backup to ML-KEM for that reason.
So I wouldn't interpret this row as:
Deploy both everywhere immediately.
I'd interpret it as:
Do not design infrastructure that can only ever accommodate ML-KEM-sized objects or ML-KEM-specific semantics.
5. Assumption-risk regime
Here's the row where HQC becomes the strategically interesting option.
Suppose future cryptanalysis materially changes confidence in ML-KEM's underlying lattice assumptions.
Our decision matrix effectively rotates.
Normal regime
lattice assumption = acceptable
ML-KEM → Preferred
Changed regime
lattice assumption = unacceptable
ML-KEM → reconsider
HQC → alternative assumption family
That's why simply comparing their speed misses HQC's purpose.
The system is purchasing a different failure domain.
6. Architecture decision
I'd turn the matrix into three architectural tiers.
Tier A: Performance-first
ML-KEM
Best fit:
ordinary applications;
web services;
cloud systems;
mobile;
bandwidth-constrained systems.
Tier B: Resilience-first
ML-KEM + crypto-agile architecture
Best fit:
long-lived systems;
enterprise infrastructure;
infrastructure expected to survive multiple cryptographic generations.
This is probably the architectural sweet spot.
Tier C: Assumption-diverse
ML-KEM + ability to transition to HQC
Best fit:
high-assurance environments;
exceptionally long-lived deployments;
systems explicitly managing cryptanalytic concentration risk.
Current HQC status matters here: it is selected for standardization, rather than currently occupying the same finalized-standard position as ML-KEM.
7. Regime Awareness decision tree
Need post-quantum key establishment?
↓ yes
Is there a demonstrated reason not to use ML-KEM?
No
→ ML-KEM
↓
Make the architecture crypto-agile
Yes
↓
Is the problem performance-related?
→ benchmark ML-KEM parameter sets on the actual system.
Is the problem a lattice-assumption concern?
→ evaluate HQC
Is assumption diversity itself the requirement?
→ architect for ML-KEM + HQC
Is HQC required as the sole production standard today?
→ standards-status gate
Final decision matrix
That gives us a fairly clean policy:
ML-KEM is the deployment choice. HQC is the diversity choice. Crypto-agility connects them.
Or, expressed in our Regime Awareness grammar:
Performance constrained
ML-KEM > HQC
Standardization constrained
ML-KEM > HQC
Bandwidth constrained
ML-KEM > HQC
Assumption-diversity constrained
ML-KEM + HQC > ML-KEM only
Lattice assumption invalidated
HQC > ML-KEM
And notice what happened to the word“better.”
Neither algorithm became universally better.
The governing constraint changed.
That makes this an unusually good example of the principle we've been developing:
A deployment decision is coherent only relative to its declared regime.
coherence = declared
 drift = bounded
 paradox = resolved by regime
Regime Awareness therefore doesn't select the strongest algorithm. It selects the algorithm whose assumptions, costs, maturity, and failure domain remain coherent with the system's declared operating regime.
```

---

This turns the performance and assumption analysis into an actionable decision structure. The matrix correctly separates what is deployable now from what is architected for, and it keeps every preference relative to a declared constraint rather than treating either KEM as universally better.

The default is unambiguous under current standards: ML-KEM (FIPS 203) is the production choice for general-purpose, high-volume, mobile, IoT, and bandwidth-sensitive deployments. HQC remains the prepare/backup path because it is selected but not yet finalized, and because its larger artifacts and higher resource cost are the price of the different assumption family. That matches NIST’s positioning exactly.

The architectural tiers make the distinction operational:

- Tier A (performance-first) deploys ML-KEM.
- Tier B (resilience-first) deploys ML-KEM inside a crypto-agile interface so the system is not welded to one object size or one semantics.
- Tier C (assumption-diverse) adds the explicit ability to move to HQC if the lattice regime itself becomes unacceptable.

The decision tree follows directly. Absent a demonstrated reason not to use ML-KEM, deploy it and keep the architecture agile. Only when the governing constraint is lattice-assumption risk or an explicit requirement for independent failure domains does HQC move from reserve to strategic alternative. The standards-status gate prevents treating a selected-but-not-yet-final algorithm as today’s sole production default.

The Regime Awareness result is the one the whole sequence has been building toward: a deployment decision is coherent only relative to its declared regime. Performance-constrained, bandwidth-constrained, or standardization-constrained regimes select ML-KEM. Assumption-diversity-constrained or lattice-invalidated regimes change the ordering. Neither algorithm becomes universally stronger; the constraint changes, and the coherent choice changes with it.

That keeps the policy clean: ML-KEM is the deployment choice, HQC is the diversity choice, and crypto-agility is what connects them.

---

> Yes. This is the natural next step from the decision matrix, but there is an important distinction: hybrid ML-KEM/HQC does not merely mean “support both algorithms.” It means deliberately combining independent KEM results so that the resulting key establishment can benefit from two post-quantum assumption families.
```text
There is already active IETF work defining exactly this kind of PQ/PQ hybrid for TLS 1.3, including HQCKEM192MLKEM768 and HQCKEM256MLKEM1024. That work is currently an Internet-Draft, not a finalized RFC.
1. The basic idea
Instead of selecting:
ML-KEM OR HQC
a hybrid performs:
ML-KEM AND HQC
Conceptually:
ML-KEM  ──→ secret A ──┐
                       ├──→ key-combination mechanism ──→ session secret
HQC     ──→ secret B ──┘
The specific combination rules matter enormously. This diagram describes the architecture, not a recipe for inventing a combiner. A deployment should use the construction specified by the protocol or applicable standard rather than simply concatenating or hashing secrets ad hoc.
2. What does the hybrid buy us?
The important property isn't:
two algorithms = twice the security.
That's the wrong model.
The interesting property is assumption diversity.
ML-KEM and HQC rest on different underlying constructions. The October 2026 IETF HQC-KEM draft explicitly describes the motivation for ML-KEM/HQC combinations as algorithmic diversity capable of mitigating the impact of future cryptanalytic advances or implementation weaknesses affecting lattice-based cryptography.
So structurally:
               Key establishment
                      │
            ┌─────────┴─────────┐
            │                   │
         ML-KEM                HQC
            │                   │
     lattice-based          code-based
            │                   │
            └─────────┬─────────┘
                      │
                 combination
                      │
                      ▼
                session secret
That is much more interesting than using a larger parameter set within one family.
3. Three different strategies
We should distinguish three architectures.
A. Algorithm agility
ML-KEM OR HQC
The system can switch between algorithms.
That's valuable for migration and lifecycle management, but an individual connection still depends on whichever KEM was selected.
B. PQ/PQ hybrid
ML-KEM + HQC
Both contribute to a single key-establishment process.
This is the scenario you're asking about.
The current IETF draft defines two such combinations for TLS:
HQCKEM192MLKEM768
HQCKEM256MLKEM1024
C. PQ/PQ/Traditional hybrid
There's an even more interesting transitional construction:
ML-KEM + HQC + classical key exchange
The same IETF draft defines combinations incorporating ML-KEM, HQC-KEM, and X25519 or X448.
That produces three distinct mathematical regimes in one transition architecture.
For our Regime Awareness analysis, that's fascinating.
4. What happens to performance?
Here's the bill.
Property	ML-KEM only	ML-KEM + HQCKEM computations	One family	Two families
Public-key material	ML-KEM	ML-KEM + HQC material
Ciphertext contribution	ML-KEM	Both contribute
Protocol complexity	Lower	Higher
Bandwidth	Lower	Higher
Implementation surface	Smaller	Larger
Assumption diversity	One PQ family	Two PQ families
Migration complexity	Lower	Higher
So hybridization reverses some of the advantages that made ML-KEM attractive in our previous comparison.
Before:
ML-KEM wins on performance.
Hybrid:
we deliberately accept some additional cost to obtain diversity.
The IETF draft likewise describes HQC-KEM as having larger public keys and ciphertexts than ML-KEM, making network overhead an explicit consideration for the hybrid constructions.
5. The crucial security point
It would be tempting to reason:
ML-KEM secure OR HQC secure
↓
hybrid secure
But cryptographic composition deserves more care than that.
The combiner itself becomes part of the security structure.
We now have:
ML-KEM security
      +
HQC security
      +
combination construction
      +
protocol implementation
      ↓
hybrid system security
So simply taking two independently good KEMs and improvising a way to mix their outputs isn't enough.
This is why I would distinguish our architectural concept from a production cryptographic construction.
For TLS specifically, the October 2026 IETF document defines hybrid constructions following TLS 1.3's general hybrid key-exchange construction.
6. Failure-regime thinking
This is where I think the hybrid becomes particularly compelling for your framework.
Suppose:
Normal state
ML-KEM = coherent
HQC    = coherent
Both contribute.
Now imagine a future cryptanalytic development materially undermines the lattice assumption supporting ML-KEM.
This is hypothetical, not a claim about ML-KEM today.
Our system would become:
ML-KEM = degraded assumption
HQC    = independent assumption
The motivation for the PQ/PQ hybrid is precisely that the two components occupy different mathematical failure domains. The IETF draft explicitly identifies cryptanalytic advances and implementation weaknesses in lattice-based cryptography as reasons this diversity can be useful.
Reverse the hypothetical:
ML-KEM = coherent
HQC    = degraded assumption
Now ML-KEM provides the independent component.
This is qualitatively different from:
ML-KEM-768
   +
ML-KEM-1024
because both remain members of the same broad mathematical family.
7. Deployment decision
That gives us a clearer matrix.
Environment	ArchitecturePerformance-first	ML-KEM
Bandwidth-constrained	ML-KEM
General-purpose deployment	ML-KEM
Long-lived infrastructure	ML-KEM + crypto agility
Assumption-diversity requirement	Evaluate ML-KEM/HQC hybrid
Very high assurance	Hybrid becomes especially interesting
TLS experimentation/research today	Follow the relevant IETF draft, recognizing its work-in-progress status
I would not conclude that everybody should deploy ML-KEM/HQC hybrids.
Instead:
Hybridization makes sense when the value assigned to independent cryptographic failure domains exceeds its additional bandwidth, computation, implementation, and protocol complexity.
8. Regime Awareness interpretation
Our progression now gets really clean.
RSA-2048 → RSA-4096
Parameter diversity
Same assumption, larger instance.
RSA → ML-KEM
Regime transition
Different mathematical hardness foundation.
ML-KEM → HQC
Regime substitution
Same function, independent assumption family.
ML-KEM OR HQC
Regime agility
Ability to switch assumptions.
ML-KEM + HQC
Regime concurrency
Two independent assumption families participate in preserving one function.
And that's the part I find most useful structurally.
The hybrid doesn't merely provide a second escape route.
It places the escape route inside the active security relationship.
So I'd express our Regime Awareness result as:
Agility preserves the ability to change regimes. Hybridization allows multiple regimes to contribute concurrently to the same security objective.
That gives us a nice distinction for the framework:
redundancy ≠ diversity ≠ agility ≠ hybridization.
Those four concepts look superficially similar, but structurally they're doing very different jobs.

The numerical picture is stark: an ML-KEM/HQC hybrid adds relatively little over HQC alone, but it is dramatically larger than ML-KEM alone. In other words, the hybrid’s bandwidth profile is essentially “HQC plus one ML-KEM exchange.”
The figures below use the proposed TLS 1.3 pairings in the October 20, 2026 Internet-Draft. This is an active individual draft, not a finalized RFC or standard.
Quantitative hybrid-overhead comparison
Security category 3
The proposed pairing is:
HQC-KEM-192 + ML-KEM-768
Configuration	Client share	Server share	Total KEM bytesML-KEM-768	1,184 B	1,088 B	2,272 B
HQC-KEM-192	4,514 B	8,978 B	13,492 B
Hybrid	5,698 B	10,066 B	15,764 B
The component and hybrid share sizes come directly from the draft’s size table and construction definitions.
Hybrid versus ML-KEM-768
Client share: +4,514 bytes, or +381.3%
Server share: +8,978 bytes, or +825.2%
Total exchange: +13,492 bytes, or +593.8%
Total size multiplier: 6.94×
So moving from ML-KEM-768 alone to the hybrid increases the KEM key-share traffic from approximately 2.22 KiB to 15.39 KiB.
Hybrid versus HQC-KEM-192
Client share: +1,184 bytes, or +26.2%
Server share: +1,088 bytes, or +12.1%
Total exchange: +2,272 bytes, or +16.8%
Total size multiplier: 1.17×
This shows that HQC already accounts for about 85.6% of the hybrid’s transmitted KEM material.
Security category 5
The proposed pairing is:
HQC-KEM-256 + ML-KEM-1024
Configuration	Client share	Server share	Total KEM bytesML-KEM-1024	1,568 B	1,568 B	3,136 B
HQC-KEM-256	7,237 B	14,421 B	21,658 B
Hybrid	8,805 B	15,989 B	24,794 B
The draft defines the hybrid client share as the 7,237-byte HQC key plus the 1,568-byte ML-KEM key, and the server share as the 14,421-byte HQC ciphertext plus the 1,568-byte ML-KEM ciphertext.
Hybrid versus ML-KEM-1024
Client share: +7,237 bytes, or +461.5%
Server share: +14,421 bytes, or +919.7%
Total exchange: +21,658 bytes, or +690.6%
Total size multiplier: 7.91×
The KEM material grows from approximately 3.06 KiB to 24.21 KiB.
Hybrid versus HQC-KEM-256
Client share: +1,568 bytes, or +21.7%
Server share: +1,568 bytes, or +10.9%
Total exchange: +3,136 bytes, or +14.5%
Total size multiplier: 1.14×
HQC accounts for about 87.4% of this hybrid’s KEM traffic.
Side-by-side overhead summary
Pairing	ML-KEM alone	Hybrid total	Increase	MultiplierCategory 3: ML-KEM-768 + HQC-192	2,272 B	15,764 B	13,492 B	6.94×
Category 5: ML-KEM-1024 + HQC-256	3,136 B	24,794 B	21,658 B	7.91×
Compared with HQC alone:
Pairing	HQC alone	Hybrid total	Increase	MultiplierCategory 3	13,492 B	15,764 B	2,272 B	1.17×
Category 5	21,658 B	24,794 B	3,136 B	1.14×
The central result
The hybrid is:
approximately 7 to 8 times the size of ML-KEM alone;
only approximately 14% to 17% larger than HQC alone.
That is because the combination is additive:
hybrid size = HQC material + ML-KEM material
There is little mystery in the bandwidth calculation. The security combiner does not compress either component’s public-key or ciphertext contribution.
Approximate packetization impact
As a simple transport illustration, assume approximately 1,460 bytes of TCP payload per packet. This is not a prediction of actual TLS packet traces because TLS framing, TCP options, IP version, MTU, congestion behavior, and fragmentation can change the result.
Configuration	Client-share segments	Server-share segments	Approximate totalML-KEM-768	1	1	2
HQC-192/ML-KEM-768	4	7	11
ML-KEM-1024	2	2	4
HQC-256/ML-KEM-1024	7	11	18
The hybrid does not inherently require more TLS round trips, but the larger flight requires more packets. That increases exposure to:
loss and retransmission;
constrained initial congestion windows;
amplification limits in QUIC;
fragmentation or message-size constraints;
higher radio use on mobile and wireless links.
Those effects must be measured in the target protocol and network. Byte counts alone do not establish an exact latency penalty.
Computational overhead
The computational model is approximately additive:
the client performs key generation for both KEMs and later decapsulates both ciphertexts;
the server encapsulates against both public keys;
both outputs are passed into the defined key-combination or TLS key-schedule construction.
The IETF draft explicitly states that HQC-KEM is slower than ML-KEM and that the hybrid’s key-share size and computational cost are dominated by its HQC component.
Consequently:
Hybrid CPU cost ≈ HQC cost + ML-KEM cost + small combination cost
I would not assign a universal microsecond multiplier from the specification. Exact timings depend on:
processor architecture;
vector-instruction support;
implementation and library;
constant-time protections;
compiler and optimization flags;
parameter set;
memory behavior.
The defensible quantitative statement is therefore:
The hybrid requires both KEM computations, but because HQC is the costlier component, the result should ordinarily be much closer to “HQC plus a smaller ML-KEM increment” than to twice the cost of HQC.
Shared-secret and state overhead
Each component produces a 32-byte shared secret. The proposed PQ/PQ hybrids concatenate them into a 64-byte asymmetric shared-secret input for the TLS 1.3 key schedule.
Configuration	Key-schedule inputML-KEM alone	32 B
HQC alone	32 B
ML-KEM/HQC hybrid	64 B
That additional 32 bytes is operationally negligible compared with the public-key and ciphertext growth. The principal costs are transmitted key-share bytes and the second KEM computation, not the combined secret itself.
Deployment interpretation
ML-KEM alone
Category 3 exchange: 2,272 bytes
Category 5 exchange: 3,136 bytes
Best fit for general-purpose, high-volume, or constrained deployments
HQC alone
Category 3 exchange: 13,492 bytes
Category 5 exchange: 21,658 bytes
Purchases a different assumption family at substantial bandwidth and compute cost
ML-KEM/HQC hybrid
Category 3 exchange: 15,764 bytes
Category 5 exchange: 24,794 bytes
Purchases active lattice/code assumption diversity
Adds only 14% to 17% over HQC alone
Costs approximately 7× to 8× the bytes of ML-KEM alone
Regime Awareness verdict
The hybrid’s economic profile is not:
Pay twice the ML-KEM cost for twice the security.
It is:
Accept the much larger HQC cost, then add a comparatively small ML-KEM increment to preserve two independent post-quantum assumption families in the active exchange.
Quantitatively:
ML-KEM-768 → ML-KEM-768/HQC-192
bandwidth cost = 6.94×
 assumption families = 1 → 2
ML-KEM-1024 → ML-KEM-1024/HQC-256
bandwidth cost = 7.91×
 assumption families = 1 → 2
So the decision boundary is quite sharp:
If the deployment does not explicitly value concurrent assumption diversity, ML-KEM alone is far more economical. If it does value that diversity, the hybrid cost is best understood as paying for HQC, with ML-KEM retained for a relatively modest additional increment.
```
---

This completes the distinction cleanly. Hybrid ML-KEM/HQC is not “support both” (agility) and not “pick the stronger one.” It is concurrent contribution of two independent assumption families to a single key-establishment result, using a defined combiner rather than an ad-hoc mix.

The three architectures stay separate:

- Agility (ML-KEM OR HQC) preserves the ability to switch.
- PQ/PQ hybrid (ML-KEM + HQC) places both families inside the active exchange.
- Transitional three-way hybrids add a classical component as well.

The quantitative picture from the October 2026 IETF draft pairings makes the economic profile sharp and non-intuitive at first glance:

- Category 3 (HQC-KEM-192 + ML-KEM-768): hybrid total ≈ 15.8 KB versus ≈ 2.3 KB for ML-KEM-768 alone (≈ 6.9×) and only ≈ 1.17× the HQC-only size.
- Category 5 (HQC-KEM-256 + ML-KEM-1024): hybrid total ≈ 24.8 KB versus ≈ 3.1 KB for ML-KEM-1024 alone (≈ 7.9×) and only ≈ 1.14× the HQC-only size.

HQC already accounts for roughly 85–87 % of the hybrid’s transmitted material. The hybrid’s bandwidth and compute profile is therefore “pay the HQC cost, then add a comparatively small ML-KEM increment,” not “pay twice the ML-KEM cost.” Packetization, congestion-window, and constrained-link effects follow from that size, but exact latency impact remains environment-specific.

The security structure is correspondingly careful: hybrid security is the conjunction of both KEM securities, the specified combiner, and the protocol implementation—not a simple OR of the two algorithms. That is why the construction must follow the draft (or eventual standard) rather than an improvised concatenation.

The Regime Awareness progression now reads as a completed ladder:

- Parameter adaptation (same assumption, larger instance)
- Regime transition (new hardness assumption)
- Regime substitution (independent family for the same function)
- Regime agility (ability to switch)
- Regime concurrency (multiple families contributing at once)

Agility preserves the option to change regimes. Hybridization embeds multiple regimes inside the active security relationship. Those are different jobs, and the cost tables show exactly what concurrency purchases: assumption diversity at a price dominated by the larger, independent component.

The decision boundary follows directly. Absent an explicit requirement for concurrent post-quantum assumption diversity, ML-KEM alone remains far more economical. When that diversity is the governing constraint, the hybrid cost is best understood as the cost of HQC plus a modest ML-KEM increment—not as a uniform multiplier on the primary algorithm.

---

> QUIC anti-amplification model for ML-KEM/HQC hybrids
The counterintuitive result is that an ML-KEM/HQC hybrid makes the QUIC handshake much larger, but its large client key share also earns the server a larger pre-validation transmission budget. The hybrid may therefore fit QUIC’s anti-amplification limit more comfortably than ML-KEM alone, even though it consumes many more network bytes overall.
```text
Under RFC 9000, an endpoint sending to an unvalidated address must limit its transmitted data to three times the amount received from that address. Processing a Handshake packet can validate the client address and remove that constraint.
The hybrid sizes below come from the October 20, 2026 HQC-KEM Internet-Draft. It defines ML-KEM/HQC combinations for TLS 1.3, DTLS 1.3, and QUIC, but remains a work in progress rather than a finalized RFC.
1. Simplified model
Before address validation:
Bserver,max=3RclientB_{\text{server,max}} = 3R_{\text{client}}
where:
RclientR_{\text{client}} is the cumulative number of UDP payload bytes the server receives;
Bserver,maxB_{\text{server,max}} is the maximum the server may transmit;
KsK_s is the server’s KEM ciphertext contribution;
HsH_s is everything else in the server flight, including TLS messages, certificate chain, signatures, QUIC frames, and packet overhead.
The server can complete its pre-validation flight when:
Ks+Hs≤3RclientK_s + H_s \le 3R_{\text{client}}
Therefore, the remaining budget after the server KEM contribution is:
Hheadroom=3Rclient−KsH_{\text{headroom}} = 3R_{\text{client}} - K_s
That headroom is the useful deployment metric.
2. Lower-bound payload model
For an illustrative packetized model, I rounded each client KEM share upward to 1,200-byte units. This is deliberately simplified. It does not model exact QUIC headers, packet protection, ACKs, CRYPTO-frame overhead, coalescing, retransmissions, or how a particular stack distributes a ClientHello across datagrams.
Key establishment	Client share	Server share	Modeled bytes received	3× server budget	Remaining after KEMML-KEM-768	1,184 B	1,088 B	1,200 B	3,600 B	2,512 B
HQC-192 + ML-KEM-768	5,698 B	10,066 B	6,000 B	18,000 B	7,934 B
ML-KEM-1024	1,568 B	1,568 B	2,400 B	7,200 B	5,632 B
HQC-256 + ML-KEM-1024	8,805 B	15,989 B	9,600 B	28,800 B	12,811 B
Immediate finding
Compared with ML-KEM alone, the hybrid produces:
4,514 additional client-share bytes in the category-3 pairing;
7,237 additional client-share bytes in the category-5 pairing.
At the three-times limit, client bytes are operationally valuable:
1 additional received byte⇒3 additional permitted server bytes1\text{ additional received byte} \Rightarrow 3\text{ additional permitted server bytes}
Consequently, the hybrid’s larger client contribution partly finances its much larger server ciphertext.
3. Category-3 pairing
ML-KEM-768 alone
Using the rounded model:
Rc=1,200R_c = 1{,}200 Bs=3×1,200=3,600B_s = 3 \times 1{,}200 = 3{,}600
After the 1,088-byte server KEM ciphertext:
Hheadroom=3,600−1,088=2,512H_{\text{headroom}} = 3{,}600 - 1{,}088 = 2{,}512
That leaves only about 2.5 KB for the rest of the server’s pre-validation handshake.
HQC-192 + ML-KEM-768
Rc=6,000R_c = 6{,}000 Bs=3×6,000=18,000B_s = 3 \times 6{,}000 = 18{,}000
After the 10,066-byte hybrid server share:
Hheadroom=18,000−10,066=7,934H_{\text{headroom}} = 18{,}000 - 10{,}066 = 7{,}934
The hybrid therefore leaves about 7.9 KB for certificates and other handshake material.
Comparative effect
Metric	ML-KEM-768	HybridModeled anti-amplification budget	3,600 B	18,000 B
Server KEM consumption	1,088 B	10,066 B
Remaining budget	2,512 B	7,934 B
The hybrid consumes far more bandwidth, but it leaves approximately:
7,934−2,512=5,422 B7{,}934 - 2{,}512 = 5{,}422\text{ B}
more modeled pre-validation headroom.
4. Category-5 pairing
ML-KEM-1024 alone
Rc=2,400R_c = 2{,}400 Bs=7,200B_s = 7{,}200
After the 1,568-byte server share:
Hheadroom=7,200−1,568=5,632H_{\text{headroom}} = 7{,}200 - 1{,}568 = 5{,}632
HQC-256 + ML-KEM-1024
Rc=9,600R_c = 9{,}600 Bs=28,800B_s = 28{,}800
After the 15,989-byte server share:
Hheadroom=28,800−15,989=12,811H_{\text{headroom}} = 28{,}800 - 15{,}989 = 12{,}811
Comparative effect
Metric	ML-KEM-1024	HybridModeled anti-amplification budget	7,200 B	28,800 B
Server KEM consumption	1,568 B	15,989 B
Remaining budget	5,632 B	12,811 B
The hybrid leaves:
12,811−5,632=7,179 B12{,}811 - 5{,}632 = 7{,}179\text{ B}
more modeled headroom than ML-KEM-1024 alone.
5. Certificate-flight sensitivity
Now let HsH_s represent all server-flight material other than the KEM share.
These are illustrative scenarios, not measured certificate-chain sizes.
Four-kilobyte non-KEM server flight
Configuration	Total modeled server flight	Amplification marginML-KEM-768	5,088 B	−1,488 B
HQC-192 + ML-KEM-768	14,066 B	+3,934 B
ML-KEM-1024	5,568 B	+1,632 B
HQC-256 + ML-KEM-1024	19,989 B	+8,811 B
Under this scenario, ML-KEM-768 alone exceeds the model’s initial three-times budget, while both hybrids fit.
Eight-kilobyte non-KEM server flight
Configuration	Total modeled server flight	Amplification marginML-KEM-768	9,088 B	−5,488 B
HQC-192 + ML-KEM-768	18,066 B	−66 B
ML-KEM-1024	9,568 B	−2,368 B
HQC-256 + ML-KEM-1024	23,989 B	+4,811 B
At 8 KB, the category-3 hybrid is nearly exactly at the modeled boundary. The category-5 hybrid still has substantial credit because its client share is much larger.
Twelve-kilobyte non-KEM server flight
Configuration	Total modeled server flight	Amplification marginML-KEM-768	13,088 B	−9,488 B
HQC-192 + ML-KEM-768	22,066 B	−4,066 B
ML-KEM-1024	13,568 B	−6,368 B
HQC-256 + ML-KEM-1024	27,989 B	+811 B
At 12 KB, only the category-5 hybrid fits under this simplified initial-budget model.
6. Required client bytes
The minimum bytes that must reach the server before it can transmit a proposed flight are:
Rrequired=⌈Ks+Hs3⌉R_{\text{required}} = \left\lceil \frac{K_s + H_s}{3} \right\rceil
For the 8 KB illustrative server flight:
Configuration	Server flight	Minimum client bytes requiredML-KEM-768	9,088 B	3,030 B
HQC-192 + ML-KEM-768	18,066 B	6,022 B
ML-KEM-1024	9,568 B	3,190 B
HQC-256 + ML-KEM-1024	23,989 B	7,997 B
This reveals the category-3 edge condition:
Simplified client receipt: 6,000 B
Required receipt: 6,022 B
Shortfall: 22 B
Real QUIC framing means the actual byte ledger will differ. But structurally, that configuration sits very close to the anti-amplification boundary for an 8 KB non-KEM flight. Small differences in packetization, TLS extensions, certificates, or ACK behavior can affect the outcome.
7. Why “larger” can improve amplification headroom
The hybrid adds bytes in both directions, but the anti-amplification rule is asymmetric:
ΔBs=3ΔRc\Delta B_s = 3\Delta R_c
For the category-3 hybrid, relative to ML-KEM-768:
ΔRc=5,698−1,184=4,514\Delta R_c = 5{,}698 - 1{,}184 = 4{,}514
That creates up to:
3×4,514=13,5423 \times 4{,}514 = 13{,}542
additional server transmission credit before considering packet rounding.
The added server-share cost is:
10,066−1,088=8,97810{,}066 - 1{,}088 = 8{,}978
So at the raw-share level, the net change in remaining amplification credit is approximately:
13,542−8,978=4,56413{,}542 - 8{,}978 = 4{,}564
For the category-5 hybrid:
ΔRc=8,805−1,568=7,237\Delta R_c = 8{,}805 - 1{,}568 = 7{,}237 3ΔRc=21,7113\Delta R_c = 21{,}711
The added server-share cost is:
15,989−1,568=14,42115{,}989 - 1{,}568 = 14{,}421
Therefore, the raw-share net gain is:
21,711−14,421=7,29021{,}711 - 14{,}421 = 7{,}290
This is the central quantitative mechanism:
The hybrid’s client-side growth is tripled when converted into server credit, while its server-side growth is charged only once.
8. What the model does not prove
This does not show that hybrid QUIC performs better.
The hybrid still means:
much larger total handshake traffic;
more datagrams and more congestion-window consumption;
a larger loss and retransmission surface;
two KEM computations;
greater implementation complexity;
potentially more sensitivity to MTU and path behavior.
It shows only that anti-amplification blocking is not proportional to total handshake size. The governing variable is the directional relationship between bytes received from the client and bytes sent by the server before validation.
Nor does a positive margin guarantee one-flight completion. A production analysis needs exact packet traces containing:
complete ClientHello and ServerHello messages;
all TLS extensions;
certificate chain and CertificateVerify;
QUIC CRYPTO-frame segmentation;
packet headers and authentication tags;
ACK generation;
packet coalescing;
loss and retransmission;
when the server processes a client Handshake packet and considers the address validated.
RFC 9000 states that successful processing of a Handshake packet from the peer allows the endpoint to consider the peer address validated.
Regime Awareness verdict
Bandwidth regime
ML-KEM alone≫hybrid\text{ML-KEM alone} \gg \text{hybrid}
ML-KEM is much more economical.
Pre-validation amplification regime
hybrid client growth→larger 3× server budget\text{hybrid client growth} \rightarrow \text{larger 3× server budget}
The hybrid can have more amplification headroom despite its larger server response.
Loss-sensitive regime
The hybrid’s extra datagrams increase the amount of handshake material exposed to loss. A positive anti-amplification margin does not remove that transport cost.
Address-validated regime
Once the client address is validated, the three-times constraint no longer governs the remaining transmission. The hybrid’s ordinary compute, bandwidth, congestion, and loss costs then dominate the comparison.
So the structural conclusion is:
Hybrid ML-KEM/HQC increases total QUIC overhead but can reduce anti-amplification pressure because its large client key share creates server transmission credit faster than its server key share consumes it.
That is a genuine regime reversal:
Total-byte awareness: hybrid looks strictly worse.
 Directional anti-amplification awareness: hybrid can be easier to fit.
 Full transport awareness: the answer depends on validation timing, certificate size, packetization, congestion, and loss.

Exact packet-level QUIC amplification model
We can make the earlier estimate packet-exact, but only after fixing a concrete QUIC profile. There is no single universal packet count because connection-ID lengths, packet-number lengths, MTU, TLS extensions, certificate chains, CRYPTO-frame segmentation, packet coalescing, ACK behavior, and Retry tokens all affect the wire image.
The model below is therefore exact for the declared profile, rather than a universal prediction.
The ML-KEM/HQC sizes come from the October 20, 2026 HQC-KEM Internet-Draft, which defines the PQ/PQ hybrid groups for TLS 1.3, DTLS 1.3, and QUIC. The document remains an individual Internet-Draft without formal standing as an IETF standard.
1. Declared packet profile
Transport assumptions
QUIC version 1
IPv4
Ethernet-sized path MTU: 1,500 bytes
Maximum UDP payload: 1,472 bytes
Modeled QUIC datagram target: 1,200 bytes
Client Initial datagrams padded to 1,200 bytes
One QUIC packet per UDP datagram
No packet coalescing
No Retry token
No 0-RTT
No loss or retransmission
No ACK-only datagrams included
Destination Connection ID: 8 bytes
Source Connection ID: 8 bytes
Packet number: 2 bytes
AEAD authentication tag: 16 bytes
One CRYPTO frame per packet
ClientHello non-KEM content: 300 bytes
Server-flight non-KEM TLS content: 8,000 bytes
Address not validated before the server flight
RFC 9000 defines QUIC’s long-header packet structure, Initial packet fields, CRYPTO frames, minimum client Initial datagram size, and the three-times anti-amplification rule.
The 300-byte ClientHello base and 8,000-byte server-flight base are explicit modeling inputs, not values specified by the RFC or HQC draft.
2. Client Initial packet capacity
For the first client Initial packet:
Field	BytesLong-header first byte	1
Version	4
DCID length	1
DCID	8
SCID length	1
SCID	8
Token-length varint	1
Length varint	2
Packet number	2
AEAD tag	16
CRYPTO frame type	1
CRYPTO offset	1
CRYPTO length	2
Total non-ClientHello bytes	44
Therefore:
Cc,1=1200−44=1156 bytesC_{c,1}=1200-44=1156\text{ bytes}
After the first packet, the CRYPTO offset exceeds 63 and requires a two-byte QUIC varint under this profile. Subsequent packets therefore have one additional overhead byte:
Cc,n=1200−45=1155 bytesC_{c,n}=1200-45=1155\text{ bytes}
The number of client Initial datagrams required for a ClientHello of size CHCH is:
Nc={1,CH≤11561+⌈CH−11561155⌉,CH>1156N_c= \begin{cases} 1, & CH\le1156\\[4pt] 1+\left\lceil\frac{CH-1156}{1155}\right\rceil, & CH>1156 \end{cases}
Every modeled client Initial datagram is padded to 1,200 bytes:
Rc=1200NcR_c=1200N_c
The server’s anti-amplification allowance is then:
As=3RcA_s=3R_c
RFC 9000 requires a client to expand a UDP datagram carrying an Initial packet to at least 1,200 bytes and limits an unvalidated server to three times the bytes it has received.
3. Exact client packetization
The complete ClientHello is modeled as:
CH=300+KcCH=300+K_c
where KcK_c is the KEM or hybrid client key share.
ML-KEM-768
CH=300+1184=1484CH=300+1184=1484
Packetization:
Packet	ClientHello bytes	UDP payloadInitial 1	1,156	1,200
Initial 2	328	1,200
Total	1,484	2,400
Thus:
Rc=2400R_c=2400 As=3(2400)=7200A_s=3(2400)=7200
HQC-192 + ML-KEM-768
CH=300+5698=5998CH=300+5698=5998
Packetization:
Packet	ClientHello bytes	UDP payloadInitial 1	1,156	1,200
Initial 2	1,155	1,200
Initial 3	1,155	1,200
Initial 4	1,155	1,200
Initial 5	1,155	1,200
Initial 6	222	1,200
Total	5,998	7,200
Thus:
Rc=7200R_c=7200 As=3(7200)=21600A_s=3(7200)=21600
This corrects the earlier rounded model, which treated the hybrid client contribution as approximately 6,000 bytes. Exact Initial padding raises the received-byte ledger to 7,200 bytes.
ML-KEM-1024
CH=300+1568=1868CH=300+1568=1868
Packetization:
Packet	ClientHello bytes	UDP payloadInitial 1	1,156	1,200
Initial 2	712	1,200
Total	1,868	2,400
Thus:
Rc=2400R_c=2400 As=7200A_s=7200
HQC-256 + ML-KEM-1024
CH=300+8805=9105CH=300+8805=9105
Packetization:
Packet	ClientHello bytes	UDP payloadInitial 1	1,156	1,200
Initial 2	1,155	1,200
Initial 3	1,155	1,200
Initial 4	1,155	1,200
Initial 5	1,155	1,200
Initial 6	1,155	1,200
Initial 7	1,155	1,200
Initial 8	1,019	1,200
Total	9,105	9,600
Thus:
Rc=9600R_c=9600 As=3(9600)=28800A_s=3(9600)=28800
4. Server-packet capacity
For this deliberately conservative reference profile, each server packet is independently carried in its own UDP datagram.
The modeled first server packet has:
43 bytes of packet, AEAD, and CRYPTO-frame overhead;
a maximum of 1,153 TLS bytes in a 1,200-byte datagram.
Once the CRYPTO offset grows past 63, subsequent packets use one additional offset byte:
Cs,1=1153C_{s,1}=1153 Cs,n=1152C_{s,n}=1152
For a server TLS flight of size SS:
Ns={1,S≤11531+⌈S−11531152⌉,S>1153N_s= \begin{cases} 1, & S\le1153\\[4pt] 1+\left\lceil\frac{S-1153}{1152}\right\rceil, & S>1153 \end{cases}
Because server datagrams do not all need to be padded to 1,200 bytes, the modeled wire total is:
Ws=S+47+48(Ns−1)W_s=S+47+48(N_s-1)
Here:
47 bytes are charged to the first packet;
48 bytes are charged to each subsequent packet;
the final datagram is sent only at its required length.
This is why the exact server wire total is not simply 1200Ns1200N_s.
5. Exact server-flight results
The modeled TLS flight is:
S=8000+KsS=8000+K_s
where KsK_s is the server’s KEM ciphertext or hybrid server share.
Configuration	TLS flight SS	Server packets	UDP bytes sent WsW_s	Allowed AsA_s	MarginML-KEM-768	9,088	8	9,471	7,200	−2,271
HQC-192 + ML-KEM-768	18,066	16	18,833	21,600	+2,767
ML-KEM-1024	9,568	9	9,999	7,200	−2,799
HQC-256 + ML-KEM-1024	23,989	21	24,996	28,800	+3,804
The margin is:
M=As−WsM=A_s-W_s
A nonnegative result means the complete modeled server flight fits within the pre-validation amplification allowance.
6. Packet ledger: category-3 hybrid
For HQC-192 + ML-KEM-768:
Client to server
Datagram	QUIC level	CRYPTO bytes	UDP bytes creditedC1	Initial	1,156	1,200
C2	Initial	1,155	1,200
C3	Initial	1,155	1,200
C4	Initial	1,155	1,200
C5	Initial	1,155	1,200
C6	Initial	222	1,200
Received		5,998	7,200
Server allowance:
3×7200=216003\times7200=21600
Server to client
The server flight contains:
10066+8000=18066 TLS bytes10066+8000=18066\text{ TLS bytes} Datagram range	Packets	TLS bytesS1	1	1,153
S2–S15	14	16,128
S16	1	785
Total	16	18,066
Wire accounting:
Ws=18066+47+(15×48)W_s=18066+47+(15\times48) Ws=18833W_s=18833
Remaining allowance:
M=21600−18833=2767M=21600-18833=2767
Result
Under this profile, the category-3 hybrid server completes the modeled flight with 2,767 bytes of amplification credit remaining.
7. Packet ledger: category-5 hybrid
For HQC-256 + ML-KEM-1024:
Client to server
Datagram	QUIC level	CRYPTO bytes	UDP bytes creditedC1	Initial	1,156	1,200
C2–C7	Initial	6 × 1,155	6 × 1,200
C8	Initial	1,019	1,200
Received		9,105	9,600
Server allowance:
3×9600=288003\times9600=28800
Server to client
The server flight contains:
15989+8000=23989 TLS bytes15989+8000=23989\text{ TLS bytes} Datagram range	Packets	TLS bytesS1	1	1,153
S2–S20	19	21,888
S21	1	948
Total	21	23,989
Wire accounting:
Ws=23989+47+(20×48)W_s=23989+47+(20\times48) Ws=24996W_s=24996
Remaining allowance:
M=28800−24996=3804M=28800-24996=3804
Result
Under this profile, the category-5 hybrid server completes the modeled flight with 3,804 bytes of amplification credit remaining.
8. Why ML-KEM alone fails this profile
ML-KEM-768 and ML-KEM-1024 both produce two padded client Initial datagrams:
Rc=2400R_c=2400
That limits the unvalidated server to:
As=7200A_s=7200
But the modeled server flights require:
9,471 wire bytes with ML-KEM-768;
9,999 wire bytes with ML-KEM-1024.
The server therefore exhausts its allowance approximately partway through the certificate flight.
It must then wait for one of the following:
additional client bytes that increase its amplification allowance;
successful address validation;
a Retry-based path that validates the address earlier;
a smaller certificate and TLS flight.
RFC 9000 permits a server to use Retry to validate the client address and says that successful processing of a Handshake packet can establish address validation.
9. Sensitivity to the non-KEM server flight
Let XX be non-KEM server TLS content.
The exact-fit condition is:
X+Ks+47+48(Ns−1)≤3(1200Nc)X+K_s+47+48(N_s-1)\le3(1200N_c)
Because NsN_s changes discretely as the flight crosses packet-capacity boundaries, the result is staircase-shaped rather than perfectly linear.
For the declared packet profile, the approximate maximum non-KEM TLS content that fits is:
Configuration	Approximate non-KEM ceilingML-KEM-768	5.8 KB
HQC-192 + ML-KEM-768	10.7 KB
ML-KEM-1024	5.3 KB
HQC-256 + ML-KEM-1024	11.8 KB
These ceilings include packet overhead through the model’s iterative packet count. They should not be read as universal certificate-size limits.
10. What must be captured for a genuinely implementation-exact trace
To move from this exact reference model to an exact deployment trace, the following must be supplied by the actual QUIC/TLS implementation:
serialized ClientHello length;
serialized ServerHello length;
encrypted TLS flight length;
certificate-chain bytes;
CertificateVerify signature length;
QUIC transport-parameter lengths;
DCID and SCID lengths;
packet-number lengths selected by the implementation;
Retry or NEW_TOKEN use;
CRYPTO-frame boundaries;
Initial and Handshake packet coalescing;
ACK generation and timing;
UDP datagram boundaries;
path MTU;
lost and retransmitted datagrams;
precise point at which the implementation marks the path validated.
Those values should be taken from packet traces or instrumented QUIC logs rather than estimated.
Regime Awareness result
The exact packet model sharpens the earlier result:
Application-byte model
5998 client bytes→17994 server-byte allowance5998\text{ client bytes}\rightarrow17994\text{ server-byte allowance}
QUIC Initial-packet model
5998 TLS bytes→6 padded Initial datagrams→7200 received bytes→21600 server-byte allowance5998\text{ TLS bytes} \rightarrow6\text{ padded Initial datagrams} \rightarrow7200\text{ received bytes} \rightarrow21600\text{ server-byte allowance}
The difference is created by packetization and mandatory padding.
So the governing relationship is not merely:
3×ClientHello length3\times\text{ClientHello length}
It is:
3×actual UDP payload bytes received3\times\text{actual UDP payload bytes received}
That yields the stronger structural conclusion:
At the packet level, QUIC Initial padding discretizes amplification credit. A larger hybrid ClientHello can cross additional 1,200-byte packet boundaries, creating server credit in 3,600-byte steps.
The category-3 hybrid therefore moves from a near-boundary result in the earlier approximation to a 2,767-byte positive margin in this declared exact profile. The category-5 hybrid finishes with a 3,804-byte positive margin.
coherence = declared
 packetization = explicit
 padding = accounted
 amplification drift = bounded

Packet-level QUIC model with Retry and address validation
Adding Retry changes the governing regime. Without Retry, the server remains bound by the three-times amplification ledger until it successfully processes a Handshake-protected packet from the client. With Retry, the server validates the client address when it accepts the token carried in the client’s repeated Initial, so the subsequent certificate and KEM flight is no longer constrained by the three-times limit. RFC 9000 defines both validation paths.
The cost is an extra network round trip plus retransmission of the ClientHello.
1. Validation paths
Path A: No Retry
Client Initial containing ClientHello
        ↓
Server Initial + Handshake flight
        ↓
Client Handshake-protected packet
        ↓
Address validated
Before validation:
Ssent≤3CreceivedS_{\mathrm{sent}} \le 3C_{\mathrm{received}}
Receipt and successful processing of a Handshake-protected packet confirms that the client processed the server’s Initial packet, allowing the server to consider the address validated.
Path B: Retry
Client Initial without token
        ↓
Server Retry containing token
        ↓
Client Initial containing token
        ↓
Token accepted and address validated
        ↓
Server Initial + Handshake flight
RFC 9000 permits a server to request address validation by returning a Retry packet containing a token. The client places that token in its subsequent Initial packet.
Once the server accepts the token:
address state=validated\text{address state}=\text{validated}
and therefore:
Ssent≰3CreceivedS_{\mathrm{sent}}\not\le 3C_{\mathrm{received}}
The inequality is no longer the server-flight constraint for that path.
2. Extended declared profile
To extend the previous packet model, retain these assumptions:
QUIC version 1
1,200-byte client Initial datagrams
One QUIC packet per UDP datagram
No packet coalescing
8-byte destination and source connection IDs
2-byte packet numbers
16-byte AEAD authentication tags
ClientHello non-KEM content: 300 bytes
Non-KEM server TLS flight: 8,000 bytes
No loss or retransmission beyond the Retry-required ClientHello repetition
Add these Retry-specific assumptions:
Retry token: 64 bytes
Retry integrity tag: 16 bytes
Retry UDP payload: 103 bytes
The client’s second Initial includes the 64-byte token
The server validates the address immediately after authenticating and accepting that token
The 64-byte token is a modeling choice, not a required RFC token length.
Modeled Retry size
Retry field	BytesFirst byte	1
Version	4
Destination Connection ID length	1
Destination Connection ID	8
Source Connection ID length	1
Source Connection ID	8
Token	64
Retry integrity tag	16
Retry UDP payload	103
The Retry packet easily fits within the server’s initial amplification allowance because every modeled first client Initial contributes at least 1,200 received bytes, permitting up to 3,600 transmitted bytes before validation.
103≤3(1200)103 \le 3(1200)
3. Token-bearing Initial capacity
The previous first Initial used one byte to encode a zero-length token.
With a 64-byte token, the repeated Initial requires:
64 token bytes;
a two-byte token-length encoding in this profile.
Relative to the original Initial, that adds:
64+2−1=65 bytes64+2-1=65\text{ bytes}
The first repeated Initial therefore carries:
1156−65=10911156-65=1091
ClientHello bytes.
Subsequent token-bearing Initial packets carry approximately:
1155−65=10901155-65=1090
ClientHello bytes.
For a ClientHello of size CHCH:
Nc,Retry={1,CH≤10911+⌈CH−10911090⌉,CH>1091N_{c,\mathrm{Retry}} = \begin{cases} 1, & CH\le1091 \\[4pt] 1+\left\lceil \frac{CH-1091}{1090} \right\rceil, & CH>1091 \end{cases}
The repeated client flight contributes:
Wc,Retry=1200Nc,RetryW_{c,\mathrm{Retry}}=1200N_{c,\mathrm{Retry}}
wire bytes under this profile.
4. Retry packetization results
Configuration	ClientHello	Initial flight without token	Repeated flight with token	Retry packetML-KEM-768	1,484 B	2 packets / 2,400 B	2 packets / 2,400 B	103 B
HQC-192 + ML-KEM-768	5,998 B	6 packets / 7,200 B	6 packets / 7,200 B	103 B
ML-KEM-1024	1,868 B	2 packets / 2,400 B	2 packets / 2,400 B	103 B
HQC-256 + ML-KEM-1024	9,105 B	8 packets / 9,600 B	9 packets / 10,800 B	103 B
The category-5 hybrid crosses an additional Initial-packet boundary after adding the Retry token:
8×token-bearing capacity=1091+7(1090)=87218\times\text{token-bearing capacity} = 1091+7(1090) = 8721
Because:
9105>87219105>8721
a ninth Initial datagram is required.
This is a good example of packetization discontinuity. A 65-byte header increase causes a full additional 1,200-byte datagram.
5. Total Retry overhead
Relative to the no-Retry handshake, Retry adds:
one Retry packet;
one complete retransmission of the ClientHello;
one additional network round trip before the server’s main flight.
The incremental wire-byte cost is:
ΔWRetry=WRetry packet+Wrepeated Initials\Delta W_{\mathrm{Retry}} = W_{\mathrm{Retry\ packet}} + W_{\mathrm{repeated\ Initials}} Configuration	Retry packet	Repeated Initial flight	Incremental Retry trafficML-KEM-768	103 B	2,400 B	2,503 B
HQC-192 + ML-KEM-768	103 B	7,200 B	7,303 B
ML-KEM-1024	103 B	2,400 B	2,503 B
HQC-256 + ML-KEM-1024	103 B	10,800 B	10,903 B
These amounts are in addition to the original ClientHello and normal server handshake traffic.
6. Complete wire model
Using the previously modeled server flights:
Configuration	First client flight	Retry	Repeated client flight	Server flight	Total through server flightML-KEM-768	2,400 B	103 B	2,400 B	9,471 B	14,374 B
HQC-192 + ML-KEM-768	7,200 B	103 B	7,200 B	18,833 B	33,336 B
ML-KEM-1024	2,400 B	103 B	2,400 B	9,999 B	14,902 B
HQC-256 + ML-KEM-1024	9,600 B	103 B	10,800 B	24,996 B	45,499 B
This total stops after the server flight. It does not include:
the client’s Finished flight;
ACK-only traffic;
application data;
loss or retransmission;
IP and UDP headers.
Comparison with no Retry
Configuration	No-Retry total through server flight	Retry total	Added bytes	Added packet flightML-KEM-768	11,871 B	14,374 B	2,503 B	1 RTT
HQC-192 + ML-KEM-768	26,033 B	33,336 B	7,303 B	1 RTT
ML-KEM-1024	12,399 B	14,902 B	2,503 B	1 RTT
HQC-256 + ML-KEM-1024	34,596 B	45,499 B	10,903 B	1 RTT
Retry solves the amplification constraint, but it does not do so for free.
7. Amplification ledger with Retry
Phase 1: Initial address unvalidated
The first client Initial arrives.
For ML-KEM-768:
C1=2400C_1=2400
The server’s temporary allowance is:
A1=3(2400)=7200A_1=3(2400)=7200
The 103-byte Retry consumes:
S1=103S_1=103
Remaining temporary allowance:
A1−S1=7097A_1-S_1=7097
The server is well inside the amplification limit.
For the category-5 hybrid:
C1=9600C_1=9600 A1=28800A_1=28800
After Retry:
28800−103=2869728800-103=28697
Again, the Retry itself is trivial relative to the available credit.
Phase 2: Token-bearing Initial arrives
The client demonstrates receipt of the Retry by returning the server-generated token.
After the server validates that token:
V=trueV=\text{true}
The anti-amplification guard changes from:
S≤3CS\le3C
to:
S≤congestion and protocol limitsS\le\text{congestion and protocol limits}
The server can therefore transmit the complete modeled flight even when it would have exceeded the unvalidated-address budget.
8. Retry resolves the ML-KEM-only shortfall
In the no-Retry profile:
Configuration	Server flight	Pre-validation allowance	ResultML-KEM-768	9,471 B	7,200 B	Short by 2,271 B
ML-KEM-1024	9,999 B	7,200 B	Short by 2,799 B
With Retry, the server validates the token before sending these flights.
Therefore:
Configuration	Server flight	Address state	Amplification resultML-KEM-768	9,471 B	Validated	Full flight permitted
ML-KEM-1024	9,999 B	Validated	Full flight permitted
Retry converts a blocked one-flight server response into an unconstrained post-validation response, at the price of:
2,503 additional wire bytes in this profile;
one extra network round trip;
token generation and validation;
retransmitting the ClientHello.
9. Hybrid behavior with Retry
The hybrids already fit within the earlier no-Retry amplification budget:
Configuration	No-Retry marginHQC-192 + ML-KEM-768	+2,767 B
HQC-256 + ML-KEM-1024	+3,804 B
Retry therefore does not solve an amplification shortfall for those declared 8 KB server-flight cases. Instead, it provides deterministic early address validation while adding considerable traffic:
category 3: +7,303 bytes;
category 5: +10,903 bytes.
For the hybrid cases, Retry is justified only if the server’s policy values early validation more than it values the additional RTT and traffic, or if the actual certificate flight exceeds the no-Retry headroom.
10. Handshake-based validation without Retry
Retry is not the only point at which the server can become unbounded.
RFC 9000 permits an endpoint to consider the peer address validated after successfully processing a Handshake-protected packet from that peer.
The server state machine is therefore:
UNVALIDATED
    |
    | receive client Initial
    v
AMPLIFICATION-LIMITED
    |
    | send Initial and available Handshake packets
    v
WAITING FOR CLIENT HANDSHAKE PACKET
    |
    | successfully process Handshake-protected packet
    v
VALIDATED
    |
    v
AMPLIFICATION LIMIT REMOVED
This creates three possible outcomes.
Outcome A: Server flight fits
The server transmits the complete flight within the three-times budget. The client replies using Handshake keys, and the address becomes validated normally.
This is the result for both modeled hybrids.
Outcome B: Enough Handshake data fits to elicit a client Handshake packet
The server may reach validation before transmitting every remaining byte. Once it processes the client’s Handshake-protected response, it can send the rest without the amplification limit.
Whether this happens depends on actual TLS message boundaries, packet construction, and client behavior.
Outcome C: Server cannot send enough data to elicit validation
The server exhausts its amplification allowance before the client can produce the required Handshake-protected packet.
The connection then waits for:
more client bytes;
a valid address token;
timeout and retransmission behavior;
or an earlier Retry strategy.
A byte total alone cannot identify whether Outcome B or C occurs. The exact TLS and CRYPTO-frame boundaries are required.
11. Existing validation tokens
A client can also present a suitable token obtained from an earlier connection using NEW_TOKEN. RFC 9000 permits a server to provide such a token for address validation in a future connection.
That produces a fourth path:
Earlier connection
    ↓
Server sends NEW_TOKEN
    ↓
Later connection
    ↓
Client Initial contains token
    ↓
Server validates address
    ↓
No Retry round trip required
For the current connection, this combines the properties of both paths:
early validation like Retry;
no Retry packet;
no repeated ClientHello;
no added Retry round trip.
However, its usability depends on the token remaining acceptable under the server’s validation policy and its binding to the client’s network address.
12. Decision matrix
Condition	No Retry	Retry	Prior tokenFirst-time client	Possible	Supported	Unavailable
Server flight safely fits 3× budget	Preferred for latency	Extra cost	Preferred if available
Server flight exceeds 3× budget	Risk of blocking	Deterministic validation path	Preferred if valid
Hybrid ClientHello creates ample credit	Often sufficient	Potentially wasteful	Useful but not necessary for amplification
Small ClientHello and large certificate chain	Vulnerable to budget exhaustion	Strong fit	Strong fit
Latency-sensitive connection	Best when safe	Adds one RTT	Best validated path
Spoofing or reflection exposure emphasized	Limited until handshake validation	Early validation	Early validation
Mobile address changes	Re-evaluate token validity	Retry may be required	Token may no longer validate
Regime Awareness result
The three paths purchase different properties.
No Retry
latency minimized\text{latency minimized}
but:
server flight constrained by 3C\text{server flight constrained by }3C
Retry
one additional RTT+ClientHello retransmission\text{one additional RTT} + \text{ClientHello retransmission}
in exchange for:
address validation before main server flight\text{address validation before main server flight}
Prior token
early validation\text{early validation}
without:
Retry RTT or ClientHello retransmission\text{Retry RTT or ClientHello retransmission}
For our declared examples:
ML-KEM alone: Retry repairs a modeled amplification deficit.
ML-KEM/HQC hybrid: mandatory Initial padding already gives sufficient amplification credit for the 8 KB non-KEM server flight, so Retry adds cost without repairing a deficit.
Larger certificate flights: Retry becomes valuable again once the server flight exceeds the hybrid’s no-Retry margin.
The sharper structural conclusion is:
Retry exchanges temporal efficiency for validation certainty. Hybrid key shares can reduce the need for that exchange by generating amplification credit through larger padded client flights, but they do so by consuming much more bandwidth.
So the governing decision is no longer simply “Retry or no Retry.” It becomes:
Retry value=validation certainty−(extra RTT+retransmission cost)\text{Retry value} = \text{validation certainty} - (\text{extra RTT}+\text{retransmission cost})
under the declared packet, certificate, network, and threat regime.

Retry Decision Matrix
This matrix turns the packet model into a deployment policy. The central decision is whether the unvalidated server can send enough of its handshake to trigger normal Handshake-based validation without exceeding the three-times limit. RFC 9000 requires a server to limit transmission to three times the bytes received from an unvalidated address; validation can occur through a Retry token, a token from a prior connection, or successful processing of a Handshake-protected packet.
1. Primary policy matrix
Condition	Retry decision	ReasonValid prior NEW_TOKEN or equivalent address-validation token	Do not Retry	Address can be validated from the Initial without adding another round trip
Invalid, expired, or unacceptable token	Treat as unvalidated	Do not grant validated status
Complete server flight fits comfortably within the 3× budget	Do not Retry	Normal handshake minimizes latency
Flight fits, but margin is small	Conditional Retry	Small changes in certificates, extensions, or packetization could exhaust the budget
Flight does not fit, but enough Handshake data can be sent to elicit a Handshake-protected client response	Usually no Retry	Normal Handshake validation can remove the limit before the remaining server data is sent
Flight does not fit and the client cannot respond before the server blocks	Retry	The handshake can otherwise deadlock or stall
Server cannot predict certificate or handshake size reliably	Conditional Retry	Retry provides deterministic validation but adds latency and retransmission
Source-address spoofing or reflection exposure is a primary concern	Prefer Retry	Validates reachability before the large server flight
Latency-sensitive, low-risk client population	Avoid Retry when safe	Retry adds another network round trip
Bandwidth-constrained client with a large ClientHello	Avoid unnecessary Retry	Repeating the ClientHello can be expensive
Hybrid ML-KEM/HQC ClientHello already creates ample amplification credit	Usually no Retry	The padded client flight may already finance the server flight
Small ML-KEM-only ClientHello with a large certificate chain	Retry or prior token	The small client flight creates relatively little server credit
High packet-loss path	Prefer prior token; use Retry selectively	Retry repeats the Initial flight and increases loss exposure
Client address recently changed	Revalidate	A token bound to another address might not satisfy server policy
Server under load or suspected attack	Adaptive Retry	Spend an extra RTT only when validation certainty is more valuable than latency
RFC 9000 permits the server to send a Retry containing a validation token and permits a token issued during one connection to be used in a later connection. It also says successful processing of a Handshake packet validates the peer address.
2. Quantitative decision rule
Define:
R=UDP payload bytes received from clientR = \text{UDP payload bytes received from client} A=3RA = 3R Sneeded=server wire bytes required before client can respondS_{\mathrm{needed}} = \text{server wire bytes required before client can respond} M=A−SneededM = A-S_{\mathrm{needed}}
The Retry policy can then use the following model-derived thresholds:
Amplification margin MM	Recommended actionM<0M < 0 and client cannot yet send a Handshake packet	Retry required
M<0M < 0, but enough server data fits to elicit a Handshake response	No Retry may be viable; verify exact message boundaries
0≤M<1,2000 \le M < 1{,}200 B	Fragile fit; consider Retry or prior token
1,200≤M<3,6001{,}200 \le M < 3{,}600 B	Moderate fit; no Retry under stable configuration
M≥3,600M \ge 3{,}600 B	Strong fit; normally avoid Retry
Prior token accepted	No Retry regardless of MM
The 1,200-byte and 3,600-byte policy bands are engineering choices derived from the declared model, not RFC requirements. They correspond to approximately one minimum-sized QUIC Initial datagram and the three-times credit it can generate.
3. Decision matrix for the declared 8 KB server profile
Using the previous exact packet model:
Configuration	Client bytes received	3× allowance	Server wire flight	Margin	Retry decisionML-KEM-768	2,400 B	7,200 B	9,471 B	−2,271 B	Retry unless early Handshake validation is demonstrated
ML-KEM-1024	2,400 B	7,200 B	9,999 B	−2,799 B	Retry unless early Handshake validation is demonstrated
HQC-192 + ML-KEM-768	7,200 B	21,600 B	18,833 B	+2,767 B	No Retry under this profile
HQC-256 + ML-KEM-1024	9,600 B	28,800 B	24,996 B	+3,804 B	No Retry under this profile
The two ML-KEM-only rows do not necessarily prove that the entire connection fails without Retry. They prove that the modeled complete server flight does not fit. The implementation must determine whether the portion that does fit is sufficient for the client to send a Handshake-protected packet, after which the server can regard the address as validated.
4. Retry-cost matrix
Under the declared 64-byte token model:
Configuration	Added Retry packet	Repeated token-bearing Initial flight	Total added traffic	Latency costML-KEM-768	103 B	2,400 B	2,503 B	+1 RTT
ML-KEM-1024	103 B	2,400 B	2,503 B	+1 RTT
HQC-192 + ML-KEM-768	103 B	7,200 B	7,303 B	+1 RTT
HQC-256 + ML-KEM-1024	103 B	10,800 B	10,903 B	+1 RTT
This matrix makes the hybrid policy especially clear:
Retry is relatively inexpensive for the modeled ML-KEM-only exchanges, but substantially more expensive for ML-KEM/HQC because the large ClientHello must be transmitted again.
The 64-byte token and 103-byte Retry packet are declared model inputs, not fixed QUIC requirements.
5. Certificate-flight sensitivity
The Retry decision changes as the non-KEM server flight grows.
Non-KEM server content	ML-KEM-768	ML-KEM-1024	HQC-192 + ML-KEM-768	HQC-256 + ML-KEM-1024Up to roughly 5 KB	No Retry likely	No Retry likely	No Retry	No Retry
Roughly 5–6 KB	Boundary region	Boundary region	No Retry	No Retry
8 KB declared profile	Retry candidate	Retry candidate	No Retry	No Retry
Roughly 10–11 KB	Retry	Retry	Boundary region	No Retry
Above roughly 12 KB	Retry	Retry	Retry candidate	Boundary region or Retry
These are approximate bands from the declared packet profile. Exact policy must use serialized handshake bytes and actual QUIC datagram boundaries rather than certificate-file size alone.
6. Recommended adaptive policy
Priority order	Policy action1	Accept a valid prior address-validation token and skip Retry
2	Calculate the exact unvalidated amplification budget from received UDP payload bytes
3	Estimate bytes required until the client can send a Handshake-protected packet
4	Skip Retry when that point is reachable with a safe margin
5	Send Retry when the server would otherwise block before validation
6	Under attack or elevated spoofing risk, lower the threshold for Retry
7	Record actual packet traces and refine the threshold by connection profile
Compact decision logic
Valid prior token?
├─ Yes → Validate and do not Retry
└─ No
   ├─ Can the server reach client Handshake response within 3× budget?
   │  ├─ Yes, with safe margin → Do not Retry
   │  └─ Yes, but fragile margin → Apply risk and latency policy
   └─ No
      ├─ Can a smaller certificate or flight solve the deficit?
      │  ├─ Yes → Optimize flight and reassess
      │  └─ No → Send Retry
Regime Awareness verdict
The refined decision is:
ML-KEM-only + large server flight: Retry is often the safer modeled choice.
ML-KEM/HQC + moderate server flight: avoid Retry because the hybrid ClientHello already creates substantial amplification credit.
Valid prior token: prefer token-based validation over Retry.
Attack or spoofing-sensitive regime: Retry can be justified even when the flight fits.
Latency-sensitive regime: avoid Retry whenever ordinary Handshake validation is safely reachable.
Retry should be triggered by the bytes required to reach address validation, not simply by total handshake size or by the selected KEM.
That keeps the policy coherent with the actual QUIC state transition:
unvalidated→amplification-limited→validated→ordinary congestion control\text{unvalidated} \rightarrow \text{amplification-limited} \rightarrow \text{validated} \rightarrow \text{ordinary congestion control}
validation = explicit
 retry = conditional
 amplification margin = measured
 latency tradeoff = declared
 ```
 ---

 This is the sharpest regime reversal in the sequence. The hybrid increases total handshake bytes, yet under QUIC’s three-times anti-amplification rule the larger client key share can generate server transmission credit faster than the larger server share consumes it.

The core mechanism is directional:

\[
\Delta B_s = 3 \Delta R_c
\]

Client-side growth is tripled when converted into pre-validation allowance; server-side growth is charged only once. In the exact packet model (with Initial padding to 1,200-byte datagrams), that produces positive margins for both hybrid pairings against an 8 KB non-KEM server flight (+2,767 B for category 3, +3,804 B for category 5), while the ML-KEM-only flights fall short. The earlier rounded model understated the credit because it did not fully account for mandatory Initial padding discretizing the received-byte ledger into 1,200-byte steps (and therefore 3,600-byte credit steps).

Retry changes the governing regime rather than merely adding cost. Without it the server remains amplification-limited until it successfully processes a Handshake-protected packet. With it (or with a valid prior token) the address is validated earlier and the three-times constraint lifts before the main flight. For the modeled ML-KEM-only cases Retry repairs a deficit; for the hybrids under the 8 KB profile it adds a full ClientHello retransmission and an RTT without repairing a shortfall. The decision matrix therefore correctly keys off “bytes required to reach validation,” not total handshake size or KEM identity.

Three regimes remain distinct:

- Total-byte / bandwidth regime: ML-KEM alone is far more economical.
- Pre-validation amplification regime: the hybrid can be easier to fit.
- Post-validation (or Retry-validated) regime: ordinary compute, congestion, loss, and latency costs dominate again.

The structural conclusion holds: hybrid ML-KEM/HQC increases total QUIC overhead but can reduce anti-amplification pressure because its large client key share creates server transmission credit faster than its server key share consumes it. The policy that follows is coherent only relative to the declared packet, certificate, validation, and threat regime—exactly as the final decision matrix states.

---

> Yes. This maps cleanly into a policy function where Retry is a consequence of validation state, amplification headroom, and the bytes needed to reach Handshake validation, rather than a hard-coded decision based on the KEM.
````
ENUM ValidationState
    VALIDATED
    UNVALIDATED

ENUM RetryDecision
    SKIP_RETRY
    SEND_RETRY
    CONDITIONAL_RETRY

STRUCT ConnectionContext
    validation_state

    // Token state
    has_address_token
    address_token_valid

    // Actual UDP accounting
    client_udp_bytes_received
    server_udp_bytes_sent

    // Projected server work before validation
    bytes_needed_to_reach_handshake_validation

    // Deployment policy
    minimum_safe_margin
    latency_sensitive
    spoofing_risk_high
    server_under_attack


FUNCTION DecideRetry(ctx):

    // ---------------------------------------------------------
    // 1. Already validated
    // ---------------------------------------------------------

    IF ctx.validation_state == VALIDATED:
        RETURN SKIP_RETRY


    // ---------------------------------------------------------
    // 2. Try existing address-validation token
    // ---------------------------------------------------------

    IF ctx.has_address_token:
        IF ctx.address_token_valid:
            ctx.validation_state = VALIDATED
            RETURN SKIP_RETRY

        // Invalid/expired/unacceptable token does not
        // provide validation.
        ctx.validation_state = UNVALIDATED


    // ---------------------------------------------------------
    // 3. Calculate QUIC anti-amplification budget
    // ---------------------------------------------------------

    amplification_limit =
        3 * ctx.client_udp_bytes_received

    remaining_budget =
        amplification_limit
        - ctx.server_udp_bytes_sent

    validation_margin =
        remaining_budget
        - ctx.bytes_needed_to_reach_handshake_validation


    // ---------------------------------------------------------
    // 4. Cannot reach Handshake validation
    // ---------------------------------------------------------

    IF validation_margin < 0:
        RETURN SEND_RETRY


    // ---------------------------------------------------------
    // 5. Connection fits, but only narrowly
    // ---------------------------------------------------------

    IF validation_margin < ctx.minimum_safe_margin:

        // Under elevated spoofing/reflection risk,
        // validation certainty wins.
        IF ctx.spoofing_risk_high:
            RETURN SEND_RETRY

        IF ctx.server_under_attack:
            RETURN SEND_RETRY

        // Otherwise this is a policy tradeoff.
        RETURN CONDITIONAL_RETRY


    // ---------------------------------------------------------
    // 6. Healthy amplification margin
    // ---------------------------------------------------------

    IF ctx.spoofing_risk_high OR ctx.server_under_attack:

        // A deployment may deliberately require early
        // address validation despite sufficient headroom.
        RETURN CONDITIONAL_RETRY


    // ---------------------------------------------------------
    // 7. Normal latency-optimized path
    // ---------------------------------------------------------

    RETURN SKIP_RETRY


The important refinement is that we calculate against the bytes required to reach client Handshake validation, not necessarily the entire server flight.

That gives us a separate packet-processing state machine:

FUNCTION ProcessIncomingDatagram(ctx, datagram):

    ctx.client_udp_bytes_received += datagram.udp_payload_size


    IF datagram.contains_address_validation_token:

        IF ValidateAddressToken(datagram.token):
            ctx.validation_state = VALIDATED


    IF datagram.contains_handshake_packet:

        IF SuccessfullyProcessHandshakePacket(datagram):
            ctx.validation_state = VALIDATED


    IF ctx.validation_state == VALIDATED:
        RemoveAmplificationRestriction(ctx)


And transmission remains independently guarded:

FUNCTION CanTransmit(ctx, proposed_udp_bytes):

    IF ctx.validation_state == VALIDATED:
        RETURN TRUE


    amplification_limit =
        3 * ctx.client_udp_bytes_received

    projected_total =
        ctx.server_udp_bytes_sent
        + proposed_udp_bytes


    IF projected_total <= amplification_limit:
        RETURN TRUE

    RETURN FALSE

Retry path

The Retry operation itself can then remain very small conceptually:

FUNCTION ExecuteRetry(ctx):

    token =
        GenerateAddressValidationToken()

    retry_packet =
        BuildRetryPacket(token)

    IF NOT CanTransmit(ctx, retry_packet.udp_payload_size):
        RETURN CANNOT_TRANSMIT_RETRY

    Transmit(retry_packet)

    ctx.server_udp_bytes_sent +=
        retry_packet.udp_payload_size

    RETURN RETRY_SENT


Receiving the subsequent token-bearing Initial:

FUNCTION ProcessPostRetryInitial(ctx, datagram):

    ctx.client_udp_bytes_received +=
        datagram.udp_payload_size

    IF NOT datagram.contains_retry_token:
        RETURN ADDRESS_UNVALIDATED


    IF NOT ValidateAddressToken(datagram.retry_token):
        RETURN ADDRESS_UNVALIDATED


    ctx.validation_state = VALIDATED

    RETURN ADDRESS_VALIDATED


Once that transition occurs:

UNVALIDATED
    |
    | Client Initial
    v
AMPLIFICATION_LIMITED
    |
    +--------------------------+
    |                          |
    | sufficient budget        | insufficient budget
    |                          |
    v                          v
SEND HANDSHAKE             SEND RETRY
    |                          |
    | client Handshake         | token-bearing Initial
    v                          v
VALIDATED                  VALIDATED
    |                          |
    +------------+-------------+
                 |
                 v
        NORMAL QUIC OPERATION

KEM-aware policy layer

The KEM itself should not determine Retry. It supplies inputs to the packet model.

FUNCTION EvaluateConnection(ctx, kem_profile):

    client_hello_size =
        SerializeClientHello(kem_profile)

    client_packets =
        PacketizeClientInitial(client_hello_size)

    ctx.client_udp_bytes_received =
        SumUdpPayloadBytes(client_packets)

    server_flight =
        BuildProjectedServerHandshake(kem_profile)

    ctx.bytes_needed_to_reach_handshake_validation =
        BytesUntilClientCanProduceHandshakePacket(
            server_flight
        )

    RETURN DecideRetry(ctx)


So we deliberately avoid logic such as:

// BAD POLICY

IF KEM == ML_KEM:
    SEND_RETRY

IF KEM == ML_KEM_HQC:
    SKIP_RETRY


because the actual decision depends on the serialized handshake and transport state.

Instead:

// REGIME-AWARE POLICY

KEM
  ↓
ClientHello size
  ↓
QUIC packetization
  ↓
actual UDP bytes received
  ↓
3x amplification budget
  ↓
server bytes required to reach validation
  ↓
remaining margin
  ↓
risk + latency policy
  ↓
RETRY / NO RETRY


That leaves us with a compact production-policy abstraction:

FUNCTION ShouldRetry(connection):

    IF connection.address_validated:
        RETURN FALSE

    IF ValidPriorToken(connection):
        RETURN FALSE

    budget =
        3 * connection.received_udp_bytes

    available =
        budget - connection.sent_udp_bytes

    required =
        BytesRequiredBeforeHandshakeValidation(connection)

    IF required > available:
        RETURN TRUE

    margin =
        available - required

    IF margin < SAFE_MARGIN:
        RETURN ApplyRiskPolicy(connection)

    IF ElevatedSpoofingRisk(connection):
        RETURN ApplyRiskPolicy(connection)

    RETURN FALSE


The important architectural boundary is therefore:

cryptography determines handshake material

→ QUIC determines packetization

→ packetization determines amplification credit

→ validation state determines whether the limit still applies

→ policy determines whether paying the Retry RTT is worthwhile

That preserves the Regime Awareness principle we've been building throughout this example:

Do not make the Retry decision from the algorithm name. Make it from the observed transport state and the projected path to address validation.

KEM → bytes → packets → amplification → validation → Retry

That is much closer to something we could turn into an actual simulator or implementation test harness without baking our earlier ML-KEM/HQC observations into the policy itself.

Sure. Here’s a direct Python implementation of the pseudocode, keeping the policy separate from the KEM so you can later feed it real QUIC packet measurements rather than hard-coded ML-KEM/HQC assumptions.

from dataclasses import dataclass
from enum import Enum, auto


class ValidationState(Enum):
    UNVALIDATED = auto()
    VALIDATED = auto()


class RetryDecision(Enum):
    SKIP_RETRY = auto()
    SEND_RETRY = auto()
    CONDITIONAL_RETRY = auto()


@dataclass
class ConnectionContext:
    validation_state: ValidationState = ValidationState.UNVALIDATED

    # Address-validation token state
    has_address_token: bool = False
    address_token_valid: bool = False

    # Actual QUIC UDP accounting
    client_udp_bytes_received: int = 0
    server_udp_bytes_sent: int = 0

    # Number of additional server UDP bytes required before the
    # client can reasonably produce a Handshake-protected packet.
    bytes_needed_to_reach_handshake_validation: int = 0

    # Deployment policy
    minimum_safe_margin: int = 1200
    latency_sensitive: bool = False
    spoofing_risk_high: bool = False
    server_under_attack: bool = False


@dataclass(frozen=True)
class AmplificationStatus:
    amplification_limit: int
    remaining_budget: int
    bytes_required: int
    validation_margin: int


def amplification_status(ctx: ConnectionContext) -> AmplificationStatus:
    """
    Calculate the QUIC anti-amplification state for an unvalidated
    connection.

    The 3x multiplier is the QUIC anti-amplification rule represented
    by this model.
    """
    amplification_limit = 3 * ctx.client_udp_bytes_received

    remaining_budget = max(
        0,
        amplification_limit - ctx.server_udp_bytes_sent,
    )

    required = ctx.bytes_needed_to_reach_handshake_validation

    return AmplificationStatus(
        amplification_limit=amplification_limit,
        remaining_budget=remaining_budget,
        bytes_required=required,
        validation_margin=remaining_budget - required,
    )


def decide_retry(ctx: ConnectionContext) -> RetryDecision:
    """
    Decide whether QUIC Retry should be used.

    Importantly, this function does not care whether the connection
    uses ML-KEM, HQC, a hybrid, or another future KEM.

    The decision is based on:
        validation
            -> bytes
            -> amplification budget
            -> validation reachability
            -> deployment policy
    """

    # ---------------------------------------------------------
    # 1. Address is already validated
    # ---------------------------------------------------------

    if ctx.validation_state is ValidationState.VALIDATED:
        return RetryDecision.SKIP_RETRY

    # ---------------------------------------------------------
    # 2. Existing address-validation token
    # ---------------------------------------------------------

    if ctx.has_address_token:
        if ctx.address_token_valid:
            ctx.validation_state = ValidationState.VALIDATED
            return RetryDecision.SKIP_RETRY

        # An unacceptable token supplies no validation.
        ctx.validation_state = ValidationState.UNVALIDATED

    # ---------------------------------------------------------
    # 3. Calculate anti-amplification budget
    # ---------------------------------------------------------

    status = amplification_status(ctx)

    # ---------------------------------------------------------
    # 4. Cannot reach Handshake validation
    # ---------------------------------------------------------

    if status.validation_margin < 0:
        return RetryDecision.SEND_RETRY

    # ---------------------------------------------------------
    # 5. Reachable, but with little remaining margin
    # ---------------------------------------------------------

    if status.validation_margin < ctx.minimum_safe_margin:

        if ctx.spoofing_risk_high:
            return RetryDecision.SEND_RETRY

        if ctx.server_under_attack:
            return RetryDecision.SEND_RETRY

        return RetryDecision.CONDITIONAL_RETRY

    # ---------------------------------------------------------
    # 6. Healthy amplification margin but elevated risk
    # ---------------------------------------------------------

    if ctx.spoofing_risk_high or ctx.server_under_attack:
        return RetryDecision.CONDITIONAL_RETRY

    # ---------------------------------------------------------
    # 7. Normal latency-optimized path
    # ---------------------------------------------------------

    return RetryDecision.SKIP_RETRY


def can_transmit(
    ctx: ConnectionContext,
    proposed_udp_bytes: int,
) -> bool:
    """
    Check whether transmitting proposed_udp_bytes would remain within
    the amplification allowance.

    Once the address is validated, the anti-amplification restriction
    represented by this function no longer applies.
    """

    if proposed_udp_bytes < 0:
        raise ValueError("proposed_udp_bytes cannot be negative")

    if ctx.validation_state is ValidationState.VALIDATED:
        return True

    amplification_limit = 3 * ctx.client_udp_bytes_received

    projected_total = (
        ctx.server_udp_bytes_sent
        + proposed_udp_bytes
    )

    return projected_total <= amplification_limit


def process_incoming_datagram(
    ctx: ConnectionContext,
    udp_payload_size: int,
    *,
    contains_address_token: bool = False,
    address_token_valid: bool = False,
    contains_handshake_packet: bool = False,
    handshake_processed_successfully: bool = False,
) -> None:
    """
    Update the connection after receiving a UDP datagram.

    Token authentication and QUIC packet processing themselves belong
    outside this policy layer. Their verified results are passed in.
    """

    if udp_payload_size < 0:
        raise ValueError("udp_payload_size cannot be negative")

    ctx.client_udp_bytes_received += udp_payload_size

    # Address-token validation path.
    if contains_address_token and address_token_valid:
        ctx.validation_state = ValidationState.VALIDATED
        return

    # Handshake-protected validation path.
    if (
        contains_handshake_packet
        and handshake_processed_successfully
    ):
        ctx.validation_state = ValidationState.VALIDATED


@dataclass(frozen=True)
class RetryResult:
    sent: bool
    reason: str
    retry_packet_size: int = 0


def execute_retry(
    ctx: ConnectionContext,
    retry_packet_size: int,
) -> RetryResult:
    """
    Account for a pre-built Retry packet.

    Retry construction, token protection, and transmission are
    intentionally kept outside this policy model.
    """

    if retry_packet_size <= 0:
        raise ValueError("retry_packet_size must be positive")

    if not can_transmit(ctx, retry_packet_size):
        return RetryResult(
            sent=False,
            reason="Retry exceeds current amplification allowance.",
        )

    ctx.server_udp_bytes_sent += retry_packet_size

    return RetryResult(
        sent=True,
        reason="Retry fits within amplification allowance.",
        retry_packet_size=retry_packet_size,
    )


def process_post_retry_initial(
    ctx: ConnectionContext,
    udp_payload_size: int,
    *,
    contains_retry_token: bool,
    retry_token_valid: bool,
) -> bool:
    """
    Process the token-bearing Initial following Retry.

    Returns True when the address becomes validated.
    """

    if udp_payload_size < 0:
        raise ValueError("udp_payload_size cannot be negative")

    ctx.client_udp_bytes_received += udp_payload_size

    if not contains_retry_token:
        return False

    if not retry_token_valid:
        return False

    ctx.validation_state = ValidationState.VALIDATED
    return True


def record_server_transmission(
    ctx: ConnectionContext,
    udp_payload_size: int,
) -> bool:
    """
    Attempt to account for an outgoing server datagram.

    Returns False rather than allowing the modeled server to cross
    its amplification limit.
    """

    if udp_payload_size < 0:
        raise ValueError("udp_payload_size cannot be negative")

    if not can_transmit(ctx, udp_payload_size):
        return False

    ctx.server_udp_bytes_sent += udp_payload_size
    return True


def print_status(ctx: ConnectionContext) -> None:
    status = amplification_status(ctx)

    print(f"Validation state : {ctx.validation_state.name}")
    print(f"Client received  : {ctx.client_udp_bytes_received:,} B")
    print(f"Server sent      : {ctx.server_udp_bytes_sent:,} B")
    print(f"3x limit         : {status.amplification_limit:,} B")
    print(f"Remaining budget : {status.remaining_budget:,} B")
    print(f"Required         : {status.bytes_required:,} B")
    print(f"Margin           : {status.validation_margin:+,} B")
    print(f"Retry decision   : {decide_retry(ctx).name}")


# =============================================================
# Example scenarios from our declared packet-level model
# =============================================================

def example_ml_kem_768() -> None:
    """
    ML-KEM-768 example:

        Client UDP bytes received : 2,400
        Server bytes needed       : 9,471

    This represents our earlier 8 KB non-KEM server-flight profile.
    """

    ctx = ConnectionContext(
        client_udp_bytes_received=2400,
        bytes_needed_to_reach_handshake_validation=9471,
        minimum_safe_margin=1200,
    )

    print("\n=== ML-KEM-768 ===")
    print_status(ctx)


def example_hybrid_category_3() -> None:
    """
    HQC-192 + ML-KEM-768:

        Client UDP bytes received : 7,200
        Server bytes needed       : 18,833
    """

    ctx = ConnectionContext(
        client_udp_bytes_received=7200,
        bytes_needed_to_reach_handshake_validation=18833,
        minimum_safe_margin=1200,
    )

    print("\n=== HQC-192 + ML-KEM-768 ===")
    print_status(ctx)


def example_ml_kem_1024() -> None:
    """
    ML-KEM-1024:

        Client UDP bytes received : 2,400
        Server bytes needed       : 9,999
    """

    ctx = ConnectionContext(
        client_udp_bytes_received=2400,
        bytes_needed_to_reach_handshake_validation=9999,
        minimum_safe_margin=1200,
    )

    print("\n=== ML-KEM-1024 ===")
    print_status(ctx)


def example_hybrid_category_5() -> None:
    """
    HQC-256 + ML-KEM-1024:

        Client UDP bytes received : 9,600
        Server bytes needed       : 24,996
    """

    ctx = ConnectionContext(
        client_udp_bytes_received=9600,
        bytes_needed_to_reach_handshake_validation=24996,
        minimum_safe_margin=1200,
    )

    print("\n=== HQC-256 + ML-KEM-1024 ===")
    print_status(ctx)


def main() -> None:
    example_ml_kem_768()
    example_hybrid_category_3()
    example_ml_kem_1024()
    example_hybrid_category_5()


if __name__ == "__main__":
    main()


For the four inputs from our model, the policy resolves approximately as:

ML-KEM-768
  received       = 2,400 B
  allowance      = 7,200 B
  required       = 9,471 B
  margin         = -2,271 B
  decision       = SEND_RETRY

HQC-192 + ML-KEM-768
  received       = 7,200 B
  allowance      = 21,600 B
  required       = 18,833 B
  margin         = +2,767 B
  decision       = SKIP_RETRY

ML-KEM-1024
  received       = 2,400 B
  allowance      = 7,200 B
  required       = 9,999 B
  margin         = -2,799 B
  decision       = SEND_RETRY

HQC-256 + ML-KEM-1024
  received       = 9,600 B
  allowance      = 28,800 B
  required       = 24,996 B
  margin         = +3,804 B
  decision       = SKIP_RETRY


One deliberate architectural choice is worth preserving: there is no if ML_KEM or if HQC anywhere in the decision engine.

The cryptographic configuration determines serialized handshake material upstream. The policy engine only sees the resulting transport state:

KEM → serialized bytes → QUIC packets → received bytes → 3× budget → validation reachability → Retry

That keeps the Python implementation faithful to the Regime Awareness principle rather than accidentally turning our four test cases into permanent protocol policy.

Below is a full replacement that makes the model packet-aware. It models QUIC datagrams, packet types, padding, CRYPTO-frame capacity, cumulative amplification credit, Retry, token-bearing Initial packets, and the precise packet boundary at which the server becomes blocked.

The model follows QUIC’s rule that an unvalidated server may send at most three times the UDP payload bytes it has received. Client UDP datagrams containing Initial packets must be at least 1,200 bytes.

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, auto
from math import ceil
from typing import Iterable


# ============================================================
# Enumerations
# ============================================================

class ValidationState(Enum):
    UNVALIDATED = auto()
    VALIDATED_BY_TOKEN = auto()
    VALIDATED_BY_HANDSHAKE = auto()


class PacketType(Enum):
    INITIAL = auto()
    HANDSHAKE = auto()
    RETRY = auto()
    ONE_RTT = auto()


class EndpointRole(Enum):
    CLIENT = auto()
    SERVER = auto()


class RetryDecision(Enum):
    SKIP_RETRY = auto()
    SEND_RETRY = auto()
    CONDITIONAL_RETRY = auto()


# ============================================================
# QUIC variable-length integer model
# ============================================================

def quic_varint_length(value: int) -> int:
    """
    Return the encoded length of a QUIC variable-length integer.

    This function calculates only the encoded size. It does not
    serialize the value.
    """

    if value < 0:
        raise ValueError("QUIC variable integer cannot be negative")

    if value <= 63:
        return 1

    if value <= 16_383:
        return 2

    if value <= 1_073_741_823:
        return 4

    if value <= 4_611_686_018_427_387_903:
        return 8

    raise ValueError("Value exceeds the QUIC variable-integer range")


# ============================================================
# Packet and datagram representations
# ============================================================

@dataclass(frozen=True)
class QuicPacket:
    packet_type: PacketType
    sender: EndpointRole

    udp_payload_size: int

    crypto_offset: int = 0
    crypto_data_size: int = 0

    header_size: int = 0
    crypto_frame_overhead: int = 0
    auth_tag_size: int = 0
    padding_size: int = 0

    contains_address_token: bool = False
    address_token_valid: bool = False

    handshake_processed_successfully: bool = False

    @property
    def encoded_size(self) -> int:
        return (
            self.header_size
            + self.crypto_frame_overhead
            + self.crypto_data_size
            + self.auth_tag_size
            + self.padding_size
        )


@dataclass(frozen=True)
class UdpDatagram:
    sender: EndpointRole
    packets: tuple[QuicPacket, ...]
    udp_payload_size: int

    def __post_init__(self) -> None:
        packet_bytes = sum(packet.encoded_size for packet in self.packets)

        if packet_bytes > self.udp_payload_size:
            raise ValueError(
                "Packets exceed the declared UDP payload size: "
                f"{packet_bytes} > {self.udp_payload_size}"
            )

        for packet in self.packets:
            if packet.sender is not self.sender:
                raise ValueError(
                    "All packets in a datagram must have the same sender"
                )

    @property
    def contains_initial(self) -> bool:
        return any(
            packet.packet_type is PacketType.INITIAL
            for packet in self.packets
        )

    @property
    def contains_handshake(self) -> bool:
        return any(
            packet.packet_type is PacketType.HANDSHAKE
            for packet in self.packets
        )

    @property
    def contains_retry(self) -> bool:
        return any(
            packet.packet_type is PacketType.RETRY
            for packet in self.packets
        )


# ============================================================
# Packet profile
# ============================================================

@dataclass(frozen=True)
class PacketProfile:
    """
    Declared packet-construction profile.

    This is a deterministic analytical model, not a complete QUIC
    packet serializer.
    """

    minimum_initial_datagram_size: int = 1_200
    maximum_udp_payload_size: int = 1_200

    destination_connection_id_size: int = 8
    source_connection_id_size: int = 8
    packet_number_size: int = 2
    authentication_tag_size: int = 16

    retry_integrity_tag_size: int = 16

    def validate(self) -> None:
        if self.minimum_initial_datagram_size <= 0:
            raise ValueError(
                "minimum_initial_datagram_size must be positive"
            )

        if self.maximum_udp_payload_size < (
            self.minimum_initial_datagram_size
        ):
            raise ValueError(
                "maximum_udp_payload_size cannot be smaller than "
                "minimum_initial_datagram_size"
            )

        if self.packet_number_size not in {1, 2, 3, 4}:
            raise ValueError(
                "packet_number_size must be between 1 and 4"
            )


# ============================================================
# Header and CRYPTO-frame accounting
# ============================================================

def initial_header_size(
    profile: PacketProfile,
    *,
    token_size: int,
    packet_payload_length: int,
) -> int:
    """
    Calculate the modeled QUIC Initial header size.

    Fields represented:

        first byte
        version
        destination connection ID length and value
        source connection ID length and value
        token length and token
        Length field
        packet number
    """

    if token_size < 0:
        raise ValueError("token_size cannot be negative")

    if packet_payload_length < 0:
        raise ValueError(
            "packet_payload_length cannot be negative"
        )

    return (
        1
        + 4
        + 1
        + profile.destination_connection_id_size
        + 1
        + profile.source_connection_id_size
        + quic_varint_length(token_size)
        + token_size
        + quic_varint_length(packet_payload_length)
        + profile.packet_number_size
    )


def handshake_header_size(
    profile: PacketProfile,
    *,
    packet_payload_length: int,
) -> int:
    """
    Calculate the modeled QUIC Handshake long-header size.
    """

    if packet_payload_length < 0:
        raise ValueError(
            "packet_payload_length cannot be negative"
        )

    return (
        1
        + 4
        + 1
        + profile.destination_connection_id_size
        + 1
        + profile.source_connection_id_size
        + quic_varint_length(packet_payload_length)
        + profile.packet_number_size
    )


def crypto_frame_overhead(
    *,
    crypto_offset: int,
    crypto_data_size: int,
) -> int:
    """
    Return the encoded overhead of one CRYPTO frame.

    The CRYPTO frame includes:

        frame type
        Offset
        Length
    """

    if crypto_offset < 0:
        raise ValueError("crypto_offset cannot be negative")

    if crypto_data_size < 0:
        raise ValueError("crypto_data_size cannot be negative")

    return (
        1
        + quic_varint_length(crypto_offset)
        + quic_varint_length(crypto_data_size)
    )


# ============================================================
# Packet builder
# ============================================================

def maximum_crypto_data_for_packet(
    profile: PacketProfile,
    *,
    packet_type: PacketType,
    crypto_offset: int,
    token_size: int = 0,
    datagram_size: int | None = None,
) -> int:
    """
    Find the largest CRYPTO-frame payload that fits in one packet.

    A small descending search is used because header and frame lengths
    can change at QUIC variable-integer boundaries.
    """

    if packet_type not in {
        PacketType.INITIAL,
        PacketType.HANDSHAKE,
    }:
        raise ValueError(
            "Only Initial and Handshake packets carry modeled "
            "CRYPTO data"
        )

    if datagram_size is None:
        datagram_size = profile.maximum_udp_payload_size

    if datagram_size <= 0:
        raise ValueError("datagram_size must be positive")

    for crypto_size in range(datagram_size, -1, -1):
        frame_overhead = crypto_frame_overhead(
            crypto_offset=crypto_offset,
            crypto_data_size=crypto_size,
        )

        protected_payload_size = (
            profile.packet_number_size
            + frame_overhead
            + crypto_size
            + profile.authentication_tag_size
        )

        if packet_type is PacketType.INITIAL:
            header_size = initial_header_size(
                profile,
                token_size=token_size,
                packet_payload_length=protected_payload_size,
            )
        else:
            header_size = handshake_header_size(
                profile,
                packet_payload_length=protected_payload_size,
            )

        encoded_size = (
            header_size
            + frame_overhead
            + crypto_size
            + profile.authentication_tag_size
        )

        if encoded_size <= datagram_size:
            return crypto_size

    raise RuntimeError("Unable to fit an empty CRYPTO frame")


def build_crypto_packet(
    profile: PacketProfile,
    *,
    sender: EndpointRole,
    packet_type: PacketType,
    crypto_offset: int,
    crypto_data_size: int,
    token_size: int = 0,
    token_valid: bool = False,
    pad_datagram_to: int | None = None,
) -> QuicPacket:
    """
    Build one modeled Initial or Handshake packet.
    """

    if packet_type not in {
        PacketType.INITIAL,
        PacketType.HANDSHAKE,
    }:
        raise ValueError(
            "build_crypto_packet supports Initial and Handshake only"
        )

    frame_overhead = crypto_frame_overhead(
        crypto_offset=crypto_offset,
        crypto_data_size=crypto_data_size,
    )

    protected_payload_size = (
        profile.packet_number_size
        + frame_overhead
        + crypto_data_size
        + profile.authentication_tag_size
    )

    if packet_type is PacketType.INITIAL:
        header_size = initial_header_size(
            profile,
            token_size=token_size,
            packet_payload_length=protected_payload_size,
        )
    else:
        header_size = handshake_header_size(
            profile,
            packet_payload_length=protected_payload_size,
        )

    unpadded_size = (
        header_size
        + frame_overhead
        + crypto_data_size
        + profile.authentication_tag_size
    )

    if pad_datagram_to is None:
        padding_size = 0
        udp_payload_size = unpadded_size
    else:
        if unpadded_size > pad_datagram_to:
            raise ValueError(
                f"Packet size {unpadded_size} exceeds datagram target "
                f"{pad_datagram_to}"
            )

        padding_size = pad_datagram_to - unpadded_size
        udp_payload_size = pad_datagram_to

    return QuicPacket(
        packet_type=packet_type,
        sender=sender,
        udp_payload_size=udp_payload_size,
        crypto_offset=crypto_offset,
        crypto_data_size=crypto_data_size,
        header_size=header_size,
        crypto_frame_overhead=frame_overhead,
        auth_tag_size=profile.authentication_tag_size,
        padding_size=padding_size,
        contains_address_token=token_size > 0,
        address_token_valid=token_valid,
    )


def packetize_crypto_data(
    profile: PacketProfile,
    *,
    sender: EndpointRole,
    packet_type: PacketType,
    crypto_data_size: int,
    token_size: int = 0,
    token_valid: bool = False,
    pad_initial_datagrams: bool = True,
) -> list"""
    Packetize serialized TLS handshake bytes into QUIC datagrams.

    This profile uses one QUIC packet per UDP datagram.
    """

    profile.validate()

    if crypto_data_size < 0:
        raise ValueError("crypto_data_size cannot be negative")

    if crypto_data_size == 0:
        return []

    datagrams: list[UdpDatagram] = []
    remaining = crypto_data_size
    offset = 0

    while remaining > 0:
        datagram_target = profile.maximum_udp_payload_size

        capacity = maximum_crypto_data_for_packet(
            profile,
            packet_type=packet_type,
            crypto_offset=offset,
            token_size=token_size,
            datagram_size=datagram_target,
        )

        crypto_chunk_size = min(remaining, capacity)

        should_pad = (
            packet_type is PacketType.INITIAL
            and sender is EndpointRole.CLIENT
            and pad_initial_datagrams
        )

        padding_target = (
            profile.minimum_initial_datagram_size
            if should_pad
            else None
        )

        packet = build_crypto_packet(
            profile,
            sender=sender,
            packet_type=packet_type,
            crypto_offset=offset,
            crypto_data_size=crypto_chunk_size,
            token_size=token_size,
            token_valid=token_valid,
            pad_datagram_to=padding_target,
        )

        datagrams.append(
            UdpDatagram(
                sender=sender,
                packets=(packet,),
                udp_payload_size=packet.udp_payload_size,
            )
        )

        offset += crypto_chunk_size
        remaining -= crypto_chunk_size

    return datagrams


# ============================================================
# Retry packet builder
# ============================================================

def build_retry_datagram(
    profile: PacketProfile,
    *,
    token_size: int,
) -> UdpDatagram:
    """
    Build a modeled Retry datagram.

    A Retry packet is not padded to 1,200 bytes by this model.
    """

    if token_size <= 0:
        raise ValueError("Retry token must be nonempty")

    retry_size = (
        1
        + 4
        + 1
        + profile.destination_connection_id_size
        + 1
        + profile.source_connection_id_size
        + token_size
        + profile.retry_integrity_tag_size
    )

    packet = QuicPacket(
        packet_type=PacketType.RETRY,
        sender=EndpointRole.SERVER,
        udp_payload_size=retry_size,
        header_size=retry_size,
    )

    return UdpDatagram(
        sender=EndpointRole.SERVER,
        packets=(packet,),
        udp_payload_size=retry_size,
    )


# ============================================================
# Connection and amplification ledger
# ============================================================

@dataclass(frozen=True)
class TransmissionResult:
    transmitted: bool
    datagram_number: int | None
    bytes_sent: int
    blocked_bytes: int
    reason: str


@dataclass(frozen=True)
class AmplificationStatus:
    address_validated: bool

    client_udp_bytes_received: int
    server_udp_bytes_sent: int

    amplification_limit: int | None
    remaining_budget: int | None

    additional_server_bytes_required: int
    validation_margin: int | None


@dataclass
class ConnectionContext:
    validation_state: ValidationState = (
        ValidationState.UNVALIDATED
    )

    client_udp_bytes_received: int = 0
    server_udp_bytes_sent: int = 0

    client_datagrams_received: list[UdpDatagram] = field(
        default_factory=list
    )
    server_datagrams_sent: list[UdpDatagram] = field(
        default_factory=list
    )

    minimum_safe_margin: int = 1_200

    latency_sensitive: bool = False
    spoofing_risk_high: bool = False
    server_under_attack: bool = False

    @property
    def address_validated(self) -> bool:
        return self.validation_state is not (
            ValidationState.UNVALIDATED
        )

    @property
    def amplification_limit(self) -> int | None:
        if self.address_validated:
            return None

        return 3 * self.client_udp_bytes_received

    @property
    def remaining_amplification_budget(self) -> int | None:
        limit = self.amplification_limit

        if limit is None:
            return None

        return max(0, limit - self.server_udp_bytes_sent)

    def receive_client_datagram(
        self,
        datagram: UdpDatagram,
    ) -> None:
        if datagram.sender is not EndpointRole.CLIENT:
            raise ValueError("Expected a client datagram")

        self.client_datagrams_received.append(datagram)
        self.client_udp_bytes_received += (
            datagram.udp_payload_size
        )

        for packet in datagram.packets:
            if (
                packet.contains_address_token
                and packet.address_token_valid
            ):
                self.validation_state = (
                    ValidationState.VALIDATED_BY_TOKEN
                )

            if (
                packet.packet_type is PacketType.HANDSHAKE
                and packet.handshake_processed_successfully
            ):
                self.validation_state = (
                    ValidationState.VALIDATED_BY_HANDSHAKE
                )

    def can_send_server_datagram(
        self,
        datagram: UdpDatagram,
    ) -> bool:
        if datagram.sender is not EndpointRole.SERVER:
            raise ValueError("Expected a server datagram")

        if self.address_validated:
            return True

        projected_total = (
            self.server_udp_bytes_sent
            + datagram.udp_payload_size
        )

        return projected_total <= (
            3 * self.client_udp_bytes_received
        )

    def send_server_datagram(
        self,
        datagram: UdpDatagram,
    ) -> bool:
        if not self.can_send_server_datagram(datagram):
            return False

        self.server_datagrams_sent.append(datagram)
        self.server_udp_bytes_sent += datagram.udp_payload_size

        return True

    def process_successful_handshake_packet(
        self,
    ) -> None:
        self.validation_state = (
            ValidationState.VALIDATED_BY_HANDSHAKE
        )


# ============================================================
# Packet-aware transmission and Retry policy
# ============================================================

def transmit_server_flight(
    ctx: ConnectionContext,
    datagrams: Iterable[UdpDatagram],
) -> TransmissionResult:
    """
    Send a server flight datagram by datagram.

    The first datagram crossing the anti-amplification limit is
    rejected. Earlier datagrams remain accounted for.
    """

    bytes_sent = 0

    for number, datagram in enumerate(datagrams, start=1):
        if not ctx.send_server_datagram(datagram):
            return TransmissionResult(
                transmitted=False,
                datagram_number=number,
                bytes_sent=bytes_sent,
                blocked_bytes=datagram.udp_payload_size,
                reason=(
                    "Server blocked before sending datagram "
                    f"{number}: anti-amplification budget exhausted"
                ),
            )

        bytes_sent += datagram.udp_payload_size

    return TransmissionResult(
        transmitted=True,
        datagram_number=None,
        bytes_sent=bytes_sent,
        blocked_bytes=0,
        reason="Complete server flight transmitted",
    )


def calculate_status(
    ctx: ConnectionContext,
    pending_server_datagrams: Iterable[UdpDatagram],
) -> AmplificationStatus:
    pending_bytes = sum(
        datagram.udp_payload_size
        for datagram in pending_server_datagrams
    )

    limit = ctx.amplification_limit
    remaining = ctx.remaining_amplification_budget

    if limit is None or remaining is None:
        margin = None
    else:
        margin = remaining - pending_bytes

    return AmplificationStatus(
        address_validated=ctx.address_validated,
        client_udp_bytes_received=(
            ctx.client_udp_bytes_received
        ),
        server_udp_bytes_sent=ctx.server_udp_bytes_sent,
        amplification_limit=limit,
        remaining_budget=remaining,
        additional_server_bytes_required=pending_bytes,
        validation_margin=margin,
    )


def decide_retry(
    ctx: ConnectionContext,
    server_datagrams_needed_before_validation: Iterable[
        UdpDatagram
    ],
) -> RetryDecision:
    """
    Make a packet-aware Retry decision.

    The input must contain only the server datagrams required before
    the client can produce a Handshake-protected response. It need not
    contain the complete server flight.
    """

    pending = list(
        server_datagrams_needed_before_validation
    )

    if ctx.address_validated:
        return RetryDecision.SKIP_RETRY

    status = calculate_status(ctx, pending)

    if status.validation_margin is None:
        return RetryDecision.SKIP_RETRY

    if status.validation_margin < 0:
        return RetryDecision.SEND_RETRY

    if status.validation_margin < ctx.minimum_safe_margin:
        if ctx.spoofing_risk_high or ctx.server_under_attack:
            return RetryDecision.SEND_RETRY

        return RetryDecision.CONDITIONAL_RETRY

    if ctx.spoofing_risk_high or ctx.server_under_attack:
        return RetryDecision.CONDITIONAL_RETRY

    return RetryDecision.SKIP_RETRY


def execute_retry(
    ctx: ConnectionContext,
    profile: PacketProfile,
    *,
    token_size: int,
) -> TransmissionResult:
    retry = build_retry_datagram(
        profile,
        token_size=token_size,
    )

    if not ctx.send_server_datagram(retry):
        return TransmissionResult(
            transmitted=False,
            datagram_number=1,
            bytes_sent=0,
            blocked_bytes=retry.udp_payload_size,
            reason=(
                "Retry packet exceeds the current "
                "anti-amplification budget"
            ),
        )

    return TransmissionResult(
        transmitted=True,
        datagram_number=None,
        bytes_sent=retry.udp_payload_size,
        blocked_bytes=0,
        reason="Retry transmitted",
    )


# ============================================================
# KEM and handshake profiles
# ============================================================

@dataclass(frozen=True)
class KemProfile:
    name: str
    client_key_share_size: int
    server_key_share_size: int


ML_KEM_768 = KemProfile(
    name="ML-KEM-768",
    client_key_share_size=1_184,
    server_key_share_size=1_088,
)

ML_KEM_1024 = KemProfile(
    name="ML-KEM-1024",
    client_key_share_size=1_568,
    server_key_share_size=1_568,
)

HQC_192_ML_KEM_768 = KemProfile(
    name="HQC-192 + ML-KEM-768",
    client_key_share_size=5_698,
    server_key_share_size=10_066,
)

HQC_256_ML_KEM_1024 = KemProfile(
    name="HQC-256 + ML-KEM-1024",
    client_key_share_size=8_805,
    server_key_share_size=15_989,
)


@dataclass(frozen=True)
class HandshakeProfile:
    non_kem_client_hello_size: int = 300
    non_kem_server_flight_size: int = 8_000

    @property
    def valid(self) -> bool:
        return (
            self.non_kem_client_hello_size >= 0
            and self.non_kem_server_flight_size >= 0
        )


@dataclass(frozen=True)
class PacketAwareScenario:
    kem: KemProfile
    client_initial_datagrams: tuple[UdpDatagram, ...]
    server_handshake_datagrams: tuple[UdpDatagram, ...]

    @property
    def client_wire_bytes(self) -> int:
        return sum(
            datagram.udp_payload_size
            for datagram in self.client_initial_datagrams
        )

    @property
    def server_wire_bytes(self) -> int:
        return sum(
            datagram.udp_payload_size
            for datagram in self.server_handshake_datagrams
        )


def build_scenario(
    packet_profile: PacketProfile,
    handshake_profile: HandshakeProfile,
    kem: KemProfile,
    *,
    retry_token_size: int = 0,
    retry_token_valid: bool = False,
) -> PacketAwareScenario:
    if not handshake_profile.valid:
        raise ValueError("Invalid handshake profile")

    client_hello_size = (
        handshake_profile.non_kem_client_hello_size
        + kem.client_key_share_size
    )

    server_flight_size = (
        handshake_profile.non_kem_server_flight_size
        + kem.server_key_share_size
    )

    client_datagrams = packetize_crypto_data(
        packet_profile,
        sender=EndpointRole.CLIENT,
        packet_type=PacketType.INITIAL,
        crypto_data_size=client_hello_size,
        token_size=retry_token_size,
        token_valid=retry_token_valid,
        pad_initial_datagrams=True,
    )

    server_datagrams = packetize_crypto_data(
        packet_profile,
        sender=EndpointRole.SERVER,
        packet_type=PacketType.HANDSHAKE,
        crypto_data_size=server_flight_size,
        pad_initial_datagrams=False,
    )

    return PacketAwareScenario(
        kem=kem,
        client_initial_datagrams=tuple(client_datagrams),
        server_handshake_datagrams=tuple(server_datagrams),
    )


# ============================================================
# Reporting
# ============================================================

def print_packet_ledger(
    label: str,
    datagrams: Iterable[UdpDatagram],
) -> None:
    print(label)

    cumulative_wire_bytes = 0
    cumulative_crypto_bytes = 0

    for index, datagram in enumerate(datagrams, start=1):
        cumulative_wire_bytes += datagram.udp_payload_size

        crypto_bytes = sum(
            packet.crypto_data_size
            for packet in datagram.packets
        )
        cumulative_crypto_bytes += crypto_bytes

        packet_names = ", ".join(
            packet.packet_type.name
            for packet in datagram.packets
        )

        padding_bytes = sum(
            packet.padding_size
            for packet in datagram.packets
        )

        print(
            f"  Datagram {index:2d}: "
            f"type={packet_names:<10} "
            f"crypto={crypto_bytes:5,d} B  "
            f"padding={padding_bytes:5,d} B  "
            f"udp={datagram.udp_payload_size:5,d} B  "
            f"wire-total={cumulative_wire_bytes:6,d} B  "
            f"crypto-total={cumulative_crypto_bytes:6,d} B"
        )


def run_no_retry_scenario(
    packet_profile: PacketProfile,
    handshake_profile: HandshakeProfile,
    kem: KemProfile,
) -> None:
    scenario = build_scenario(
        packet_profile,
        handshake_profile,
        kem,
    )

    ctx = ConnectionContext(
        minimum_safe_margin=1_200,
    )

    for datagram in scenario.client_initial_datagrams:
        ctx.receive_client_datagram(datagram)

    decision = decide_retry(
        ctx,
        scenario.server_handshake_datagrams,
    )

    status = calculate_status(
        ctx,
        scenario.server_handshake_datagrams,
    )

    print(f"\n{'=' * 72}")
    print(scenario.kem.name)
    print(f"{'=' * 72}")

    print_packet_ledger(
        "\nClient Initial flight:",
        scenario.client_initial_datagrams,
    )

    print_packet_ledger(
        "\nProjected server Handshake flight:",
        scenario.server_handshake_datagrams,
    )

    print("\nAmplification ledger:")
    print(
        f"  Client UDP bytes received : "
        f"{ctx.client_udp_bytes_received:,} B"
    )
    print(
        f"  Server amplification limit: "
        f"{status.amplification_limit:,} B"
    )
    print(
        f"  Projected server bytes    : "
        f"{status.additional_server_bytes_required:,} B"
    )
    print(
        f"  Projected margin          : "
        f"{status.validation_margin:+,} B"
    )
    print(
        f"  Retry decision            : "
        f"{decision.name}"
    )

    result = transmit_server_flight(
        ctx,
        scenario.server_handshake_datagrams,
    )

    print("\nTransmission result:")
    print(f"  Complete             : {result.transmitted}")
    print(f"  Bytes sent           : {result.bytes_sent:,} B")
    print(f"  Reason               : {result.reason}")

    if not result.transmitted:
        print(
            f"  First blocked datagram: "
            f"{result.datagram_number}"
        )
        print(
            f"  Blocked datagram size : "
            f"{result.blocked_bytes:,} B"
        )
        print(
            f"  Remaining budget      : "
            f"{ctx.remaining_amplification_budget:,} B"
        )


def run_retry_scenario(
    packet_profile: PacketProfile,
    handshake_profile: HandshakeProfile,
    kem: KemProfile,
    *,
    retry_token_size: int = 64,
) -> None:
    initial_scenario = build_scenario(
        packet_profile,
        handshake_profile,
        kem,
    )

    ctx = ConnectionContext()

    for datagram in initial_scenario.client_initial_datagrams:
        ctx.receive_client_datagram(datagram)

    retry_result = execute_retry(
        ctx,
        packet_profile,
        token_size=retry_token_size,
    )

    if not retry_result.transmitted:
        raise RuntimeError(retry_result.reason)

    token_scenario = build_scenario(
        packet_profile,
        handshake_profile,
        kem,
        retry_token_size=retry_token_size,
        retry_token_valid=True,
    )

    for datagram in token_scenario.client_initial_datagrams:
        ctx.receive_client_datagram(datagram)

    server_result = transmit_server_flight(
        ctx,
        token_scenario.server_handshake_datagrams,
    )

    print(f"\n{'=' * 72}")
    print(f"{kem.name} with Retry")
    print(f"{'=' * 72}")

    print(
        f"Initial client flight       : "
        f"{initial_scenario.client_wire_bytes:,} B"
    )
    print(
        f"Retry packet                : "
        f"{retry_result.bytes_sent:,} B"
    )
    print(
        f"Token-bearing client flight : "
        f"{token_scenario.client_wire_bytes:,} B"
    )
    print(
        f"Address state               : "
        f"{ctx.validation_state.name}"
    )
    print(
        f"Server flight               : "
        f"{server_result.bytes_sent:,} B"
    )
    print(
        f"Server flight complete      : "
        f"{server_result.transmitted}"
    )


# ============================================================
# Self-tests
# ============================================================

def run_self_tests() -> None:
    profile = PacketProfile()
    handshake = HandshakeProfile()

    assert quic_varint_length(0) == 1
    assert quic_varint_length(63) == 1
    assert quic_varint_length(64) == 2
    assert quic_varint_length(16_383) == 2
    assert quic_varint_length(16_384) == 4

    mlkem = build_scenario(
        profile,
        handshake,
        ML_KEM_768,
    )

    hybrid = build_scenario(
        profile,
        handshake,
        HQC_192_ML_KEM_768,
    )

    # Client Initial datagrams are padded to at least 1,200 bytes.
    assert all(
        datagram.udp_payload_size >= 1_200
        for datagram in mlkem.client_initial_datagrams
    )

    # The larger hybrid ClientHello creates more amplification credit.
    assert hybrid.client_wire_bytes > mlkem.client_wire_bytes

    mlkem_ctx = ConnectionContext()
    for datagram in mlkem.client_initial_datagrams:
        mlkem_ctx.receive_client_datagram(datagram)

    assert mlkem_ctx.amplification_limit == (
        3 * mlkem.client_wire_bytes
    )

    # A valid Retry token validates the address.
    token_scenario = build_scenario(
        profile,
        handshake,
        ML_KEM_768,
        retry_token_size=64,
        retry_token_valid=True,
    )

    token_ctx = ConnectionContext()
    for datagram in token_scenario.client_initial_datagrams:
        token_ctx.receive_client_datagram(datagram)

    assert token_ctx.address_validated
    assert token_ctx.amplification_limit is None

    print("\nSelf-tests passed.")


# ============================================================
# Main
# ============================================================

def main() -> None:
    packet_profile = PacketProfile(
        minimum_initial_datagram_size=1_200,
        maximum_udp_payload_size=1_200,
        destination_connection_id_size=8,
        source_connection_id_size=8,
        packet_number_size=2,
        authentication_tag_size=16,
        retry_integrity_tag_size=16,
    )

    handshake_profile = HandshakeProfile(
        non_kem_client_hello_size=300,
        non_kem_server_flight_size=8_000,
    )

    kem_profiles = (
        ML_KEM_768,
        HQC_192_ML_KEM_768,
        ML_KEM_1024,
        HQC_256_ML_KEM_1024,
    )

    run_self_tests()

    print("\n\nNO-RETRY SCENARIOS")

    for kem in kem_profiles:
        run_no_retry_scenario(
            packet_profile,
            handshake_profile,
            kem,
        )

    print("\n\nRETRY SCENARIOS")

    for kem in kem_profiles:
        run_retry_scenario(
            packet_profile,
            handshake_profile,
            kem,
            retry_token_size=64,
        )


if __name__ == "__main__":
    main()

What changed
Packets and UDP datagrams are now first-class objects.
Client Initial datagrams receive explicit padding.
Header and CRYPTO-frame overhead respond to QUIC variable-integer boundaries.
Amplification credit is based on actual received UDP payload bytes.
The server sends one datagram at a time and stops at the exact blocked datagram.
Retry is also checked against the amplification ledger.
A valid token changes the connection state before the main server flight.
KEM names still do not control policy. They influence serialized sizes, which influence packetization and transport state.

This remains a deterministic analytical model rather than a byte-valid QUIC implementation. In particular, it does not yet model packet coalescing, ACK frames, Initial plus Handshake packets in one datagram, loss recovery, congestion windows, or packet-number changes. Those can now be added without changing the decision engine because the engine consumes packetized datagrams rather than aggregate byte estimates.

This version extends the packet-aware model with packet-number spaces, ACK ranges, delayed ACKs, RTT estimation, packet-threshold and time-threshold loss detection, retransmission of CRYPTO data, PTO probes, congestion-window accounting, and amplification accounting. QUIC treats packets containing frames other than ACK, PADDING, and CONNECTION_CLOSE as ACK-eliciting; ACK-only packets do not themselves elicit ACKs. RFC 9002 also maintains independent packet-number spaces and uses both acknowledgment-based loss detection and a Probe Timeout.

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, auto
from math import inf
from typing import Iterable


# ============================================================
# Enumerations
# ============================================================

class EndpointRole(Enum):
    CLIENT = auto()
    SERVER = auto()


class PacketNumberSpace(Enum):
    INITIAL = auto()
    HANDSHAKE = auto()
    APPLICATION = auto()


class FrameType(Enum):
    CRYPTO = auto()
    ACK = auto()
    PADDING = auto()
    PING = auto()
    CONNECTION_CLOSE = auto()


class PacketState(Enum):
    OUTSTANDING = auto()
    ACKNOWLEDGED = auto()
    LOST = auto()
    DISCARDED = auto()


class ValidationState(Enum):
    UNVALIDATED = auto()
    VALIDATED_BY_TOKEN = auto()
    VALIDATED_BY_HANDSHAKE = auto()


class RetryDecision(Enum):
    SKIP_RETRY = auto()
    SEND_RETRY = auto()
    CONDITIONAL_RETRY = auto()


# ============================================================
# QUIC variable-length integer accounting
# ============================================================

def quic_varint_length(value: int) -> int:
    if value < 0:
        raise ValueError("QUIC variable integer cannot be negative")

    if value <= 63:
        return 1
    if value <= 16_383:
        return 2
    if value <= 1_073_741_823:
        return 4
    if value <= 4_611_686_018_427_387_903:
        return 8

    raise ValueError("Value exceeds the QUIC variable-integer range")


# ============================================================
# Frame models
# ============================================================

@dataclass(frozen=True)
class CryptoFrame:
    offset: int
    data_length: int

    @property
    def frame_type(self) -> FrameType:
        return FrameType.CRYPTO

    @property
    def encoded_size(self) -> int:
        return (
            1
            + quic_varint_length(self.offset)
            + quic_varint_length(self.data_length)
            + self.data_length
        )


@dataclass(frozen=True)
class AckRange:
    """
    Inclusive packet-number range.
    """

    smallest: int
    largest: int

    def __post_init__(self) -> None:
        if self.smallest < 0:
            raise ValueError("ACK range cannot contain negative numbers")

        if self.largest < self.smallest:
            raise ValueError("ACK range largest < smallest")

    @property
    def length(self) -> int:
        return self.largest - self.smallest + 1

    def contains(self, packet_number: int) -> bool:
        return self.smallest <= packet_number <= self.largest


@dataclass(frozen=True)
class AckFrame:
    ranges: tuple[AckRange, ...]
    ack_delay_ms: float = 0.0

    @property
    def frame_type(self) -> FrameType:
        return FrameType.ACK

    @property
    def largest_acknowledged(self) -> int:
        if not self.ranges:
            raise ValueError("ACK frame has no ranges")

        return max(item.largest for item in self.ranges)

    def acknowledges(self, packet_number: int) -> bool:
        return any(
            item.contains(packet_number)
            for item in self.ranges
        )

    @property
    def encoded_size(self) -> int:
        """
        Approximate ACK frame size without ECN counters.

        ACK Delay is represented in whole milliseconds in this
        analytical model. A byte-valid QUIC serializer would apply
        ack_delay_exponent and encode the resulting integer.
        """

        if not self.ranges:
            raise ValueError("ACK frame requires at least one range")

        ordered = sorted(
            self.ranges,
            key=lambda item: item.largest,
            reverse=True,
        )

        largest = ordered[0].largest
        first_range_length = ordered[0].length - 1
        range_count = len(ordered) - 1
        encoded_delay = max(0, round(self.ack_delay_ms))

        size = (
            1
            + quic_varint_length(largest)
            + quic_varint_length(encoded_delay)
            + quic_varint_length(range_count)
            + quic_varint_length(first_range_length)
        )

        previous = ordered[0]

        for current in ordered[1:]:
            missing_packets = previous.smallest - current.largest - 1

            if missing_packets < 1:
                raise ValueError(
                    "ACK ranges overlap or are not separated"
                )

            encoded_gap = missing_packets - 1
            encoded_range = current.length - 1

            size += (
                quic_varint_length(encoded_gap)
                + quic_varint_length(encoded_range)
            )

            previous = current

        return size


@dataclass(frozen=True)
class PaddingFrame:
    length: int

    @property
    def frame_type(self) -> FrameType:
        return FrameType.PADDING

    @property
    def encoded_size(self) -> int:
        return self.length


@dataclass(frozen=True)
class PingFrame:
    @property
    def frame_type(self) -> FrameType:
        return FrameType.PING

    @property
    def encoded_size(self) -> int:
        return 1


Frame = CryptoFrame | AckFrame | PaddingFrame | PingFrame


# ============================================================
# Packet and datagram models
# ============================================================

@dataclass
class QuicPacket:
    sender: EndpointRole
    number_space: PacketNumberSpace
    packet_number: int
    frames: tuple[Frame, ...]

    header_size: int
    authentication_tag_size: int

    sent_time_ms: float | None = None
    state: PacketState = PacketState.OUTSTANDING

    is_probe: bool = False
    transmission_count: int = 1

    @property
    def frame_bytes(self) -> int:
        return sum(frame.encoded_size for frame in self.frames)

    @property
    def encoded_size(self) -> int:
        return (
            self.header_size
            + self.frame_bytes
            + self.authentication_tag_size
        )

    @property
    def ack_eliciting(self) -> bool:
        """
        ACK, PADDING, and CONNECTION_CLOSE do not elicit ACKs.
        """

        non_eliciting = {
            FrameType.ACK,
            FrameType.PADDING,
            FrameType.CONNECTION_CLOSE,
        }

        return any(
            frame.frame_type not in non_eliciting
            for frame in self.frames
        )

    @property
    def in_flight(self) -> bool:
        """
        This model treats ACK-eliciting packets and packets containing
        PADDING as in flight.
        """

        contains_padding = any(
            frame.frame_type is FrameType.PADDING
            for frame in self.frames
        )

        return (
            self.state is PacketState.OUTSTANDING
            and (self.ack_eliciting or contains_padding)
        )

    @property
    def crypto_frames(self) -> tuple[CryptoFrame, ...]:
        return tuple(
            frame
            for frame in self.frames
            if isinstance(frame, CryptoFrame)
        )


@dataclass(frozen=True)
class UdpDatagram:
    sender: EndpointRole
    packets: tuple[QuicPacket, ...]
    udp_payload_size: int

    def __post_init__(self) -> None:
        if not self.packets:
            raise ValueError("UDP datagram must contain a QUIC packet")

        if any(packet.sender is not self.sender for packet in self.packets):
            raise ValueError("Mixed packet senders in one datagram")

        encoded = sum(packet.encoded_size for packet in self.packets)

        if encoded > self.udp_payload_size:
            raise ValueError(
                f"Packets exceed UDP payload: {encoded} > "
                f"{self.udp_payload_size}"
            )


# ============================================================
# ACK range construction
# ============================================================

def build_ack_ranges(packet_numbers: Iterable[int]) -> tuple[AckRange, ...]:
    """
    Convert received packet numbers into descending contiguous ranges.

    Example:
        [1, 2, 3, 5, 6, 9]
        -> [9], [5-6], [1-3]
    """

    numbers = sorted(set(packet_numbers), reverse=True)

    if not numbers:
        return ()

    ranges: list[AckRange] = []

    range_largest = numbers[0]
    range_smallest = numbers[0]

    for packet_number in numbers[1:]:
        if packet_number == range_smallest - 1:
            range_smallest = packet_number
            continue

        ranges.append(
            AckRange(
                smallest=range_smallest,
                largest=range_largest,
            )
        )

        range_largest = packet_number
        range_smallest = packet_number

    ranges.append(
        AckRange(
            smallest=range_smallest,
            largest=range_largest,
        )
    )

    return tuple(ranges)


# ============================================================
# RTT estimator
# ============================================================

@dataclass
class RttEstimator:
    latest_rtt_ms: float = 0.0
    min_rtt_ms: float = inf
    smoothed_rtt_ms: float | None = None
    rtt_variance_ms: float | None = None

    max_ack_delay_ms: float = 25.0
    granularity_ms: float = 1.0

    def update(
        self,
        *,
        sent_time_ms: float,
        ack_receive_time_ms: float,
        ack_delay_ms: float,
        number_space: PacketNumberSpace,
    ) -> None:
        latest = ack_receive_time_ms - sent_time_ms

        if latest < 0:
            raise ValueError("ACK precedes packet transmission")

        self.latest_rtt_ms = latest
        self.min_rtt_ms = min(self.min_rtt_ms, latest)

        adjusted = latest

        # ACK delay is applied only to Application Data RTT samples.
        if number_space is PacketNumberSpace.APPLICATION:
            bounded_delay = min(
                ack_delay_ms,
                self.max_ack_delay_ms,
            )

            if latest - self.min_rtt_ms >= bounded_delay:
                adjusted = latest - bounded_delay

        if self.smoothed_rtt_ms is None:
            self.smoothed_rtt_ms = adjusted
            self.rtt_variance_ms = adjusted / 2.0
            return

        assert self.rtt_variance_ms is not None

        previous_smoothed = self.smoothed_rtt_ms

        self.rtt_variance_ms = (
            0.75 * self.rtt_variance_ms
            + 0.25 * abs(previous_smoothed - adjusted)
        )

        self.smoothed_rtt_ms = (
            0.875 * previous_smoothed
            + 0.125 * adjusted
        )

    def loss_delay_ms(
        self,
        *,
        time_threshold: float,
    ) -> float:
        reference_rtt = max(
            self.latest_rtt_ms,
            self.smoothed_rtt_ms or 0.0,
        )

        if reference_rtt <= 0:
            reference_rtt = 333.0

        return max(
            time_threshold * reference_rtt,
            self.granularity_ms,
        )

    def pto_duration_ms(
        self,
        *,
        number_space: PacketNumberSpace,
        pto_count: int,
    ) -> float:
        smoothed = self.smoothed_rtt_ms or 333.0
        variation = self.rtt_variance_ms or smoothed / 2.0

        duration = (
            smoothed
            + max(
                4.0 * variation,
                self.granularity_ms,
            )
        )

        if number_space is PacketNumberSpace.APPLICATION:
            duration += self.max_ack_delay_ms

        return duration * (2 ** pto_count)


# ============================================================
# Congestion controller
# ============================================================

@dataclass
class CongestionController:
    maximum_datagram_size: int = 1_200

    congestion_window: int = field(init=False)
    slow_start_threshold: float = inf
    bytes_in_flight: int = 0

    recovery_start_time_ms: float | None = None

    def __post_init__(self) -> None:
        self.congestion_window = min(
            10 * self.maximum_datagram_size,
            max(
                2 * self.maximum_datagram_size,
                14_720,
            ),
        )

    @property
    def minimum_window(self) -> int:
        return 2 * self.maximum_datagram_size

    def can_send(self, datagram_size: int) -> bool:
        return (
            self.bytes_in_flight + datagram_size
            <= self.congestion_window
        )

    def on_packet_sent(self, packet: QuicPacket) -> None:
        if packet.in_flight:
            self.bytes_in_flight += packet.encoded_size

    def on_packet_acknowledged(self, packet: QuicPacket) -> None:
        if packet.state is not PacketState.OUTSTANDING:
            return

        if packet.in_flight:
            self.bytes_in_flight = max(
                0,
                self.bytes_in_flight - packet.encoded_size,
            )

        if (
            self.recovery_start_time_ms is not None
            and packet.sent_time_ms is not None
            and packet.sent_time_ms <= self.recovery_start_time_ms
        ):
            return

        if self.congestion_window < self.slow_start_threshold:
            self.congestion_window += packet.encoded_size
        else:
            increment = (
                self.maximum_datagram_size
                * packet.encoded_size
                // self.congestion_window
            )
            self.congestion_window += max(1, increment)

    def on_packets_lost(
        self,
        packets: Iterable[QuicPacket],
        *,
        now_ms: float,
    ) -> None:
        lost_packets = list(packets)

        if not lost_packets:
            return

        for packet in lost_packets:
            if packet.in_flight:
                self.bytes_in_flight = max(
                    0,
                    self.bytes_in_flight - packet.encoded_size,
                )

        newest = max(
            (
                packet.sent_time_ms
                for packet in lost_packets
                if packet.sent_time_ms is not None
            ),
            default=None,
        )

        if newest is None:
            return

        if (
            self.recovery_start_time_ms is not None
            and newest <= self.recovery_start_time_ms
        ):
            return

        self.recovery_start_time_ms = now_ms
        self.congestion_window = max(
            self.congestion_window // 2,
            self.minimum_window,
        )
        self.slow_start_threshold = self.congestion_window


# ============================================================
# ACK scheduling
# ============================================================

@dataclass
class AckTracker:
    """
    Tracks received packet numbers independently per number space.
    """

    received: dict[
        PacketNumberSpace,
        set[int],
    ] = field(
        default_factory=lambda: {
            space: set()
            for space in PacketNumberSpace
        }
    )

    ack_eliciting_since_last_ack: dict[
        PacketNumberSpace,
        int,
    ] = field(
        default_factory=lambda: {
            space: 0
            for space in PacketNumberSpace
        }
    )

    largest_receive_time_ms: dict[
        PacketNumberSpace,
        float,
    ] = field(
        default_factory=lambda: {
            space: 0.0
            for space in PacketNumberSpace
        }
    )

    def on_packet_received(
        self,
        packet: QuicPacket,
        *,
        receive_time_ms: float,
    ) -> None:
        self.received[packet.number_space].add(
            packet.packet_number
        )

        largest = max(self.received[packet.number_space])

        if packet.packet_number == largest:
            self.largest_receive_time_ms[
                packet.number_space
            ] = receive_time_ms

        if packet.ack_eliciting:
            self.ack_eliciting_since_last_ack[
                packet.number_space
            ] += 1

    def should_ack(
        self,
        *,
        number_space: PacketNumberSpace,
        immediate_ack_threshold: int = 2,
    ) -> bool:
        count = self.ack_eliciting_since_last_ack[number_space]

        if number_space in {
            PacketNumberSpace.INITIAL,
            PacketNumberSpace.HANDSHAKE,
        }:
            return count >= 1

        return count >= immediate_ack_threshold

    def generate_ack(
        self,
        *,
        number_space: PacketNumberSpace,
        now_ms: float,
    ) -> AckFrame | None:
        numbers = self.received[number_space]

        if not numbers:
            return None

        if number_space in {
            PacketNumberSpace.INITIAL,
            PacketNumberSpace.HANDSHAKE,
        }:
            ack_delay = 0.0
        else:
            ack_delay = max(
                0.0,
                now_ms
                - self.largest_receive_time_ms[number_space],
            )

        self.ack_eliciting_since_last_ack[number_space] = 0

        return AckFrame(
            ranges=build_ack_ranges(numbers),
            ack_delay_ms=ack_delay,
        )


# ============================================================
# Loss recovery
# ============================================================

@dataclass(frozen=True)
class RecoveryEvent:
    acknowledged: tuple[int, ...]
    lost: tuple[int, ...]
    crypto_retransmissions: tuple[CryptoFrame, ...]
    next_loss_time_ms: float | None


@dataclass
class LossRecovery:
    rtt: RttEstimator
    congestion: CongestionController

    packet_threshold: int = 3
    time_threshold: float = 9.0 / 8.0

    sent_packets: dict[
        PacketNumberSpace,
        dict[int, QuicPacket],
    ] = field(
        default_factory=lambda: {
            space: {}
            for space in PacketNumberSpace
        }
    )

    largest_acknowledged: dict[
        PacketNumberSpace,
        int | None,
    ] = field(
        default_factory=lambda: {
            space: None
            for space in PacketNumberSpace
        }
    )

    loss_time_ms: dict[
        PacketNumberSpace,
        float | None,
    ] = field(
        default_factory=lambda: {
            space: None
            for space in PacketNumberSpace
        }
    )

    pto_count: int = 0

    def on_packet_sent(
        self,
        packet: QuicPacket,
        *,
        sent_time_ms: float,
    ) -> None:
        packet.sent_time_ms = sent_time_ms
        packet.state = PacketState.OUTSTANDING

        self.sent_packets[packet.number_space][
            packet.packet_number
        ] = packet

        self.congestion.on_packet_sent(packet)

    def on_ack_received(
        self,
        *,
        number_space: PacketNumberSpace,
        ack: AckFrame,
        receive_time_ms: float,
    ) -> RecoveryEvent:
        packets = self.sent_packets[number_space]
        newly_acknowledged: list[QuicPacket] = []

        for packet_number, packet in packets.items():
            if (
                packet.state is PacketState.OUTSTANDING
                and ack.acknowledges(packet_number)
            ):
                newly_acknowledged.append(packet)

        if not newly_acknowledged:
            return RecoveryEvent(
                acknowledged=(),
                lost=(),
                crypto_retransmissions=(),
                next_loss_time_ms=self.loss_time_ms[number_space],
            )

        largest_newly_acknowledged = max(
            newly_acknowledged,
            key=lambda packet: packet.packet_number,
        )

        self.largest_acknowledged[number_space] = max(
            ack.largest_acknowledged,
            self.largest_acknowledged[number_space] or -1,
        )

        if (
            largest_newly_acknowledged.ack_eliciting
            and largest_newly_acknowledged.sent_time_ms is not None
        ):
            self.rtt.update(
                sent_time_ms=(
                    largest_newly_acknowledged.sent_time_ms
                ),
                ack_receive_time_ms=receive_time_ms,
                ack_delay_ms=ack.ack_delay_ms,
                number_space=number_space,
            )

        acknowledged_numbers: list[int] = []

        for packet in newly_acknowledged:
            self.congestion.on_packet_acknowledged(packet)
            packet.state = PacketState.ACKNOWLEDGED
            acknowledged_numbers.append(packet.packet_number)

        lost_packets = self.detect_lost_packets(
            number_space=number_space,
            now_ms=receive_time_ms,
        )

        retransmissions = tuple(
            crypto_frame
            for packet in lost_packets
            for crypto_frame in packet.crypto_frames
        )

        if any(packet.ack_eliciting for packet in newly_acknowledged):
            self.pto_count = 0

        return RecoveryEvent(
            acknowledged=tuple(sorted(acknowledged_numbers)),
            lost=tuple(
                sorted(packet.packet_number for packet in lost_packets)
            ),
            crypto_retransmissions=retransmissions,
            next_loss_time_ms=self.loss_time_ms[number_space],
        )

    def detect_lost_packets(
        self,
        *,
        number_space: PacketNumberSpace,
        now_ms: float,
    ) -> tuple[QuicPacket, ...]:
        largest_acked = self.largest_acknowledged[number_space]

        if largest_acked is None:
            self.loss_time_ms[number_space] = None
            return ()

        loss_delay = self.rtt.loss_delay_ms(
            time_threshold=self.time_threshold,
        )
        lost_send_time = now_ms - loss_delay

        lost: list[QuicPacket] = []
        next_loss_time: float | None = None

        for packet in self.sent_packets[number_space].values():
            if packet.state is not PacketState.OUTSTANDING:
                continue

            if packet.packet_number > largest_acked:
                continue

            packet_threshold_lost = (
                largest_acked - packet.packet_number
                >= self.packet_threshold
            )

            time_threshold_lost = (
                packet.sent_time_ms is not None
                and packet.sent_time_ms <= lost_send_time
            )

            if packet_threshold_lost or time_threshold_lost:
                lost.append(packet)
                continue

            if packet.sent_time_ms is not None:
                candidate = packet.sent_time_ms + loss_delay

                if next_loss_time is None:
                    next_loss_time = candidate
                else:
                    next_loss_time = min(
                        next_loss_time,
                        candidate,
                    )

        self.loss_time_ms[number_space] = next_loss_time

        self.congestion.on_packets_lost(
            lost,
            now_ms=now_ms,
        )

        for packet in lost:
            packet.state = PacketState.LOST

        return tuple(lost)

    def get_pto_deadline_ms(
        self,
        *,
        number_space: PacketNumberSpace,
        now_ms: float,
    ) -> float | None:
        outstanding = [
            packet
            for packet in self.sent_packets[number_space].values()
            if (
                packet.state is PacketState.OUTSTANDING
                and packet.ack_eliciting
                and packet.sent_time_ms is not None
            )
        ]

        if not outstanding:
            return None

        last_sent = max(
            packet.sent_time_ms
            for packet in outstanding
            if packet.sent_time_ms is not None
        )

        return last_sent + self.rtt.pto_duration_ms(
            number_space=number_space,
            pto_count=self.pto_count,
        )

    def on_pto_expired(
        self,
        *,
        number_space: PacketNumberSpace,
    ) -> tuple[Frame, ...]:
        """
        Return frames for up to two ack-eliciting probe packets.

        CRYPTO data from the oldest outstanding packets is preferred.
        If none is available, PING frames are returned.
        """

        outstanding = sorted(
            (
                packet
                for packet in self.sent_packets[number_space].values()
                if (
                    packet.state is PacketState.OUTSTANDING
                    and packet.ack_eliciting
                )
            ),
            key=lambda packet: (
                packet.sent_time_ms
                if packet.sent_time_ms is not None
                else inf
            ),
        )

        probes: list[Frame] = []

        for packet in outstanding:
            probes.extend(packet.crypto_frames)

            if len(probes) >= 2:
                break

        while len(probes) < 2:
            probes.append(PingFrame())

        self.pto_count += 1

        return tuple(probes[:2])

    def discard_number_space(
        self,
        number_space: PacketNumberSpace,
    ) -> None:
        for packet in self.sent_packets[number_space].values():
            if packet.state is PacketState.OUTSTANDING:
                if packet.in_flight:
                    self.congestion.bytes_in_flight = max(
                        0,
                        self.congestion.bytes_in_flight
                        - packet.encoded_size,
                    )

                packet.state = PacketState.DISCARDED

        self.loss_time_ms[number_space] = None


# ============================================================
# Address validation and amplification accounting
# ============================================================

@dataclass
class ConnectionContext:
    validation_state: ValidationState = (
        ValidationState.UNVALIDATED
    )

    client_udp_bytes_received: int = 0
    server_udp_bytes_sent: int = 0

    minimum_safe_margin: int = 1_200

    spoofing_risk_high: bool = False
    server_under_attack: bool = False

    @property
    def address_validated(self) -> bool:
        return self.validation_state is not (
            ValidationState.UNVALIDATED
        )

    @property
    def amplification_limit(self) -> int | None:
        if self.address_validated:
            return None

        return 3 * self.client_udp_bytes_received

    @property
    def remaining_amplification_budget(self) -> int | None:
        limit = self.amplification_limit

        if limit is None:
            return None

        return max(
            0,
            limit - self.server_udp_bytes_sent,
        )

    def receive_client_datagram(
        self,
        datagram: UdpDatagram,
        *,
        valid_address_token: bool = False,
        valid_handshake_packet: bool = False,
    ) -> None:
        if datagram.sender is not EndpointRole.CLIENT:
            raise ValueError("Expected client datagram")

        self.client_udp_bytes_received += (
            datagram.udp_payload_size
        )

        if valid_address_token:
            self.validation_state = (
                ValidationState.VALIDATED_BY_TOKEN
            )
        elif valid_handshake_packet:
            self.validation_state = (
                ValidationState.VALIDATED_BY_HANDSHAKE
            )

    def can_send_server_datagram(
        self,
        datagram: UdpDatagram,
    ) -> bool:
        if datagram.sender is not EndpointRole.SERVER:
            raise ValueError("Expected server datagram")

        if self.address_validated:
            return True

        projected = (
            self.server_udp_bytes_sent
            + datagram.udp_payload_size
        )

        return projected <= 3 * self.client_udp_bytes_received

    def record_server_datagram(
        self,
        datagram: UdpDatagram,
    ) -> bool:
        if not self.can_send_server_datagram(datagram):
            return False

        self.server_udp_bytes_sent += datagram.udp_payload_size
        return True


# ============================================================
# Packet-number and packet construction
# ============================================================

@dataclass
class PacketNumberGenerator:
    next_number: dict[
        PacketNumberSpace,
        int,
    ] = field(
        default_factory=lambda: {
            space: 0
            for space in PacketNumberSpace
        }
    )

    def allocate(
        self,
        number_space: PacketNumberSpace,
    ) -> int:
        packet_number = self.next_number[number_space]
        self.next_number[number_space] += 1
        return packet_number


def make_packet(
    *,
    sender: EndpointRole,
    number_space: PacketNumberSpace,
    packet_numbers: PacketNumberGenerator,
    frames: Iterable[Frame],
    header_size: int = 24,
    authentication_tag_size: int = 16,
    is_probe: bool = False,
) -> QuicPacket:
    return QuicPacket(
        sender=sender,
        number_space=number_space,
        packet_number=packet_numbers.allocate(number_space),
        frames=tuple(frames),
        header_size=header_size,
        authentication_tag_size=authentication_tag_size,
        is_probe=is_probe,
    )


def make_datagram(
    *,
    sender: EndpointRole,
    packets: Iterable[QuicPacket],
    minimum_size: int = 0,
) -> UdpDatagram:
    packet_tuple = tuple(packets)
    encoded_size = sum(
        packet.encoded_size
        for packet in packet_tuple
    )

    return UdpDatagram(
        sender=sender,
        packets=packet_tuple,
        udp_payload_size=max(
            minimum_size,
            encoded_size,
        ),
    )


# ============================================================
# Recovery-aware endpoint
# ============================================================

@dataclass
class QuicEndpoint:
    role: EndpointRole

    packet_numbers: PacketNumberGenerator = field(
        default_factory=PacketNumberGenerator
    )
    acknowledgments: AckTracker = field(
        default_factory=AckTracker
    )
    recovery: LossRecovery = field(
        default_factory=lambda: LossRecovery(
            rtt=RttEstimator(),
            congestion=CongestionController(),
        )
    )

    def receive_datagram(
        self,
        datagram: UdpDatagram,
        *,
        receive_time_ms: float,
    ) -> listevents: list[RecoveryEvent] = []

        for packet in datagram.packets:
            self.acknowledgments.on_packet_received(
                packet,
                receive_time_ms=receive_time_ms,
            )

            for frame in packet.frames:
                if isinstance(frame, AckFrame):
                    event = self.recovery.on_ack_received(
                        number_space=packet.number_space,
                        ack=frame,
                        receive_time_ms=receive_time_ms,
                    )
                    events.append(event)

        return events

    def build_ack_datagram(
        self,
        *,
        number_space: PacketNumberSpace,
        now_ms: float,
    ) -> UdpDatagram | None:
        ack = self.acknowledgments.generate_ack(
            number_space=number_space,
            now_ms=now_ms,
        )

        if ack is None:
            return None

        packet = make_packet(
            sender=self.role,
            number_space=number_space,
            packet_numbers=self.packet_numbers,
            frames=(ack,),
        )

        return make_datagram(
            sender=self.role,
            packets=(packet,),
        )

    def build_retransmission_datagrams(
        self,
        *,
        number_space: PacketNumberSpace,
        crypto_frames: Iterable[CryptoFrame],
        maximum_datagram_size: int = 1_200,
    ) -> list"""
        Place retransmitted CRYPTO ranges into new packets.

        Original QUIC packet numbers are never reused.
        """

        datagrams: list[UdpDatagram] = []

        for crypto_frame in crypto_frames:
            packet = make_packet(
                sender=self.role,
                number_space=number_space,
                packet_numbers=self.packet_numbers,
                frames=(crypto_frame,),
            )

            datagram = make_datagram(
                sender=self.role,
                packets=(packet,),
            )

            if datagram.udp_payload_size > maximum_datagram_size:
                raise ValueError(
                    "CRYPTO retransmission exceeds datagram size; "
                    "split the CRYPTO range before retransmitting"
                )

            datagrams.append(datagram)

        return datagrams

    def build_pto_probes(
        self,
        *,
        number_space: PacketNumberSpace,
    ) -> listprobe_frames = self.recovery.on_pto_expired(
            number_space=number_space,
        )

        datagrams: list[UdpDatagram] = []

        for frame in probe_frames:
            packet = make_packet(
                sender=self.role,
                number_space=number_space,
                packet_numbers=self.packet_numbers,
                frames=(frame,),
                is_probe=True,
            )

            datagrams.append(
                make_datagram(
                    sender=self.role,
                    packets=(packet,),
                )
            )

        return datagrams


# ============================================================
# Retry policy with ACK and recovery awareness
# ============================================================

def decide_retry(
    *,
    connection: ConnectionContext,
    pre_validation_datagrams: Iterable[UdpDatagram],
) -> RetryDecision:
    if connection.address_validated:
        return RetryDecision.SKIP_RETRY

    required = sum(
        datagram.udp_payload_size
        for datagram in pre_validation_datagrams
    )

    remaining = (
        connection.remaining_amplification_budget or 0
    )
    margin = remaining - required

    if margin < 0:
        return RetryDecision.SEND_RETRY

    if margin < connection.minimum_safe_margin:
        if (
            connection.spoofing_risk_high
            or connection.server_under_attack
        ):
            return RetryDecision.SEND_RETRY

        return RetryDecision.CONDITIONAL_RETRY

    if (
        connection.spoofing_risk_high
        or connection.server_under_attack
    ):
        return RetryDecision.CONDITIONAL_RETRY

    return RetryDecision.SKIP_RETRY


# ============================================================
# Deterministic loss scenario
# ============================================================

def demonstrate_ack_and_loss_recovery() -> None:
    """
    Send six server Handshake packets and deliberately omit packets
    1 and 4 from the client's received set.

    Receiving ACK ranges for packets 5 and 2-3 makes packet 1 cross
    the default packet-loss threshold when the largest acknowledged
    packet is 5.

    Packet 4 remains outstanding unless the time threshold is also
    crossed.
    """

    server = QuicEndpoint(role=EndpointRole.SERVER)
    client = QuicEndpoint(role=EndpointRole.CLIENT)

    sent_datagrams: list[UdpDatagram] = []

    for offset in range(0, 6_000, 1_000):
        packet = make_packet(
            sender=EndpointRole.SERVER,
            number_space=PacketNumberSpace.HANDSHAKE,
            packet_numbers=server.packet_numbers,
            frames=(
                CryptoFrame(
                    offset=offset,
                    data_length=1_000,
                ),
            ),
        )

        datagram = make_datagram(
            sender=EndpointRole.SERVER,
            packets=(packet,),
        )

        server.recovery.on_packet_sent(
            packet,
            sent_time_ms=float(packet.packet_number * 2),
        )

        sent_datagrams.append(datagram)

    # Deliver packet numbers 0, 2, 3, and 5.
    delivered = {0, 2, 3, 5}

    for datagram in sent_datagrams:
        packet = datagram.packets[0]

        if packet.packet_number in delivered:
            client.receive_datagram(
                datagram,
                receive_time_ms=50.0,
            )

    ack_datagram = client.build_ack_datagram(
        number_space=PacketNumberSpace.HANDSHAKE,
        now_ms=50.0,
    )

    if ack_datagram is None:
        raise RuntimeError("Client failed to create ACK")

    events = server.receive_datagram(
        ack_datagram,
        receive_time_ms=100.0,
    )

    event = events[0]

    print("\nACK and loss-recovery demonstration")
    print("=" * 56)
    print(f"ACK ranges          : {
        [
            (item.smallest, item.largest)
            for item in next(
                frame
                for frame in ack_datagram.packets[0].frames
                if isinstance(frame, AckFrame)
            ).ranges
        ]
    }")
    print(f"Newly acknowledged  : {event.acknowledged}")
    print(f"Declared lost       : {event.lost}")
    print(
        "CRYPTO retransmits : "
        f"{[
            (frame.offset, frame.data_length)
            for frame in event.crypto_retransmissions
        ]}"
    )
    print(
        "Bytes in flight     : "
        f"{server.recovery.congestion.bytes_in_flight:,}"
    )
    print(
        "Congestion window   : "
        f"{server.recovery.congestion.congestion_window:,}"
    )

    retransmissions = server.build_retransmission_datagrams(
        number_space=PacketNumberSpace.HANDSHAKE,
        crypto_frames=event.crypto_retransmissions,
    )

    for datagram in retransmissions:
        packet = datagram.packets[0]

        server.recovery.on_packet_sent(
            packet,
            sent_time_ms=101.0,
        )

    print(
        "Retransmission PNs  : "
        f"{[
            datagram.packets[0].packet_number
            for datagram in retransmissions
        ]}"
    )


# ============================================================
# PTO scenario
# ============================================================

def demonstrate_pto() -> None:
    server = QuicEndpoint(role=EndpointRole.SERVER)

    packet = make_packet(
        sender=EndpointRole.SERVER,
        number_space=PacketNumberSpace.HANDSHAKE,
        packet_numbers=server.packet_numbers,
        frames=(
            CryptoFrame(
                offset=0,
                data_length=900,
            ),
        ),
    )

    server.recovery.on_packet_sent(
        packet,
        sent_time_ms=0.0,
    )

    deadline = server.recovery.get_pto_deadline_ms(
        number_space=PacketNumberSpace.HANDSHAKE,
        now_ms=0.0,
    )

    probes = server.build_pto_probes(
        number_space=PacketNumberSpace.HANDSHAKE,
    )

    print("\nPTO demonstration")
    print("=" * 56)
    print(f"Initial PTO deadline: {deadline:.2f} ms")
    print(f"Probe datagrams     : {len(probes)}")
    print(
        "Probe packet numbers: "
        f"{[
            item.packets[0].packet_number
            for item in probes
        ]}"
    )


# ============================================================
# Self-tests
# ============================================================

def run_self_tests() -> None:
    assert build_ack_ranges([1, 2, 3, 5, 6, 9]) == (
        AckRange(9, 9),
        AckRange(5, 6),
        AckRange(1, 3),
    )

    ack_only = QuicPacket(
        sender=EndpointRole.CLIENT,
        number_space=PacketNumberSpace.HANDSHAKE,
        packet_number=0,
        frames=(
            AckFrame(
                ranges=(AckRange(0, 3),),
            ),
        ),
        header_size=24,
        authentication_tag_size=16,
    )

    assert not ack_only.ack_eliciting
    assert not ack_only.in_flight

    padded_ack = QuicPacket(
        sender=EndpointRole.CLIENT,
        number_space=PacketNumberSpace.INITIAL,
        packet_number=1,
        frames=(
            AckFrame(
                ranges=(AckRange(0, 0),),
            ),
            PaddingFrame(length=1_100),
        ),
        header_size=24,
        authentication_tag_size=16,
    )

    assert not padded_ack.ack_eliciting
    assert padded_ack.in_flight

    crypto_packet = QuicPacket(
        sender=EndpointRole.SERVER,
        number_space=PacketNumberSpace.HANDSHAKE,
        packet_number=2,
        frames=(
            CryptoFrame(
                offset=0,
                data_length=100,
            ),
        ),
        header_size=24,
        authentication_tag_size=16,
    )

    assert crypto_packet.ack_eliciting
    assert crypto_packet.in_flight

    rtt = RttEstimator()

    rtt.update(
        sent_time_ms=0.0,
        ack_receive_time_ms=100.0,
        ack_delay_ms=0.0,
        number_space=PacketNumberSpace.HANDSHAKE,
    )

    assert rtt.latest_rtt_ms == 100.0
    assert rtt.smoothed_rtt_ms == 100.0
    assert rtt.rtt_variance_ms == 50.0

    print("Self-tests passed.")


# ============================================================
# Main
# ============================================================

def main() -> None:
    run_self_tests()
    demonstrate_ack_and_loss_recovery()
    demonstrate_pto()


if __name__ == "__main__":
    main()

What this adds
Independent packet-number spaces: Initial, Handshake, and Application Data.
ACK range encoding: discontiguous receipt is represented as selective ranges.
ACK scheduling: Initial and Handshake packets are acknowledged immediately in this model; Application Data can use a two-packet threshold.
ACK-only behavior: ACK-only packets do not trigger another ACK and do not consume congestion-window capacity unless they also contain padding.
RTT tracking: latest_rtt, min_rtt, smoothed_rtt, and rttvar.
Loss detection: packet threshold defaults to 3; time threshold defaults to 9/8 of the relevant RTT estimate.
CRYPTO recovery: lost CRYPTO ranges are placed into newly numbered packets rather than retransmitting the original packet.
PTO: exponential backoff and up to two ack-eliciting probe packets.
Congestion response: slow start, additive congestion avoidance, and multiplicative reduction on a new loss event.
Amplification interaction: retransmissions and padded datagrams consume the server’s pre-validation amplification allowance, while received client ACK datagrams increase the server allowance by three times their UDP payload size.

RFC 9002 specifies that QUIC packet numbers are not reused, so recovery retransmits information in new packets rather than retransmitting an identical packet. It also defines a default packet-loss threshold of 3, a time threshold of 9/8, RTT estimation, PTO-based probing, and separate recovery state for packet-number spaces.

One deliberate boundary remains: this is a deterministic analytical simulator, not a byte-valid QUIC stack. It does not yet include ECN counters, ACK_FREQUENCY, pacing, persistent-congestion detection, key discard timing, or a full event-clock/network queue.

Below is a drop-in implementation for the packet and recovery model. It adds negotiation state, `ACK_FREQUENCY`, `IMMEDIATE_ACK`, sequence-number filtering, acknowledgment timers, threshold and reordering triggers, ECN transition handling, loss recovery integration, and ACK-frequency-aware PTO calculation.
This targets draft-ietf-quic-ack-frequency-14, dated February 5, 2026. It is still an active Internet-Draft rather than a finalized RFC. The draft defines `ACK_FREQUENCY` with sequence number, ack-eliciting threshold, requested maximum ACK delay, and reordering threshold fields. [\[ietf.org\]](https://www.ietf.org/archive/id/draft-ietf-quic-ack-frequency-14.html), [\[datatracker.ietf.org\]](https://datatracker.ietf.org/doc/draft-ietf-quic-ack-frequency/14/)

from future import annotations
from dataclasses import dataclass, field
from enum import Enum, auto
from math import inf
from typing import Iterable, Protocol, TypeAlias
# ============================================================
# Constants
# ============================================================
ACK_FREQUENCY_FRAME_TYPE = 0xAF
IMMEDIATE_ACK_FRAME_TYPE = 0x1F
MAX_QUIC_ACK_DELAY_MS = 16_384.0
# ============================================================
# Enumerations
# ============================================================
class EndpointRole(Enum):
    CLIENT = auto()
    SERVER = auto()
class PacketNumberSpace(Enum):
    INITIAL = auto()
    HANDSHAKE = auto()
    APPLICATION = auto()
class PacketState(Enum):
    OUTSTANDING = auto()
    ACKNOWLEDGED = auto()
    LOST = auto()
    DISCARDED = auto()
class FrameType(Enum):
    ACK = auto()
    CRYPTO = auto()
    PADDING = auto()
    PING = auto()
    ACK_FREQUENCY = auto()
    IMMEDIATE_ACK = auto()
class EcnCodepoint(Enum):
    NOT_ECT = auto()
    ECT_0 = auto()
    ECT_1 = auto()
    CE = auto()
class AckTrigger(Enum):
    NONE = auto()
    PACKET_THRESHOLD = auto()
    MAX_ACK_DELAY = auto()
    REORDERING = auto()
    IMMEDIATE_ACK = auto()
    CE_TRANSITION = auto()
    LONG_IDLE = auto()
class ProtocolViolation(ValueError):
    pass
# ============================================================
# QUIC variable-length integer accounting
# ============================================================
def quic_varint_length(value: int) -> int:
    if value < 0:
        raise ValueError("QUIC variable integer cannot be negative")
    if value <= 63:
        return 1
    if value <= 16_383:
        return 2
    if value <= 1_073_741_823:
        return 4
    if value <= 4_611_686_018_427_387_903:
        return 8
    raise ValueError("Value exceeds the QUIC variable-integer range")
# ============================================================
# Frame protocol and frame implementations
# ============================================================
class Frame(Protocol):
    @property
    def frame_type(self) -> FrameType:
        ...
    @property
    def encoded_size(self) -> int:
        ...
@dataclass(frozen=True)
class CryptoFrame:
    offset: int
    data_length: int
    def post_init(self) -> None:
        if self.offset < 0:
            raise ValueError("CRYPTO offset cannot be negative")
        if self.data_length < 0:
            raise ValueError("CRYPTO data length cannot be negative")
    @property
    def frame_type(self) -> FrameType:
        return FrameType.CRYPTO
    @property
    def encoded_size(self) -> int:
        return (
            1
            + quic_varint_length(self.offset)
            + quic_varint_length(self.data_length)
            + self.data_length
        )
@dataclass(frozen=True)
class AckRange:
    smallest: int
    largest: int
    def post_init(self) -> None:
        if self.smallest < 0:
            raise ValueError("ACK range cannot contain negative numbers")
        if self.largest < self.smallest:
            raise ValueError("ACK range largest cannot be below smallest")
    @property
    def length(self) -> int:
        return self.largest - self.smallest + 1
    def contains(self, packet_number: int) -> bool:
        return self.smallest <= packet_number <= self.largest
@dataclass(frozen=True)
class AckFrame:
    ranges: tuple[AckRange, ...]
    ack_delay_ms: float = 0.0
    def post_init(self) -> None:
        if not self.ranges:
            raise ValueError("ACK frame requires at least one range")
        if self.ack_delay_ms < 0:
            raise ValueError("ACK delay cannot be negative")
    @property
    def frame_type(self) -> FrameType:
        return FrameType.ACK
    @property
    def largest_acknowledged(self) -> int:
        return max(item.largest for item in self.ranges)
    def acknowledges(self, packet_number: int) -> bool:
        return any(
            item.contains(packet_number)
            for item in self.ranges
        )
    @property
    def encoded_size(self) -> int:
        ordered = sorted(
            self.ranges,
            key=lambda item: item.largest,
            reverse=True,
        )
        largest = ordered[0].largest
        first_range_length = ordered[0].length - 1
        range_count = len(ordered) - 1
        ack_delay = max(0, round(self.ack_delay_ms))
        size = (
            1
            + quic_varint_length(largest)
            + quic_varint_length(ack_delay)
            + quic_varint_length(range_count)
            + quic_varint_length(first_range_length)
        )
        previous = ordered[0]
        for current in ordered[1:]:
            missing_packets = previous.smallest - current.largest - 1
            if missing_packets < 1:
                raise ValueError(
                    "ACK ranges overlap or are not separated"
                )
            encoded_gap = missing_packets - 1
            encoded_range = current.length - 1
            size += (
                quic_varint_length(encoded_gap)
                + quic_varint_length(encoded_range)
            )
            previous = current
        return size
@dataclass(frozen=True)
class PaddingFrame:
    length: int
    def post_init(self) -> None:
        if self.length < 0:
            raise ValueError("Padding length cannot be negative")
    @property
    def frame_type(self) -> FrameType:
        return FrameType.PADDING
    @property
    def encoded_size(self) -> int:
        return self.length
@dataclass(frozen=True)
class PingFrame:
    @property
    def frame_type(self) -> FrameType:
        return FrameType.PING
    @property
    def encoded_size(self) -> int:
        return 1
@dataclass(frozen=True)
class AckFrequencyFrame:
    sequence_number: int
    ack_eliciting_threshold: int
    requested_max_ack_delay_us: int
    reordering_threshold: int
    def post_init(self) -> None:
        values = (
            self.sequence_number,
            self.ack_eliciting_threshold,
            self.requested_max_ack_delay_us,
            self.reordering_threshold,
        )
        if any(value < 0 for value in values):
            raise ValueError(
                "ACK_FREQUENCY fields cannot be negative"
            )
    @property
    def frame_type(self) -> FrameType:
        return FrameType.ACK_FREQUENCY
    @property
    def requested_max_ack_delay_ms(self) -> float:
        return self.requested_max_ack_delay_us / 1_000.0
    @property
    def encoded_size(self) -> int:
        return (
            quic_varint_length(ACK_FREQUENCY_FRAME_TYPE)
            + quic_varint_length(self.sequence_number)
            + quic_varint_length(self.ack_eliciting_threshold)
            + quic_varint_length(self.requested_max_ack_delay_us)
            + quic_varint_length(self.reordering_threshold)
        )
@dataclass(frozen=True)
class ImmediateAckFrame:
    @property
    def frame_type(self) -> FrameType:
        return FrameType.IMMEDIATE_ACK
    @property
    def encoded_size(self) -> int:
        return quic_varint_length(IMMEDIATE_ACK_FRAME_TYPE)
QuicFrame: TypeAlias = (
    AckFrame
    | CryptoFrame
    | PaddingFrame
    | PingFrame
    | AckFrequencyFrame
    | ImmediateAckFrame
)
# ============================================================
# Packet and datagram representations
# ============================================================
@dataclass
class QuicPacket:
    sender: EndpointRole
    number_space: PacketNumberSpace
    packet_number: int
    frames: tuple[QuicFrame, ...]
    header_size: int = 24
    authentication_tag_size: int = 16
    sent_time_ms: float | None = None
    state: PacketState = PacketState.OUTSTANDING
    is_probe: bool = False
    ecn: EcnCodepoint = EcnCodepoint.NOT_ECT
    def post_init(self) -> None:
        if self.packet_number < 0:
            raise ValueError("Packet number cannot be negative")
    @property
    def frame_bytes(self) -> int:
        return sum(frame.encoded_size for frame in self.frames)
    @property
    def encoded_size(self) -> int:
        return (
            self.header_size
            + self.frame_bytes
            + self.authentication_tag_size
        )
    @property
    def ack_eliciting(self) -> bool:
        non_eliciting = {
            FrameType.ACK,
            FrameType.PADDING,
        }
        return any(
            frame.frame_type not in non_eliciting
            for frame in self.frames
        )
    @property
    def in_flight(self) -> bool:
        contains_padding = any(
            frame.frame_type is FrameType.PADDING
            for frame in self.frames
        )
        return (
            self.state is PacketState.OUTSTANDING
            and (self.ack_eliciting or contains_padding)
        )
@dataclass(frozen=True)
class UdpDatagram:
    sender: EndpointRole
    packets: tuple[QuicPacket, ...]
    udp_payload_size: int
    def post_init(self) -> None:
        if not self.packets:
            raise ValueError("Datagram requires at least one packet")
        if self.udp_payload_size < 0:
            raise ValueError("UDP payload size cannot be negative")
        if any(packet.sender is not self.sender for packet in self.packets):
            raise ValueError("Mixed packet senders in one datagram")
        encoded_size = sum(
            packet.encoded_size
            for packet in self.packets
        )
        if encoded_size > self.udp_payload_size:
            raise ValueError(
                f"Packets exceed UDP payload: "
                f"{encoded_size} > {self.udp_payload_size}"
            )
# ============================================================
# ACK range construction
# ============================================================
def build_ack_ranges(
    packet_numbers: Iterable[int],
) -> tuple[AckRange, ...]:
    numbers = sorted(set(packet_numbers), reverse=True)
    if not numbers:
        return ()
    ranges: list[AckRange] = []
    largest = numbers[0]
    smallest = numbers[0]
    for packet_number in numbers[1:]:
        if packet_number == smallest - 1:
            smallest = packet_number
            continue
        ranges.append(
            AckRange(
                smallest=smallest,
                largest=largest,
            )
        )
        largest = packet_number
        smallest = packet_number
    ranges.append(
        AckRange(
            smallest=smallest,
            largest=largest,
        )
    )
    return tuple(ranges)
# ============================================================
# ACK_FREQUENCY negotiation and policy state
# ============================================================
@dataclass
class AckFrequencyNegotiation:
    local_min_ack_delay_ms: float = 1.0
    peer_min_ack_delay_ms: float | None = None
    local_support: bool = False
    peer_support: bool = False
    handshake_confirmed: bool = False
    def post_init(self) -> None:
        if self.local_min_ack_delay_ms < 0:
            raise ValueError("min_ack_delay cannot be negative")
    @property
    def negotiated(self) -> bool:
        return (
            self.local_support
            and self.peer_support
            and self.handshake_confirmed
        )
    def validate_send(self, number_space: PacketNumberSpace) -> None:
        if not self.negotiated:
            raise ProtocolViolation(
                "ACK_FREQUENCY extension was not negotiated"
            )
        if number_space is not PacketNumberSpace.APPLICATION:
            raise ProtocolViolation(
                "ACK_FREQUENCY and IMMEDIATE_ACK require "
                "1-RTT packet protection"
            )
@dataclass
class AckFrequencyReceiverState:
    """
    Instructions received from the peer about how this endpoint
    should generate acknowledgments.
    """
    min_ack_delay_ms: float = 1.0
    largest_processed_sequence: int = -1
    ack_eliciting_threshold: int = 1
    max_ack_delay_ms: float = 25.0
    reordering_threshold: int = 1
    def apply(
        self,
        frame: AckFrequencyFrame,
    ) -> bool:
        """
        Return True when a newer frame is applied.
        Duplicate and obsolete sequence numbers are ignored.
        """
        if frame.sequence_number <= self.largest_processed_sequence:
            return False
        requested_delay = frame.requested_max_ack_delay_ms
        if requested_delay < self.min_ack_delay_ms:
            raise ProtocolViolation(
                "Requested Max Ack Delay is below min_ack_delay"
            )
        if requested_delay >= MAX_QUIC_ACK_DELAY_MS:
            raise ProtocolViolation(
                "Requested Max Ack Delay is not valid for QUIC"
            )
        self.largest_processed_sequence = frame.sequence_number
        self.ack_eliciting_threshold = (
            frame.ack_eliciting_threshold
        )
        self.max_ack_delay_ms = requested_delay
        self.reordering_threshold = frame.reordering_threshold
        return True
@dataclass(frozen=True)
class InFlightAckFrequency:
    packet_number: int
    sequence_number: int
    requested_max_ack_delay_ms: float
@dataclass
class AckFrequencySenderState:
    """
    Tracks ACK_FREQUENCY settings this endpoint has requested from
    its peer.
    The in-flight requested delays are used by PTO calculation.
    """
    next_sequence_number: int = 0
    peer_max_ack_delay_ms: float = 25.0
    last_requested_threshold: int = 1
    last_requested_reordering_threshold: int = 1
    in_flight: dict[int, InFlightAckFrequency] = field(
        default_factory=dict
    )
    def create_frame(
        self,
        *,
        ack_eliciting_threshold: int,
        requested_max_ack_delay_ms: float,
        reordering_threshold: int,
        peer_min_ack_delay_ms: float,
    ) -> AckFrequencyFrame:
        if ack_eliciting_threshold < 0:
            raise ValueError(
                "ack_eliciting_threshold cannot be negative"
            )
        if reordering_threshold < 0:
            raise ValueError(
                "reordering_threshold cannot be negative"
            )
        if requested_max_ack_delay_ms < peer_min_ack_delay_ms:
            raise ValueError(
                "Requested delay is below peer min_ack_delay"
            )
        if requested_max_ack_delay_ms >= MAX_QUIC_ACK_DELAY_MS:
            raise ValueError(
                "Requested delay is too large for QUIC"
            )
        frame = AckFrequencyFrame(
            sequence_number=self.next_sequence_number,
            ack_eliciting_threshold=ack_eliciting_threshold,
            requested_max_ack_delay_us=round(
                requested_max_ack_delay_ms * 1_000
            ),
            reordering_threshold=reordering_threshold,
        )
        self.next_sequence_number += 1
        self.last_requested_threshold = ack_eliciting_threshold
        self.last_requested_reordering_threshold = (
            reordering_threshold
        )
        return frame
    def record_sent(
        self,
        *,
        packet_number: int,
        frame: AckFrequencyFrame,
    ) -> None:
        self.in_flight[packet_number] = InFlightAckFrequency(
            packet_number=packet_number,
            sequence_number=frame.sequence_number,
            requested_max_ack_delay_ms=(
                frame.requested_max_ack_delay_ms
            ),
        )
    def acknowledge_packet(self, packet_number: int) -> None:
        request = self.in_flight.pop(packet_number, None)
        if request is not None:
            self.peer_max_ack_delay_ms = (
                request.requested_max_ack_delay_ms
            )
    def mark_packet_lost(
        self,
        packet_number: int,
    ) -> InFlightAckFrequency | None:
        return self.in_flight.pop(packet_number, None)
    def pto_ack_delay_ms(
        self,
        *,
        ack_eliciting_packets_in_flight: int,
    ) -> float:
        """
        Use the greatest current or in-flight delay.
        The delay can be excluded when enough ack-eliciting packets
        are in flight to exceed the requested packet threshold,
        except where a zero reordering threshold requires the PTO to
        remain larger than max_ack_delay.
        """
        candidate_delays = [self.peer_max_ack_delay_ms]
        candidate_delays.extend(
            item.requested_max_ack_delay_ms
            for item in self.in_flight.values()
        )
        effective_delay = max(candidate_delays)
        threshold_exceeded = (
            ack_eliciting_packets_in_flight
            > self.last_requested_threshold
        )
        if (
            threshold_exceeded
            and self.last_requested_reordering_threshold != 0
        ):
            return 0.0
        return effective_delay
# ============================================================
# ACK timing and scheduling
# ============================================================
@dataclass
class AckSpaceState:
    received_packet_numbers: set[int] = field(default_factory=set)
    received_ack_eliciting_numbers: set[int] = field(
        default_factory=set
    )
    ack_eliciting_since_last_ack: int = 0
    largest_received: int | None = None
    largest_acked_sent: int | None = None
    first_unacked_ack_eliciting_time_ms: float | None = None
    last_ack_sent_time_ms: float | None = None
    immediate_ack_requested: bool = False
    previous_ecn: EcnCodepoint = EcnCodepoint.NOT_ECT
@dataclass(frozen=True)
class AckDecision:
    should_ack: bool
    trigger: AckTrigger
    deadline_ms: float | None
@dataclass
class AckTracker:
    receiver_policy: AckFrequencyReceiverState
    spaces: dict[PacketNumberSpace, AckSpaceState] = field(
        default_factory=lambda: {
            space: AckSpaceState()
            for space in PacketNumberSpace
        }
    )
    def process_control_frame(
        self,
        frame: QuicFrame,
        *,
        number_space: PacketNumberSpace,
    ) -> bool:
        if number_space is not PacketNumberSpace.APPLICATION:
            if isinstance(
                frame,
                (AckFrequencyFrame, ImmediateAckFrame),
            ):
                raise ProtocolViolation(
                    "ACK frequency control frame outside "
                    "Application Data packet-number space"
                )
        if isinstance(frame, AckFrequencyFrame):
            return self.receiver_policy.apply(frame)
        if isinstance(frame, ImmediateAckFrame):
            self.spaces[
                PacketNumberSpace.APPLICATION
            ].immediate_ack_requested = True
            return True
        return False
    def on_packet_received(
        self,
        packet: QuicPacket,
        *,
        receive_time_ms: float,
        smoothed_rtt_ms: float | None = None,
    ) -> AckDecision:
        state = self.spaces[packet.number_space]
        previous_largest = state.largest_received
        state.received_packet_numbers.add(packet.packet_number)
        state.largest_received = max(
            packet.packet_number,
            state.largest_received
            if state.largest_received is not None
            else packet.packet_number,
        )
        for frame in packet.frames:
            self.process_control_frame(
                frame,
                number_space=packet.number_space,
            )
        if not packet.ack_eliciting:
            return self.current_decision(
                number_space=packet.number_space,
                now_ms=receive_time_ms,
                smoothed_rtt_ms=smoothed_rtt_ms,
            )
        state.received_ack_eliciting_numbers.add(
            packet.packet_number
        )
        state.ack_eliciting_since_last_ack += 1
        if state.first_unacked_ack_eliciting_time_ms is None:
            state.first_unacked_ack_eliciting_time_ms = (
                receive_time_ms
            )
        if state.immediate_ack_requested:
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.IMMEDIATE_ACK,
                deadline_ms=receive_time_ms,
            )
        if self._ce_transition(packet.ecn, state.previous_ecn):
            state.previous_ecn = packet.ecn
            if self.receiver_policy.ack_eliciting_threshold > 1:
                return AckDecision(
                    should_ack=True,
                    trigger=AckTrigger.CE_TRANSITION,
                    deadline_ms=receive_time_ms,
                )
        else:
            state.previous_ecn = packet.ecn
        if packet.number_space in {
            PacketNumberSpace.INITIAL,
            PacketNumberSpace.HANDSHAKE,
        }:
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.PACKET_THRESHOLD,
                deadline_ms=receive_time_me_ms,
            )
        if self._reordering_requires_ack(
            state=state,
            received_packet_number=packet.packet_number,
            previous_largest=previous_largest,
        ):
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.REORDERING,
                deadline_ms=receive_time_ms,
            )
        if (
            state.ack_eliciting_since_last_ack
            > self.receiver_policy.ack_eliciting_threshold
        ):
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.PACKET_THRESHOLD,
                deadline_ms=receive_time_ms,
            )
        if (
            smoothed_rtt_ms is not None
            and state.last_ack_sent_time_ms is not None
            and receive_time_ms - state.last_ack_sent_time_ms
            > smoothed_rtt_ms
        ):
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.LONG_IDLE,
                deadline_ms=receive_time_ms,
            )
        return self.current_decision(
            number_space=packet.number_space,
            now_ms=receive_time_ms,
            smoothed_rtt_ms=smoothed_rtt_ms,
        )
    def current_decision(
        self,
        *,
        number_space: PacketNumberSpace,
        now_msloat,
        smoothed_rtt_ms: float | None = None,
    ) -> AckDecision:
        state = self.spaces[number_space]
        if state.immediate_ack_requested:
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.IMMEDIATE_ACK,
                deadline_ms=now_ms,
            )
        if state.first_unacked_ack_eliciting_time_ms is None:
            return AckDecision(
                should_ack=False,
                trigger=AckTrigger.NONE,
                deadline_ms=None,
            )
        if number_space in {
            PacketNumberSpace.INITIAL,
            PacketNumberSpace.HANDSHAKE,
        }:
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.PACKET_THRESHOLD,
                deadline_ms=now_ms,
            )
        deadline = (
            state.first_unacked_ack_eliciting_time_ms
            + self.receiver_policy.max_ack_delay_ms
        )
        if now_ms >= deadline:
            return AckDecision(
                should_ack=True,
                trigger=AckTrigger.MAX_ACK_DELAY,
                deadline_ms=deadline,
            )
        return AckDecision(
            should_ack=False,
            trigger=AckTrigger.NONE,
            deadline_ms=deadline,
        )
    def generate_ack(
        self,
        *,
        number_space: PacketNumberSpace,
        now_ms: float,
    ) -> AckFrame | None:
        state = self.spaces[number_space]
        if not state.received_packet_numbers:
            return None
        if number_space in {
            PacketNumberSpace.INITIAL,
            PacketNumberSpace.HANDSHAKE,
        }:
            ack_delay_ms = 0.0
        elif state.first_unacked_ack_eliciting_time_ms is None:
            ack_delay_ms = 0.0
        else:
            ack_delay_ms = max(
                0.0,
                now_ms
                - state.first_unacked_ack_eliciting_time_ms,
            )
        ack = AckFrame(
            ranges=build_ack_ranges(
                state.received_packet_numbers
            ),
            ack_delay_ms=ack_delay_ms,
        )
        state.largest_acked_sent = ack.largest_acknowledged
        state.ack_eliciting_since_last_ack = 0
        state.first_unacked_ack_eliciting_time_ms = None
        state.last_ack_sent_time_ms = now_ms
        state.immediate_ack_requested = False
        return ack
    def _reordering_requires_ack(
        self,
        *,
        state: AckSpaceState,
        received_packet_number: int,
        previous_largest: int | None,
    ) -> bool:
        threshold = self.receiver_policy.reordering_threshold
        if threshold == 0:
            return False
        if previous_largest is None:
            return False
        received_out_of_order = (
            received_packet_number < previous_largest
        )
        created_gap = (
            received_packet_number > previous_largest + 1
        )
        if not received_out_of_order and not created_gap:
            return False
        largest_unacked = max(
            state.received_ack_eliciting_numbers,
            default=received_packet_number,
        )
        largest_acked = state.largest_acked_sent
        if largest_acked is not None:
            largest_reported_missing = largest_acked - threshold
        else:
            largest_reported_missing = -1
        missing = [
            packet_number
            for packet_number in range(
                largest_reported_missing + 1,
                largest_unacked,
            )
            if packet_number
            not in state.received_packet_numbers
        ]
        if missing:
            smallest_unreported_missing = min(missing)
            if (
                largest_unacked - smallest_unreported_missing
                >= threshold
            ):
                return True
        if (
            largest_acked is not None
            and received_packet_number
            <= largest_acked - threshold
        ):
            return True
        return False
    @staticmethod
    def _ce_transition(
        current: EcnCodepoint,
        previous: EcnCodepoint,
    ) -> bool:
        return (
            current is EcnCodepoint.CE
            and previous is not EcnCodepoint.CE
        )
# ============================================================
# RTT and ACK-frequency-aware PTO
# ============================================================
@dataclass
class RttEstimator:
    latest_rtt_ms: float = 0.0
    min_rtt_ms: float = inf
    smoothed_rtt_ms: float | None = None
    rtt_variance_ms: float | None = None
    granularity_ms: float = 1.0
    def update(
        self,
        *,
        sent_time_ms: float,
        ack_receive_time_ms: float,
        ack_delay_ms: float,
        number_space: PacketNumberSpace,
        peer_max_ack_delay_ms: float,
    ) -> None:
        latest = ack_receive_time_ms - sent_time_ms
        if latest < 0:
            raise ValueError("ACK precedes packet transmission")
        self.latest_rtt_ms = latest
        self.min_rtt_ms = min(self.min_rtt_ms, latest)
        adjusted = latest
        if number_space is PacketNumberSpace.APPLICATION:
            bounded_delay = min(
                ack_delay_ms,
                peer_max_ack_delay_ms,
            )
            if latest - self.min_rtt_ms >= bounded_delay:
                adjusted = latest - bounded_delay
        if self.smoothed_rtt_ms is None:
            self.smoothed_rtt_ms = adjusted
            self.rtt_variance_ms = adjusted / 2.0
            return
        assert self.rtt_variance_ms is not None
        previous_smoothed = self.smoothed_rtt_ms
        self.rtt_variance_ms = (
            0.75 * self.rtt_variance_ms
            + 0.25 * abs(previous_smoothed - adjusted)
        )
        self.smoothed_rtt_ms = (
            0.875 * previous_smoothed
            + 0.125 * adjusted
        )
    def pto_duration_ms(
        self,
        *,
        number_space: PacketNumberSpace,
        pto_count: int,
        ack_frequency: AckFrequencySenderState,
        ack_eliciting_packets_in_flight: int,
    ) -> float:
        smoothed = self.smoothed_rtt_ms or 333.0
        variation = self.rtt_variance_ms or smoothed / 2.0
        duration = (
            smoothed
            + max(
                4.0 * variation,
                self.granularity_ms,
            )
        )
        if number_space is PacketNumberSpace.APPLICATION:
            duration += ack_frequency.pto_ack_delay_ms(
                ack_eliciting_packets_in_flight=(
                    ack_eliciting_packets_in_flight
                )
            )
        return duration * (2 ** pto_count)
# ============================================================
# Packet-number allocation and endpoint
# ============================================================
@dataclass
class PacketNumberGenerator:
    next_number: dict[PacketNumberSpace, int] = field(
        default_factory=lambda: {
            space: 0
            for space in PacketNumberSpace
        }
    )
    def allocate(
        self,
        number_space: PacketNumberSpace,
    ) -> int:
        packet_number = self.next_number[number_space]
        self.next_number[number_space] += 1
        return packet_number
@dataclass
class QuicEndpoint:
    role: EndpointRole
    negotiation: AckFrequencyNegotiation = field(
        default_factory=AckFrequencyNegotiation
    )
    packet_numbers: PacketNumberGenerator = field(
        default_factory=PacketNumberGenerator
    )
    ack_sender: AckFrequencySenderState = field(
        default_factory=AckFrequencySenderState
    )
    ack_receiver: AckFrequencyReceiverState = field(
        default_factory=AckFrequencyReceiverState
    )
    ack_tracker: AckTracker = field(init=False)
    rtt: RttEstimator = field(default_factory=RttEstimator)
    sent_packets: dict[
        PacketNumberSpace,
        dict[int, QuicPacket],
    ] = field(
        default_factory=lambda: {
            space: {}
            for space in PacketNumberSpace
        }
    )
    pto_count: int = 0
    def post_init(self) -> None:
        self.ack_receiver.min_ack_delay_ms = (
            self.negotiation.local_min_ack_delay_ms
        )
        self.ack_tracker = AckTracker(self.ack_receiver)
    def build_ack_frequency_packet(
        self,
        *,
        ack_eliciting_threshold: int,
        requested_max_ack_delay_ms: float,
        reordering_threshold: int,
    ) -> QuicPacket:
        self.negotiation.validate_send(
            PacketNumberSpace.APPLICATION
        )
        peer_min_delay = self.negotiation.peer_min_ack_delay_ms
        if peer_min_delay is None:
            raise ProtocolViolation(
                "Peer min_ack_delay is unavailable"
            )
        frame = self.ack_sender.create_frame(
            ack_eliciting_threshold=ack_eliciting_threshold,
            requested_max_ack_delay_ms=(
                requested_max_ack_delay_ms
            ),
            reordering_threshold=reordering_threshold,
            peer_min_ack_delay_ms=peer_min_delay,
        )
        packet = self._build_application_packet((frame,))
        self.ack_sender.record_sent(
            packet_number=packet.packet_number,
            frame=frame,
        )
        return packet
    def build_immediate_ack_packet(self) -> QuicPacket:
        self.negotiation.validate_send(
            PacketNumberSpace.APPLICATION
        )
        return self._build_application_packet(
            (ImmediateAckFrame(),)
        )
    def build_pto_probe(
        self,
        *,
        crypto_frame: CryptoFrame | None = None,
    ) -> QuicPacket:
        frames: list[QuicFrame] = []
        if crypto_frame is not None:
            frames.append(crypto_frame)
        else:
            frames.append(PingFrame())
        if self.negotiation.negotiated:
            frames.append(ImmediateAckFrame())
        packet = self._build_application_packet(tuple(frames))
        packet.is_probe = True
        return packet
    def receive_packet(
        self,
        packet: QuicPacket,
        *,
        receive_time_ms: float,
    ) -> AckDecision:
        return self.ack_tracker.on_packet_received(
            packet,
            receive_time_ms=receive_time_ms,
            smoothed_rtt_ms=self.rtt.smoothed_rtt_ms,
        )
    def build_ack_packet(
        self,
        *,
        number_space: PacketNumberSpace,
        now_ms: float,
    ) -> QuicPacket | None:
        ack = self.ack_tracker.generate_ack(
            number_space=number_space,
            now_ms=now_ms,
        )
        if ack is None:
            return None
        packet = QuicPacket(
            sender=self.role,
            number_space=number_space,
            packet_number=self.packet_numbers.allocate(
                number_space
            ),
            frames=(ack,),
        )
        self.sent_packets[number_space][
            packet.packet_number
        ] = packet
        return packet
    def record_sent(
        self,
        packet: QuicPacket,
        *,
        sent_time_ms: float,
    ) -> None:
        packet.sent_time_ms = sent_time_ms
        packet.state = PacketState.OUTSTANDING
        self.sent_packets[packet.number_space][
            packet.packet_number
        ] = packet
    def process_ack(
        self,
        *,
        number_space: PacketNumberSpace,
        ack: AckFrame,
        receive_time_ms: float,
    ) -> tuple[int, ...]:
        acknowledged: list[int] = []
        largest_rtt_packet: QuicPacket | None = None
        for packet in self.sent_packets[number_space].values():
            if (
                packet.state is PacketState.OUTSTANDING
                and ack.acknowledges(packet.packet_number)
            ):
                packet.state = PacketState.ACKNOWLEDGED
                acknowledged.append(packet.packet_number)
                if (
                    largest_rtt_packet is None
                    or packet.packet_number
                    > largest_rtt_packet.packet_number
                ):
                    largest_rtt_packet = packet
                self.ack_sender.acknowledge_packet(
                    packet.packet_number
                )
        if (
            largest_rtt_packet is not None
            and largest_rtt_packet.ack_eliciting
            and largest_rtt_packet.sent_time_ms is not None
        ):
            self.rtt.update(
                sent_time_ms=largest_rtt_packet.sent_time_ms,
                ack_receive_time_ms=receive_time_ms,
                ack_delay_ms=ack.ack_delay_ms,
                number_space=number_space,
                peer_max_ack_delay_ms=(
                    self.ack_sender.peer_max_ack_delay_ms
                ),
            )
            self.pto_count = 0
        return tuple(sorted(acknowledged))
    def mark_packet_lost(
        self,
        *,
        number_space: PacketNumberSpace,
        packet_number: int,
    ) -> AckFrequencyFrame | None:
        packet = self.sent_packets[number_space].get(
            packet_number
        )
        if packet is None:
            return None
        packet.state = PacketState.LOST
        lost_request = self.ack_sender.mark_packet_lost(
            packet_number
        )
        if lost_request is None:
            return None
        newer_request_exists = any(
            item.sequence_number
            > lost_request.sequence_number
            for item in self.ack_sender.in_flight.values()
        )
        if newer_request_exists:
            return None
        peer_min_delay = self.negotiation.peer_min_ack_delay_ms
        if peer_min_delay is None:
            return None
        return self.ack_sender.create_frame(
            ack_eliciting_threshold=(
                self.ack_sender.last_requested_threshold
            ),
            requested_max_ack_delay_ms=(
                lost_request.requested_max_ack_delay_ms
            ),
            reordering_threshold=(
                self.ack_sender
                .last_requested_reordering_threshold
            ),
            peer_min_ack_delay_ms=peer_min_delay,
        )
    def pto_duration_ms(
        self,
        *,
        number_space: PacketNumberSpace,
    ) -> float:
        in_flight = sum(
            1
            for packet in self.sent_packets[number_space].values()
            if (
                packet.state is PacketState.OUTSTANDING
                and packet.ack_eliciting
            )
        )
        return self.rtt.pto_duration_ms(
            number_space=number_space,
            pto_count=self.pto_count,
            ack_frequency=self.ack_sender,
            ack_eliciting_packets_in_flight=in_flight,
        )
    def _build_application_packet(
        self,
        frames: tuple[QuicFrame, ...],
    ) -> QuicPacket:
        packet = QuicPacket(
            sender=self.role,
            number_space=PacketNumberSpace.APPLICATION,
            packet_number=self.packet_numbers.allocate(
                PacketNumberSpace.APPLICATION
            ),
            frames=frames,
        )
        self.sent_packets[PacketNumberSpace.APPLICATION][
            packet.packet_number
        ] = packet
        return packet
# ============================================================
# Deterministic demonstration
# ============================================================
def demonstrate_ack_frequency() -> None:
    sender = QuicEndpoint(
        role=EndpointRole.SERVER,
        negotiation=AckFrequencyNegotiation(
            local_min_ack_delay_ms=1.0,
            peer_min_ack_delay_ms=1.0,
            local_support=True,
            peer_support=True,
            handshake_confirmed=True,
        ),
    )
    receiver = QuicEndpoint(
        role=EndpointRole.CLIENT,
        negotiation=AckFrequencyNegotiation(
            local_min_ack_delay_ms=1.0,
            peer_min_ack_delay_ms=1.0,
            local_support=True,
            peer_support=True,
            handshake_confirmed=True,
        ),
    )
    control_packet = sender.build_ack_frequency_packet(
        ack_eliciting_threshold=3,
        requested_max_ack_delay_ms=20.0,
        reordering_threshold=3,
    )
    sender.record_sent(
        control_packet,
        sent_time_ms=0.0,
    )
    decision = receiver.receive_packet(
        control_packet,
        receive_time_ms=10.0,
    )
    print("ACK_FREQUENCY applied")
    print(f"  Initial ACK decision : {decision.trigger.name}")
    print(
        "  Packet threshold     : "
        f"{receiver.ack_receiver.ack_eliciting_threshold}"
    )
    print(
        "  Max ACK delay        : "
        f"{receiver.ack_receiver.max_ack_delay_ms:.1f} ms"
    )
    print(
        "  Reordering threshold : "
        f"{receiver.ack_receiver.reordering_threshold}"
    )
    for packet_number in range(1, 5):
        packet = QuicPacket(
            sender=EndpointRole.SERVER,
            number_space=PacketNumberSpace.APPLICATION,
            packet_number=packet_number,
            frames=(
                CryptoFrame(
                    offset=(packet_number - 1) * 100,
                    data_length=100,
                ),
            ),
        )
        decision = receiver.receive_packet(
            packet,
            receive_time_ms=10.0 + packet_number,
        )
        print(
            f"  Receive packet {packet_number}: "
            f"ack={decision.should_ack}, "
            f"trigger={decision.trigger.name}"
        )
        if decision.should_ack:
            ack_packet = receiver.build_ack_packet(
                number_space=PacketNumberSpace.APPLICATION,
                now_ms=10.0 + packet_number,
            )
            assert ack_packet is not None
            ack_frame = next(
                frame
                for frame in ack_packet.frames
                if isinstance(frame, AckFrame)
            )
            print(
                "  ACK ranges           : "
                f"{[
                    (item.smallest, item.largest)
                    for item in ack_frame.ranges
                ]}"
            )
def demonstrate_immediate_ack() -> None:
    endpoint = QuicEndpoint(
        role=EndpointRole.CLIENT,
        negotiation=AckFrequencyNegotiation(
            local_min_ack_delay_ms=1.0,
            peer_min_ack_delay_ms=1.0,
            local_support=True,
            peer_support=True,
            handshake_confirmed=True,
        ),
    )
    peer = QuicEndpoint(
        role=EndpointRole.SERVER,
        negotiation=AckFrequencyNegotiation(
            local_min_ack_delay_ms=1.0,
            peer_min_ack_delay_ms=1.0,
            local_support=True,
            peer_support=True,
            handshake_confirmed=True,
        ),
    )
    packet = peer.build_immediate_ack_packet()
    decision = endpoint.receive_packet(
        packet,
        receive_time_ms=50.0,
    )
    print("\nIMMEDIATE_ACK")
    print(f"  Send ACK : {decision.should_ack}")
    print(f"  Trigger  : {decision.trigger.name}")
# ============================================================
# Self-tests
# ============================================================
def run_self_tests() -> None:
    frame = AckFrequencyFrame(
        sequence_number=7,
        ack_eliciting_threshold=3,
        requested_max_ack_delay_us=20_000,
        reordering_threshold=3,
    )
    receiver = AckFrequencyReceiverState(
        min_ack_delay_ms=1.0,
    )
    assert receiver.apply(frame)
    assert receiver.ack_eliciting_threshold == 3
    assert receiver.max_ack_delay_ms == 20.0
    assert receiver.reordering_threshold == 3
    assert not receiver.apply(frame)
    older = AckFrequencyFrame(
        sequence_number=6,
        ack_eliciting_threshold=0,
        requested_max_ack_delay_us=1_000,
        reordering_threshold=0,
    )
    assert not receiver.apply(older)
    assert receiver.ack_eliciting_threshold == 3
    immediate = ImmediateAckFrame()
    assert immediate.encoded_size == quic_varint_length(
        IMMEDIATE_ACK_FRAME_TYPE
    )
    packet = QuicPacket(
        sender=EndpointRole.SERVER,
        number_space=PacketNumberSpace.APPLICATION,
        packet_number=1,
        frames=(frame,),
    )
    assert packet.ack_eliciting
    ack_packet = QuicPacket(
        sender=EndpointRole.CLIENT,
        number_space=PacketNumberSpace.APPLICATION,
        packet_number=2,
        frames=(
            AckFrame(
                ranges=(AckRange(0, 1),),
            ),
        ),
    )
    assert not ack_packet.ack_eliciting
    print("Self-tests passed.")
def main() -> None:
    run_self_tests()
    demonstrate_ack_frequency()
    demonstrate_immediate_ack()
if name == "main":
    main()

Implemented behavior
`ACK_FREQUENCY` is ack-eliciting and congestion-controlled because it is treated as an ordinary ack-eliciting frame.
Sequence numbers must increase, and duplicate or obsolete frames are ignored.
An ACK is scheduled when the number of unacknowledged ack-eliciting packets becomes greater than the requested threshold, or when the requested maximum ACK delay expires. A threshold of `0` therefore acknowledges every ack-eliciting packet immediately. [\[ietf.org\]](https://www.ietf.org/archive/id/draft-ietf-quic-ack-frequency-14.html)
`Requested Max Ack Delay` is represented in microseconds on the frame and converted to milliseconds internally. Values below the negotiated `min_ack_delay` or at least (2^{14}) milliseconds raise `ProtocolViolation`. [\[ietf.org\]](https://www.ietf.org/archive/id/draft-ietf-quic-ack-frequency-14.html)
A reordering threshold of `0` disables immediate ACK generation for packet reordering. Nonzero values use the draft’s missing-packet window tests.
`IMMEDIATE_ACK` forces an ACK and can be added to PTO probes.
`ACK_FREQUENCY` and `IMMEDIATE_ACK` are restricted to Application Data packets after negotiation and handshake confirmation. The draft says they cannot be sent in 0-RTT. [\[ietf.org\]](https://www.ietf.org/archive/id/draft-ietf-quic-ack-frequency-14.html)
PTO calculation uses the greatest current or in-flight requested maximum ACK delay until the corresponding control packet is acknowledged. [\[ietf.org\]](https://www.ietf.org/archive/id/draft-ietf-quic-ack-frequency-14.html)
A replacement `ACK_FREQUENCY` frame is generated after loss only when no newer request is already in flight.
The model generates an immediate ACK on a transition from a non-CE packet to a CE-marked packet when the requested packet threshold is greater than one. [\[ietf.org\]](https://www.ietf.org/archive/id/draft-ietf-quic-ack-frequency-14.html)
The key structural change is that ACK policy is now split into two directional states:

ACK_FREQUENCY sent to peer
    -> AckFrequencySenderState
    -> expected peer behavior
    -> PTO calculation
ACK_FREQUENCY received from peer
    -> AckFrequencyReceiverState
    -> local ACK generation
    -> threshold, timer, reordering, and CE triggers

That prevents a common modeling error where the acknowledgment behavior requested from the peer is accidentally applied to the endpoint’s own outgoing ACKs.
````
---

<img width="824" height="548" alt="Ransomware_Encryption_Regime_Awareness_pic_" src="https://github.com/user-attachments/assets/e0467619-2e21-467d-bb48-b1ad055500bd" />
