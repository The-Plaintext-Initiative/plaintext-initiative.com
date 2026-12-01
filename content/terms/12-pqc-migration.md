---
number: 12
title: "PQC Migration"
slug: pqc-migration
v4: updated
---
**Common misconceptions:** PQC migration is sometimes treated as a straightforward IT upgrade: update the certificates, patch the libraries, move on. In practice, migration spans a much larger part of an organisation’s technology estate and operational processes than any single-component upgrade.

Transitioning one cryptographic surface (for example, PKI certificates, or TLS configurations) does not constitute a complete migration. An organisation’s cryptographic estate typically includes TLS, VPN tunnels, SSH keys, JWT signing, cloud KMS configurations, source code cryptographic calls, email encryption, database encryption, identity protocols, HSMs, smart cards, firmware, network appliances, and embedded systems. Each surface may involve different algorithms, different dependencies, and different migration timelines. [@ncsc-timelines]

{+A further misconception is that there is one migration deadline. Authorities set different milestones, and some also restrict parameter sets on their own schedule. A reader working from one jurisdiction’s guidance alone can get both the timeline and the algorithm choices wrong for another.+}

**What it is:** The end-to-end process of identifying, planning, testing, implementing, and verifying the replacement or adaptation of quantum-vulnerable cryptography across an organisation’s technology estate. Migration includes discovery and inventory, risk-based prioritisation, architecture and protocol changes, implementation and testing, supplier and vendor engagement, policy updates, and ongoing monitoring.

Migration is not a single event. It is an ongoing programme that continues as new systems are deployed, new algorithms are standardised, and cryptanalytic understanding evolves.

{+Selected published milestones (scope differs: some apply to government systems only, and some are proposals):+}

::: new
| Authority | Scope | Milestones |
| --- | --- | --- |
| Australia (ASD, ISM) | Systems following the ISM | RSA, DH, ECDH and ECDSA not approved beyond 2030. ML-KEM-768 and ML-DSA-65 not approved beyond 2030; ML-KEM-1024 and ML-DSA-87 preferred. ML-KEM-512 and ML-DSA-44 not approved. [@asd-ism-crypto] |
| United States (NIST IR 8547) | NIST-approved algorithms | Quantum-vulnerable public-key algorithms deprecated after 2030 and disallowed after 2035. [@nist-ir-8547] |
| Canada (CCCS, ITSM.40.001) | Government of Canada non-classified systems | Departmental plans by April 2026; high-priority systems by end of 2031; remaining systems by end of 2035. [@cccs-roadmap] |
| United Kingdom (NCSC) | Organisations generally | Discovery and initial plan by 2028; highest-priority migration by 2031; complete migration by 2035. [@ncsc-timelines] |
| European Union (NIS Cooperation Group) | Member States | First steps by end of 2026; high-risk use cases by end of 2030; medium-risk use cases by end of 2035. [@eu-roadmap] |
| Singapore (MAS, consultation) | Financial institutions (proposed) | Migration plan by end of 2027; critical systems by end of 2030; all remaining systems by end of 2034. [@mas-cp] |
| Japan (National Cyber Command Office) | Government agencies | Transition by 2035. [@japan-nco] |
:::

**Why it matters:** Treating migration as a single-component upgrade leads to underscoped projects, blown timelines, and the false assurance that the problem has been addressed when only one surface has been transitioned. The broader cryptographic estate requires separate discovery, assessment, and remediation for each surface.
