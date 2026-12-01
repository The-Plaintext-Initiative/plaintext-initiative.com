---
number: 3
title: "Cryptographic Bill of Materials (CBOM)"
slug: cryptographic-bill-of-materials
v4: updated
---
**Common misconceptions:** A CBOM is sometimes described as a Software Bill of Materials (SBOM) with extra fields. While the CBOM borrows SBOM concepts and can use CycloneDX as a serialisation format, the scope is different. An SBOM inventories software components. A CBOM inventories cryptographic assets: algorithms, key lengths, certificate chains, protocol versions, and their deployment locations across an environment. The two are not synonymous, but they can coexist, be linked, or be represented within the same CycloneDX ecosystem. [@ecma-424]

A CBOM is also sometimes confused with a cryptographic inventory. A cryptographic inventory is the broader operational record of cryptography across an organisation. A CBOM is one structured, machine-readable representation of cryptographic assets and their relationships within a defined scope. An organisation may maintain an inventory in a repository and generate multiple CBOMs for different applications, systems, or environments.

{+Finally, a CBOM is sometimes expected to state whether a system is “quantum-safe” or compliant. It should not. A CBOM records facts; verdicts are derived from those facts by a policy, at the time of evaluation.+}

**What it is:** A structured, machine-readable representation of identified cryptographic assets in an environment, including what algorithms are in use, where they are deployed, what key lengths are configured, which protocols are active, and what dependencies exist between cryptographic components. A CBOM should contain metadata about cryptographic assets, not secret keys, private key values, passwords, or other sensitive key material.

{+**Facts, not verdicts.** The PKI Consortium’s CBOM Profiles Working Group separates the facts a CBOM records (protocols, algorithms, key sizes, certificate signature algorithms) from judgements derived from them, such as security-strength classification, vulnerability status, post-quantum posture, or compliance with a regulation or policy. Judgements are produced by an external, versioned policy when the CBOM is evaluated. The same CBOM therefore stays valid for a given release of a product or service, and can be re-evaluated as policies, regulations and cryptanalysis change. [@pkic-policy-eval]+}

{+**CBOM profiles.** A CBOM profile is a constrained, use-case-specific specification. It defines what a CBOM must contain, how its fields are interpreted, and which validation rules apply. The working group is developing a format-independent methodology for profiles that map onto CycloneDX and SPDX, with draft application-domain documents for operational technology, telecommunications, SaaS and cloud, financial services, HSMs and key management, healthcare, and automotive. These are working drafts published for comment. [@pkic-cbom]+}

**Why it matters:** PQC migration depends on sufficiently complete and current visibility of the cryptographic estate and its dependencies. A CBOM is one structured way to represent that inventory; it is not the only valid approach. Without adequate cryptographic visibility, organisations discover mid-migration that they have dependencies they did not know about, in systems they did not scope, using algorithms they assumed had been retired years ago.

{+Keeping verdicts out of the CBOM also keeps it usable across jurisdictions. An Australian, a European and a US policy can each be run against the same CBOM and reach different, correct conclusions. Regulators increasingly ask for this kind of inventory: the EU’s coordinated roadmap recommends a standardised format such as CBOM, and the Monetary Authority of Singapore’s consultation expects financial institutions to maintain a cryptographic asset inventory. [@eu-roadmap; @mas-cp]+}
