---
intro: "The following terminology guidance reflects the editorial position of the Plaintext Initiative, developed through the author and peer-review process. Terms are discouraged where they obscure the underlying technical claim or imply an assurance level that cannot be demonstrated."
outro: "Other practitioners may reasonably prefer different terminology in particular contexts. This appendix represents the editorial position of the Plaintext Initiative as of December 2026."
---
## Q-Day
**Why:** A popular but misleading shorthand for the arrival of a CRQC. There is no single moment when quantum computers “break encryption.” Different algorithms have different qubit requirements. Different implementations have different vulnerability profiles. The framing of Q-Day as a singular event creates a false sense that organisations have until “the day” to act, when in reality the risk gradient is continuous. ETSI and other bodies continue to use the term [@etsi-qday], but for precise risk decisions, capability-based and exposure-based language is more informative.

**Prefer:** Emergence of cryptographically relevant quantum capability.

**{+Editorial position:+}** discourage use in risk assessments and procurement; acceptable as informal shorthand when its limitations are acknowledged.

## FIPS-aligned / NIST-aligned {+(and other “-aligned” claims)+}
**Why:** Not a formal validation state. These labels do not establish NIST standardisation, CAVP algorithm validation, or CMVP module validation. They are frequently used in marketing to imply a level of assurance that has not been independently verified. {+The same applies to “aligned” or “ready” claims made against any other scheme, such as Common Criteria or a national standard.+}

**Prefer:** Specific claims that name the scheme and the evidence {+(for example, FIPS 140-3 validated through CMVP with a certificate number; Common Criteria certified against a named Protection Profile; or a NIST-standardised algorithm)+}.

## Drop-in replacement
**Why:** Dangerously misleading about migration complexity. ML-KEM-768 public keys are 1,184 bytes (compared to 256 bytes for RSA-2048). Key encapsulation is a fundamentally different operation from key exchange. Protocol flows, certificate chains, bandwidth assumptions, and storage assumptions all change. The phrase can be valid at a specific API or component boundary, but it should not be used as an unqualified claim about end-to-end migration.

**Prefer:** Migration, transition.

## Quantum encryption (when meaning PQC)
**Why:** Conflates PQC with QKD and quantum hardware. These are different technologies, different deployments, and different budgets.

**Prefer:** Post-quantum cryptography.

## Future-proof
**Why:** Nothing in cryptography is permanent.

**Prefer:** Current best assessment, continuously monitored.

## Quantum-proof
**Why:** Stronger than “future-proof” and equally unsupportable.

**Prefer:** Quantum-resistant (with caveats about permanence).

## Post-quantum encryption (when used broadly)
**Why:** Too narrow when used to describe the full scope of PQC, which includes signatures, key establishment, and hashing. The term remains appropriate when the subject is specifically encryption or a confidentiality system using post-quantum key establishment.

**Prefer:** Post-quantum cryptography (when referring to the field broadly).

## Quantum apocalypse
**Why:** Sensational and technically imprecise.

**Prefer:** Emergence of cryptographically relevant quantum capability.

## Unqualified “quantum-ready”
**Why:** Undefined, unmeasurable, and unauditable when used without supporting evidence. Readiness language is legitimate when it describes scoped, evidence-backed preparation (see main entry).

**Prefer:** Specific capability statements with defined scope and evidence.
