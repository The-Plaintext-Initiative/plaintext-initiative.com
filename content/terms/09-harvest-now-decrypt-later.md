---
number: 9
title: "Harvest Now, Decrypt Later (HNDL)"
slug: harvest-now-decrypt-later
v4: updated
---
**Common misconceptions:** Two opposite things, both wrong.

It is not a theoretical future risk. HNDL is a recognised risk in which an adversary collects encrypted data today and retains it for possible decryption once a CRQC becomes available. {+Government authorities across many jurisdictions have called for planning now for the transition to post-quantum cryptography. They include Australia’s ASD, Canada’s CCCS, New Zealand’s GCSB and NCSC, the UK’s NCSC, the United States’ NIST, NSA and CISA, the EU Member States through the NIS Cooperation Group, Singapore’s CSA and MAS, and Japan’s National Cyber Command Office.+} Dismissing HNDL as hypothetical is inconsistent with current government guidance. [@asd-planning; @cccs-roadmap; @nsa-cisa-nist-2023; @nist-ir-8547; @eu-roadmap; @csa-sg; @japan-nco]

But it is also not a blanket threat that means all data has already been captured and every organisation should start an urgent countdown. Intercepting data at scale is operationally expensive. It requires sustained access to network traffic, significant storage infrastructure, and a targeting rationale. Adversaries are selective, not indiscriminate. That said, “selective” covers a wider set of targets than most organisations initially assume. If an organisation handles financial infrastructure, healthcare records, government communications, defence supply chain data, energy systems, or intellectual property with a multi-year commercial lifespan, it may be within the targeting rationale.

Also not synonymous with Q-Day (see Appendix). HNDL is the adversary behaviour. Q-Day is the timeline question.

**What it is:** A targeted adversary strategy in which encrypted data is captured and stored now for future decryption using quantum computing capabilities. The risk is real, but exposure varies. It depends on the data’s sensitivity and confidentiality lifetime, the time needed to migrate, and when a CRQC might emerge. An adversary’s ability and incentive to collect the ciphertext also matter. If the required confidentiality lifetime of the data, plus the time needed to migrate the systems protecting it, exceeds the estimated timeline for the emergence of a CRQC, the organisation is already within the risk window.

**Why it matters:** Getting HNDL wrong in either direction is costly. Dismissing it entirely means ignoring a recognised risk to long-lived sensitive data. Treating it as a universal emergency leads to mispriced risk and panic-driven procurement. The correct response is a rigorous assessment of data sensitivity, confidentiality lifetime, and threat profile, followed by proportionate action. But “proportionate” does not mean “deferred.” For organisations handling regulated, sensitive, or long-lived data, the assessment will typically conclude that action is required now, not later.
