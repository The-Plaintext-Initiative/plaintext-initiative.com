---
number: 7
title: "Cryptographically Relevant Quantum Computer (CRQC)"
slug: crqc
v4: updated
---
**Common misconceptions:** A CRQC is not just any quantum computer. The machines that exist today, and that generate headlines about qubit counts and quantum supremacy milestones, are not CRQCs. A quantum computer that solves an optimisation problem faster than a classical supercomputer is scientifically significant, but that result does not by itself demonstrate an ability to break cryptography. Treating every quantum computing milestone as evidence that a CRQC is imminent conflates engineering progress with cryptographic threat. No CRQC is publicly known to exist as of {+December 2026+}.

CRQC is also not a single universal machine threshold. Different cryptographic functions require different quantum resources to attack. A capability that threatens RSA-2048 key exchange may not yet affect other cryptographic constructions. Hash-based signature schemes, for example, are designed as post-quantum techniques and are not simply a later point on the same Shor-based progression as classical public-key mechanisms. [@fips203; @fips204; @fips205; @asd-ism-crypto]

Note: the term has two expansions in authoritative use. The NSA uses “cryptanalytically relevant quantum computer,” while the UK NCSC and other authorities use “cryptographically relevant quantum computer.” Both refer to the same capability threshold. [@ncsc-next-steps; @cnsa2-faq]

**What it is:** A quantum computer with sufficient logical qubits, error correction, and coherence time to execute Shor’s algorithm (or equivalent) against currently deployed public-key cryptographic systems in operationally meaningful time. “Operationally meaningful” is the key qualifier: a machine that could theoretically break a given algorithm but would take decades to do so is not yet a CRQC for practical purposes.

For risk assessment, CRQC relevance is most usefully expressed relative to the cryptographic task or deployed system being assessed: whether a quantum capability would be sufficient to compromise that target in operationally meaningful time.

**Why it matters:** Without a precise term for the threat, every conversation drifts into “when will quantum computers break encryption?” which is unanswerable and unproductive. CRQC anchors the discussion to a defined capability rather than a date. It separates legitimate quantum computing progress (which is real and accelerating) from the specific threat to cryptography (which requires capabilities that do not yet exist publicly). That distinction prevents both complacency and premature panic.
