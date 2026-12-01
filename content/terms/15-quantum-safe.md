---
number: 15
title: "Quantum-Safe"
slug: quantum-safe
v4: unchanged
---
**Common misconceptions:** “Quantum-safe” is sometimes treated as a permanent state or absolute guarantee. No cryptographic algorithm is provably safe against all future attacks, quantum or otherwise. “Quantum-safe” is a current assessment based on the best available cryptanalysis, not an assurance that will hold indefinitely. Algorithms standardised today could face new attacks tomorrow. SIKE, a NIST alternate candidate, was broken by a classical attack in 2022; HAWK, a candidate in NIST’s additional digital signatures process, was substantially weakened by an AI-assisted attack and withdrawn in July 2026. Both cases occurred before standardisation, and the HAWK result suggests AI may accelerate future cryptanalysis.

RFC 9794 treats “post-quantum,” “quantum-resistant,” and “quantum-safe” as commonly used alternative terms rather than establishing a universal hierarchy between them. No universal distinction should be assumed unless the context defines one. [@rfc9794]

**What it is:** A contextual descriptor for cryptographic algorithms that are currently believed to resist attacks from both classical and quantum computers, based on mathematical problems for which no efficient quantum algorithm is known (lattice problems, hash functions, error-correcting codes). Where the term is used, the claim should identify what it applies to (an algorithm, implementation, protocol, product, or system) and the evidence supporting the assessment.

The correct posture is to maintain approved alternatives and the ability to transition if cryptanalysis advances, rather than treating any single algorithm as permanently secure.

**Why it matters:** Treating “quantum-safe” as a permanent label creates complacency. Organisations that deploy a single PQC algorithm and declare the problem solved are one cryptanalytic breakthrough away from starting over.
