---
number: 16
title: "Side-Channel Attacks"
slug: side-channel-attacks
v4: unchanged
---
**Common misconceptions:** Side-channel attacks are often assumed to be a hardware-only problem requiring physical access to a device and specialised laboratory equipment. This is one category, but in practice, timing-based side-channels are a significant concern for PQC implementations and can be exploited remotely, over a network, against cloud-hosted APIs.

However, the relative importance of different side-channel types depends on the algorithm, implementation, platform, and threat model. Timing and cache leakage may dominate in remote or shared-compute environments, while power analysis, electromagnetic analysis, and fault injection may be more important for smart cards, embedded devices, HSMs, and other physical implementations. [@asd-ism-crypto; @nist-pqc-eval]

**What it is:** Any attack that extracts secret information by observing the physical behaviour of a cryptographic implementation rather than breaking the underlying mathematics. The main categories are timing (how long operations take), power analysis (how much energy the processor draws), electromagnetic emissions, and cache behaviour (which memory locations are accessed). In the PQC context, PQC algorithms involve operations (polynomial multiplication, rejection sampling, hash computations) where naive implementations can leak timing information correlated with secret keys.

Constant-time implementation (writing code so that the execution path and memory access patterns are identical regardless of secret values) is an important mitigation for timing leakage, but it is not a complete side-channel defence. It does not by itself address power leakage, fault attacks, memory-safety defects, or all microarchitectural behaviour. Assurance should consider threat modelling, implementation controls, testing, and evaluation across relevant channels.

**Why it matters:** A PQC algorithm can have no known mathematical weakness and still leak keys through its implementation. When evaluating a vendor’s PQC offering, the relevant question is not only “which algorithm do you support?” but also what evidence supports the implementation’s resistance to relevant side-channel and fault attacks, including constant-time design, platform-specific testing, independent review, and maintenance practices.
