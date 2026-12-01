---
number: 8
title: "Governance (Cryptographic)"
slug: governance
v4: updated
---
**Common misconceptions:** Cryptographic governance is sometimes treated as an extension of existing Governance, Risk, and Compliance (GRC) processes: adding a “quantum risk” row to the risk register or ticking a box in a GRC platform. In practice, it requires dedicated attention to cryptographic policy, lifecycle management, and continuous monitoring of cryptographic assets.

However, cryptographic governance need not exist as a separate silo above existing tools or functions. It is a cross-cutting organisational capability that can be integrated with existing security, risk, architecture, asset management, and change management structures. The key requirement is that cryptographic policy is explicitly defined, enforced, and monitored, not that a new organisational unit is created. [@sp800-57-2]

{+Governance is also sometimes treated as finished once a CBOM exists and a migration plan is approved. The inventory and the plan describe what is there and what should change. Governance is what keeps them current, and what turns them into decisions, after the project team has moved on.+}

**What it is:** The organisational capability to define, enforce, monitor, and adapt cryptographic policies across an environment. This includes: which algorithms are approved, which are deprecated, which are in transition; who has authority to change cryptographic configurations; how changes are tested and rolled back; and how compliance with cryptographic policy is continuously verified.

{+It also includes the operating model around that policy: who owns cryptographic risk, how it is reported to non-technical executives and the board, and which business-as-usual processes keep the inventory, policy and supplier commitments up to date. Regulators are beginning to state these expectations directly. The Monetary Authority of Singapore’s consultation, for example, expects board or senior management commitment, clear ownership, resourcing and regular progress reporting. [@mas-cp]+}

**Why it matters:** Organisations without cryptographic governance will migrate to PQC in pockets: one team deploys ML-KEM, another deploys a different algorithm, a third does nothing. The result is an ungoverned patchwork that is harder to manage than the pre-migration state.
