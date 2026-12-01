---
number: 10
title: "Trust Now, Forge Later (TNFL)"
slug: trust-now-forge-later
v4: updated
---
**Common misconceptions:** This is not another name for Harvest Now, Decrypt Later. It does not mean an adversary can forge signatures today, or that every authentic signature created in the past becomes false. The concern is that systems deployed now may continue to trust quantum-vulnerable signing keys when a CRQC becomes available.

**What it is:** An adversary with a CRQC could forge signatures under vulnerable public-key schemes such as RSA and ECDSA. A counterfeit certificate, software update, firmware image or signed message could then appear genuine to a system that still trusts the affected key. The attacker does not need to collect and store encrypted traffic first; the exposure lies in the signing keys and trust relationships that remain in use.

**Why it matters:** For critical infrastructure, this may be more consequential than the loss of confidentiality. Signatures can decide which firmware a controller installs, which devices it trusts, and which commands or configuration changes it accepts. A forged signature could turn a trusted update path into a route for malicious code, with operational and potentially safety consequences. The planning question is how long signing keys, trust anchors and the equipment that verifies them will remain in service and whether they can be migrated before a CRQC exists. That work must start while those systems are still trustworthy.

{+Long-lived equipment makes this concrete. A hardware security module bought today may need replacing before the end of its service life if it verifies its own firmware with an RSA trust root that a jurisdiction stops approving. In Australia, RSA and ECDSA will not be approved beyond 2030. [@asd-ism-crypto] The EU’s coordinated roadmap recommends that products expected to remain in service beyond 2030 can be upgraded to PQC, with upgrade mechanisms that use post-quantum signatures. [@eu-roadmap] Buyers should ask which algorithm protects each product’s update path, not only which algorithms the product offers.+}
