---
number: 14
title: "Quantum-Ready"
slug: quantum-ready
v4: updated
---
**Common misconceptions:** “Quantum-ready” is sometimes presented as a certification, conformance state, or measurable assurance level. It is none of these. The term does not, by itself, identify what has been inventoried, implemented, tested, validated, or deployed.

However, it is not accurate to say the term appears only in marketing. Government agencies including CISA and NIST use “quantum readiness” to describe planning and preparation activities for PQC migration{+, and Singapore’s CSA publishes a Quantum Readiness Index as a self-assessment tool+}. The term is not inherently meaningless; it becomes problematic when used as an unqualified claim without supporting evidence. [@nccoe-faq; @nist-what-is-pqc; @csa-sg]

**What it is:** A scoped state of preparation for PQC migration. The term is meaningful only when accompanied by specific, verifiable capability statements: what has been inventoried, what has been implemented, what has been tested, and what completion criteria have been defined.

Credible examples: “ML-KEM-768 used for key establishment in production TLS 1.3 endpoints,” “Cryptographic Bill of Materials generated across three environments,” “Hybrid TLS 1.3 with X25519MLKEM768 deployed in production.” These can be audited. An unqualified “quantum-ready” claim cannot.

{+Auditable is not the same as compliant everywhere. ML-KEM-768 is a post-quantum algorithm, but Australia’s ISM will not approve it beyond 2030, and NSA’s CNSA 2.0 specifies ML-KEM-1024 for US national security systems. [@asd-ism-crypto; @cnsa2-faq] A credible readiness claim also names the policy it was assessed against.+}

**Why it matters:** Reporting “we are quantum-ready” without supporting evidence communicates nothing actionable. {+**Editorial position:** retire the unqualified use of “quantum-ready” as a conformance claim. Readiness language remains legitimate when it describes scoped, evidence-backed preparation.+}
