---
number: 5
title: "Cryptographic Discovery"
slug: cryptographic-discovery
v4: unchanged
---
**Common misconceptions:** Cryptographic discovery is sometimes equated with conventional vulnerability scanning. There is overlap: discovery may identify deprecated algorithms, expired certificates, weak protocol configurations, or insecure key lengths, some of which are legitimately treated as vulnerabilities. But discovery is broader. Its purpose is to identify what cryptographic algorithms, protocols, key lengths, and certificate configurations exist across an environment. A system may have no identified Common Vulnerabilities and Exposures (CVEs) or conventional configuration findings while still relying on quantum-vulnerable cryptography. [@nccoe-faq; @asd-vendor-questions]

Discovery is also sometimes treated as a one-time exercise. In practice, it is a foundational and iterative capability. A single discovery exercise becomes stale as applications, certificates, libraries, services, and vendor products change.

**What it is:** The systematic identification and inventory of cryptographic assets across an organisation’s technology estate. Discovery spans multiple methods, including certificate scanning, network observation, source code analysis, binary analysis, configuration inspection, cloud configuration analysis, and runtime discovery. No single method is likely to produce a complete inventory. The output is typically a CBOM or equivalent inventory artefact.

**Why it matters:** Discovery is foundational to PQC migration. Organisations that skip it lack the visibility needed to plan or execute migration effectively. Discovery informs migration planning and continues as systems, dependencies, and cryptographic configurations change.
