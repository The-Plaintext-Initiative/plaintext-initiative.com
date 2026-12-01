---
number: 1
title: "Post-Quantum Cryptography (PQC)"
slug: post-quantum-cryptography
v4: updated
---
**Common misconceptions:** PQC is frequently confused with quantum cryptography, quantum encryption, or quantum key distribution (QKD). PQC does not require quantum hardware, quantum networks, or photons travelling through fibre. If someone says “we’re implementing quantum encryption,” they are almost certainly not talking about PQC. In practical terms, PQC does not require a quantum computer. It runs on the computers we use today to protect against attacks from future quantum computers.

PQC migration is a systemic change across an enterprise. Depending on the environment, it may require coordinated updates to applications, HSMs, smart cards, firmware, network appliances, certificate profiles, protocols, embedded devices, and hardware accelerators. These systems depend on one another to exchange keys, validate certificates, and verify signatures, so treating migration as a simple software update understates its scope. [@nccoe-faq; @nist-what-is-pqc]

**What it is:** PQC refers to algorithms that run on conventional computers and are designed to resist currently known attacks by both conventional and quantum computers. It primarily addresses quantum-vulnerable public-key cryptography used for key establishment and digital signatures, including RSA, Diffie–Hellman and elliptic-curve schemes. PQC includes lattice-based, hash-based and code-based approaches. It requires no quantum hardware, and it does not mean replacing every existing algorithm: appropriately sized symmetric encryption and secure hash functions remain useful.

{+Whether an algorithm is post-quantum does not depend on its standardisation or approval by any particular body. Organisations choose their cryptography, subject to the laws, regulations and contracts that apply to them.+}

{+Several standardisation efforts exist side by side. NIST has standardised ML-KEM, ML-DSA and SLH-DSA. [@fips203; @fips204; @fips205] Korea’s KpqC programme selected HAETAE, AIMer, SMAUG-T and NTRU+. [@kpqc] Germany’s BSI also recommends FrodoKEM for key establishment. [@bsi-tr02102] An algorithm can be post-quantum and still not be approved for a particular use in a particular jurisdiction: approved algorithms and parameter sets differ between authorities (see Cryptographic Validation and PQC Migration).+}

The most severe quantum impact concerns traditional public-key cryptography. Symmetric cryptography and hash functions are affected differently and are generally addressed through appropriate choices of security strength and key size.

**Why it matters:** Confusing PQC with quantum cryptography sends buyers toward QKD hardware deployments when what they need is a cryptographic migration. Different problems, different budgets, different timelines.
