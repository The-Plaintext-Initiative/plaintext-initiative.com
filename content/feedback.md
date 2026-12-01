---
intro: "Substantive feedback on the lexicon is published here with the editorial response, including proposals the authors decided not to adopt. The changelog records what changed between versions; this archive records what was proposed and why each proposal was or was not taken up."
note: "The archive starts with version 4.0. Feedback on versions 1.0 to 3.0 was given on the PKI Consortium mailing list. Contributions are summarised in the authors’ words; a contributor who wants their submission quoted in full, corrected or anonymised can ask at any time."
---
## Version 4.0 (December 2026)

### Santosh Pandit: Neutrality of definitions and references
**Feedback:** Whether an algorithm is post-quantum should not depend on approval by any particular body. The references lean towards United States and Five Eyes sources, and the Cryptographic Validation entry treats NIST’s CMVP as the default assurance scheme.

**Response:** Incorporated. Santosh’s proposed sentence was added to the Post-Quantum Cryptography entry as written. A jurisdiction-neutrality principle was added to About, references were grouped by jurisdiction with European, Canadian and Asia-Pacific sources added, and Cryptographic Validation was restructured so its five assurance claims apply to any scheme.

### Stephen Chey (Southern Quantum): Asia-Pacific guidance
**Feedback:** Proposed references from Australia (the September 2026 ISM and ASD planning guidance), Singapore (CSA and MAS), Japan and Korea. Noted that the ISM stops approving classical public-key algorithms, ML-KEM-768 and ML-DSA-65 after 2030, and prefers Common Criteria evaluation over FIPS 140-3.

**Response:** Incorporated. The references were added, with the MAS paper labelled as a consultation. The ISM position informs the Cryptographic Validation, PQC Migration and Quantum-Ready entries. For Korea’s KpqC programme, the lexicon cites the competition’s own announcement rather than the secondary news item suggested, in line with the guidelines’ preference for primary sources.

### Michael Osborne (IBM Research Zurich): Facts versus interpretation in CBOMs
**Feedback:** A CBOM should record factual attributes and leave interpretation, such as security strength or compliance, to policy evaluation, so that the CBOM stays valid. Offered the example of an HSM that may need replacing because its firmware relies on an RSA trust root, and noted that Security Targets often omit which cryptography protects each function.

**Response:** Incorporated in the Cryptographic Bill of Materials, Trust Now, Forge Later and Cryptographic Validation entries.

### Bill Turner (Secure AI Zone): CBOM profiles
**Feedback:** Update the CBOM entry to reflect the PKI Consortium CBOM Profiles Working Group’s current work and introduce CBOM profiles.

**Response:** Incorporated. The CBOM entry now defines CBOM profiles and cites the working group’s methodology, noting that its documents are drafts for comment.

### Francois Botes (Fortris Advisory): Governance for non-technical leaders
**Feedback:** The lexicon leaves a gap for non-technical leaders asking “now what?”, including the operating model and business-as-usual upkeep that keep migration on track.

**Response:** Partly incorporated. The Governance entry now covers the operating model, ownership, reporting to executives and boards, and business-as-usual upkeep. Fuller guidance for non-technical leaders falls outside the lexicon’s scope, which is defining terms, so it was not added. It may suit a companion publication.
