---
number: 11
title: "Hybrid Cryptography"
slug: hybrid-cryptography
v4: updated
---
**Common misconceptions:** In the PQC context, “hybrid” has a specific technical meaning that is routinely confused with hybrid cloud, hybrid deployment, or hybrid work. It may also be confused with “composite” cryptography. The PKI Consortium’s PQC Maturity Model (PQCMM) distinguishes hybrid (classical + quantum-safe combined) from composite (algorithm-fused) modes. [@pkic-pqcmm]

Combining a classical and post-quantum algorithm does not automatically guarantee the intended security property. Whether a hybrid construction achieves its security goal depends on the combiner, protocol binding, implementation, negotiation, authentication, and security analysis. RFC 10024, for example, specifically notes that its security reasoning depends on the TLS 1.3 transcript and should not be automatically assumed valid for another protocol. [@rfc9794; @rfc10024]

**What it is:** A cryptographic construction in which a traditional (classical) algorithm and a post-quantum algorithm are combined within a defined scheme. RFC 9794 provides the clearest terminology, defining post-quantum/traditional (PQ/T) hybrid schemes. [@rfc9794] A common example in practice is X25519MLKEM768 in TLS 1.3, now standardised in RFC 10024. [@rfc10024] {+ETSI TS 103 744 specifies quantum-safe hybrid key establishment outside any single protocol. [@etsi-ts103744]+}

{+Hybrid deployment is a widely adopted transition strategy, but national authorities take different positions on it:+}

::: new
| Authority | Position on PQ/T hybrid schemes |
| --- | --- |
| France (ANSSI) | Strongly insists on hybridisation wherever post-quantum algorithms are deployed, in the short and medium term. [@anssi-pqc] |
| Germany (BSI) | Recommends hybrid key establishment, combining ML-KEM with a classical mechanism. [@bsi-tr02102] |
| European Union (NIS Cooperation Group) | Advises using standardised and tested hybrid solutions whenever feasible and suitable. [@eu-roadmap] |
| United Kingdom (NCSC) | If a hybrid is chosen, use it as an interim measure within a framework that allows straightforward migration to PQC-only. [@ncsc-next-steps] |
| United States (NSA, CNSA 2.0) | Specifies ML-KEM-1024 and ML-DSA-87 for national security systems and does not require hybrid. [@cnsa2-faq] |
| Australia (ASD) | Does not recommend hybrid schemes, but does not prohibit them; if used, at least one component should be an ASD-approved algorithm. [@asd-ism-crypto] |
:::

{+Readers should check the authority that applies to them. A design that follows one authority’s recommendation may conflict with another’s.+}

**Why it matters:** Hybrid cryptography is how many organisations will begin their transition: running both classical and PQC simultaneously until confidence in the PQC algorithms is sufficient. Misunderstanding the term leads to confusion in architecture reviews and procurement specifications. Conflating hybrid with composite, or assuming security is automatic, can lead to flawed implementations.
