---
number: 13
title: "Public Key Infrastructure (PKI)"
slug: public-key-infrastructure
v4: unchanged
---
**Common misconceptions:** PKI is sometimes defined narrowly as certificate issuance and revocation. In practice, PKI encompasses trust models, policy, registration and identity processes, certificate authorities, certificate lifecycle, validation and status mechanisms, repositories, and supporting operational infrastructure. [@rfc5280; @rfc3647]

PKI migration to post-quantum algorithms is necessary but does not by itself constitute a complete PQC migration. Depending on the implementation, PKI may support certificate-based VPN authentication, SSH certificates, code signing, device identity, and other use cases, but the broader cryptographic estate (key exchange, signing, encryption at rest, identity tokens) requires separate discovery and remediation. (See also: PQC Migration.)

The term “post-quantum certificate” also requires clarification. It could refer to a certificate containing a post-quantum subject public key, a certificate signed by a post-quantum CA, or both.

**What it is:** The infrastructure for managing digital identities and trust relationships through cryptographic certificates. PKI includes policies, roles, processes, certificate authorities, registration functions, trust anchors, repositories, status services, revocation mechanisms, and relying parties. In the PQC context, PKI migration means transitioning certificate authorities, certificate chains, and certificate validation logic to support post-quantum algorithms (e.g., ML-DSA for signatures).

**Why it matters:** PKI migration is an essential part of PQC transition, but it addresses one set of cryptographic dependencies among many. Organisations that treat PKI migration as the whole job will leave other cryptographic surfaces unaddressed.
