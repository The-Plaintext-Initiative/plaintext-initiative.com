---
number: 2
title: "Crypto-Agility"
slug: crypto-agility
v4: unchanged
---
**Common misconceptions:** Crypto-agility is frequently presented as a product feature, usually meaning that a product supports multiple algorithm libraries. Support for multiple algorithms is library flexibility, not agility. An organisation cannot be agile if it does not know what cryptography it is running, where it is deployed, what depends on it, or what happens when it changes. No single product feature establishes enterprise-wide crypto-agility on its own. [@nist-cswp39]

The term is also used as an umbrella for the entire PQC migration challenge.

When a CISO says “we need crypto-agility,” they often mean “we need to deal with the quantum transition.” When a vendor says “we deliver crypto-agility,” they often mean they address one piece of it. The term has expanded to encompass the entire problem space while losing the precision buyers need. A library that swaps algorithms, a scanner that discovers certificates, and a platform that orchestrates the full migration lifecycle may all be described as “crypto-agile”, but they deliver fundamentally different capabilities.

Finally, treating crypto-agility as the market category name flattens the discipline. Discovery, implementation, governance, orchestration, and monitoring are distinct capabilities with distinct maturity requirements.

**What it is:** The technical and operational capability to replace or adapt cryptographic algorithms and make corresponding changes to dependent protocols, parameters, and implementations without unacceptable disruption or degradation of security. NIST describes it as the capabilities needed to replace or adapt cryptographic algorithms in protocols, applications, software, hardware, firmware, and infrastructure while preserving security and ongoing operations. [@nist-cswp39]

At the enterprise level, crypto-agility is an organisational property, not a product attribute. It requires visibility into deployed cryptography, its dependencies, and the policies governing change.

A useful test: if an organisation cannot answer “what cryptography are we running, where, and what depends on it?” then it does not yet have crypto-agility, regardless of which libraries it supports.

**Why it matters:** When crypto-agility is used as the category name, every vendor in the space claims it and buyers cannot evaluate scope. Defined as a capability within a governed cryptographic environment, it prompts a more concrete question: which parts of discovery, governance, migration, and monitoring does the product support, and which remain the organisation’s responsibility?
