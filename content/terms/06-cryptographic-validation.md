---
number: 6
title: "Cryptographic Validation"
slug: cryptographic-validation
v4: rewritten
---
**Common misconceptions:** Labels such as “NIST-aligned” or “FIPS-aligned” are frequently used in marketing and procurement as though they establish a validation status. They do not, and the same is true of “aligned” or “ready” claims made against any other scheme. Similarly, “FIPS mode” is used by vendors to describe settings that select a FIPS-approved algorithm, but operating in “FIPS mode” does not establish that the product has undergone FIPS 140-3 validation.

A second misconception is that validation means the same thing everywhere. FIPS 140-3 validation through the Cryptographic Module Validation Program (CMVP) is a joint programme of NIST and the Canadian Centre for Cyber Security, and it is widely required in North America. [@cmvp; @cccs-roadmap] Other jurisdictions rely on other schemes and may rank them differently. Australia’s Information Security Manual prefers Common Criteria evaluation against an ASD-endorsed Protection Profile, with FIPS 140-3 validation through CMVP second, and Australia certifies Common Criteria evaluations through its Australian Information Security Evaluation Program (AISEP). [@asd-ism-crypto; @asd-evaluated-products] The European Union’s certification scheme, EUCC, is based on Common Criteria (ISO/IEC 15408). [@eucc] France’s ANSSI issues French security visas for products and has set out its schedule for visas covering products that implement hybrid post-quantum cryptography. [@anssi-pqc]

There are at least five distinct assurance claims that are routinely conflated. Each exists, in some form, in more than one scheme:

| Claim | What it establishes | Examples |
| --- | --- | --- |
| (a) Algorithm specified | The algorithm is defined in a recognised standard. | FIPS 203, 204 or 205; national standards such as Korea’s KpqC selections |
| (b) Implementation tested | A specific implementation of the algorithm has passed algorithm testing. | NIST CAVP algorithm certificate |
| (c) Module or product certified | A defined cryptographic module or product has been validated or certified against a scheme. | FIPS 140-3 through CMVP; Common Criteria against a Protection Profile (for example through AISEP or EUCC) |
| (d) Certified component incorporated | A product contains a validated or certified module. | A product built on a CMVP-validated module |
| (e) Operating within the certified scope | The product runs in the validated configuration, approved mode or evaluated scope. | The module’s security policy; the product’s Security Target |

Each level provides a different degree of assurance. Implementing an approved algorithm or obtaining an algorithm certificate does not make an entire product or implementation validated or certified. [@cavp; @cmvp]

Certification documents also vary in what they reveal. A Security Target may not state which cryptography protects each function of a product, such as the trust root used to verify firmware updates. That detail can decide whether a product remains acceptable after a jurisdiction stops approving a quantum-vulnerable algorithm (see Trust Now, Forge Later).

**What it is:** A validation claim is clearest when it names the scheme and the level of assurance, and points to the evidence: the standard that specifies the algorithm, the algorithm test certificate, and the module or product certificate. A precise vendor statement should identify the scheme, the certificate number, the module or product version, the operational environment, the approved mode or evaluated configuration, and the cryptographic services provided within that scope.

No single scheme is the global default. The scheme that matters is the one required by the laws, regulations, contracts or procurement rules that apply to the buyer.

**Why it matters:** Procurement and compliance requirements may distinguish among claimed algorithm alignment, tested algorithm implementations, and validated or certified modules and products. These assurance levels should not be represented as equivalent. Accepting vague “aligned” claims when a compliance framework requires a certified product creates audit findings. A product certified under one scheme may also fail to satisfy a buyer whose regulator expects another.
