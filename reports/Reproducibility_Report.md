# OntoSecAI — Reproducibility Report

## 1. Objective and Scope


The objective of this project is to reproduce and critically evaluate OntoSecAI, an ontology-driven approach for automated security threat modelling in AI-enabled systems, proposed by Ullah, Haleem, and Ullah (2025).

The reproduction focuses on three components of the original approach:

1. **Ontology and SWRL reasoning:** Loading the original knowledge base in Protégé, executing its 30 SWRL inference rules using Drools, and verifying selected threat identification scenarios through controlled experiments.

2. **Risk assessment:** Reproducing the likelihood-impact risk calculation, checking the severity classification, and comparing the results with the ten case studies presented in Table 14.

3. **Vulnerability assessment:** Reproducing the CVSS-based scoring procedure, testing representative input vectors, and examining the reproducibility of the published vulnerability scores in Table 15.

The project follows a baseline reproduction approach using the original authors' resources. Modified notebooks and controlled ontology experiments are maintained separately to distinguish the original implementation from corrections and experimental changes.

The objective is not only to determine whether the provided implementation executes successfully, but also to evaluate the consistency of its outputs with the published results and identify limitations affecting reproducibility.

**Scope:** This phase covers the original approach and selected validation experiments. It does not include a complete independent evaluation of all 30 SWRL rules or the proposed future extensions.



## 2. Experimental Environment

The reproduction experiments were conducted locally on a Windows computer.

### Hardware
- Processor: Intel Core i7
- RAM: 8 GB
- GPU: NVIDIA (not required for the reproduced experiments)

### Software
- Protégé: ontology inspection and editing
- SWRLTab with Drools: execution of SWRL inference rules
- Python 3.13.2: risk and vulnerability assessment calculations
- Jupyter notebooks: execution and testing of Python code
- Visual Studio Code: notebook execution and project development
- Git: version control

### Original Resources
The reproduction uses resources provided by the original authors:
- `AISecurityKnowledgeBase.rdf`
- `RiskAssessment.ipynb`
- `VulnerabilityAssessment.ipynb`

### Reproduction Procedure
The ontology was loaded in Protégé and its structure was examined. The SWRL rules were executed using Drools, followed by controlled positive and negative inference tests.

The Python notebooks were executed locally. Modified versions were created to correct the risk severity classification and CVSS rounding behavior, and the results were compared against the published article.



## 3. Reproduction Results

| Component | Original Research | Our Reproduction | Status |
|---|---|---|---|
| Ontology | OWL knowledge base | Loaded in Protégé and inspected ontology metrics | Reproduced |
| SWRL reasoning | 30 inference rules | All 30 rules executed; selected inferences verified | Partially verified |
| Rule 6 | Model Replication | Positive and negative tests successful | Verified |
| Rule 1 | Supply Chain Poisoning | Overgeneralization demonstrated through controlled experiments | Limitation identified |
| Risk assessment | Likelihood × Impact | 9/9 combinations and 10/10 published scores matched after correction | Reproduced with correction |
| CVSS assessment | CVSS-based scoring | 4/4 test vectors passed after rounding correction | Partially verified |
| Published CVSS scores | Table 15 | Four published scores and severity labels checked; original input vectors unavailable | Not independently recalculated |



## 4. Corrections and Limitations

### 4.1 Risk Assessment — Severity Classification

The original RiskAssessment.ipynb implements the risk calculation as the product of likelihood and impact:

Risk Score = Likelihood × Impact

However, a discrepancy was identified between the original notebook and the classification presented in Table 7 of the article.

In the original implementation, a risk score of 6 was classified as Medium, whereas the article classifies it as High.

To address this inconsistency, the severity classification was corrected in RiskAssessmentModified.ipynb:

- Low: scores 1 and 2
- Medium: scores 3 and 4
- High: scores 6 and 9

The corrected implementation was evaluated using all nine combinations of likelihood and impact values (1–3). All nine tests passed.

Additionally, the ten risk scores published in Table 14 were checked using the article's likelihood and impact values. All ten calculated scores matched the published results.

**Limitation:** The article does not sufficiently explain how likelihood and impact were assigned to each case study. Therefore, the arithmetic and classification were verified, but the original risk estimation decisions could not be independently reconstructed.


### 4.2 CVSS Assessment — Rounding Correction and Reproducibility Limitation

The original `VulnerabilityAssessment.ipynb` implements a CVSS v3.1 base score calculation using eight input metrics: Attack Vector (AV), Attack Complexity (AC), Privileges Required (PR), User Interaction (UI), Scope (S), Confidentiality (C), Integrity (I), and Availability (A).

#### Identified Discrepancy

The original implementation uses Python's `round(score, 1)` to round the calculated base score.

However, CVSS v3.1 specifies a Roundup operation to the next tenth, rather than conventional rounding to the nearest tenth.

For example, using the vector:

`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:L`

- Original implementation: **6.4 (Medium)**
- Corrected implementation: **6.5 (Medium)**

#### Implemented Correction

In `VulnerabilityAssessmentModified.ipynb`, the rounding operation was replaced using Python's `Decimal` module with `ROUND_CEILING`.

The modified implementation was evaluated against four representative CVSS vectors:

| Test | Expected Score | Obtained Score | Result |
|---|---:|---:|---|
| Rounding test | 6.5 | 6.5 | PASS |
| High severity | 9.8 | 9.8 | PASS |
| Changed scope | 10.0 | 10.0 | PASS |
| No impact | 0.0 | 0.0 | PASS |

These tests support the rounding correction but do not constitute exhaustive validation of the complete CVSS v3.1 specification.

#### Published Scores — Reproducibility Limitation

Table 15 of the article presents CVSS scores for weaknesses identified across ten case studies.

However, the original notebook requires users to manually enter the eight CVSS metrics and does not provide the specific input vectors used to calculate the published case-study scores.

Four published scores and their severity classifications were checked against Table 15:

| Case Study | Weakness | Published Score | Severity |
|---|---|---:|---|
| CS0002 | CWE-125 | 9.9 | Critical |
| CS0004 | CWE-787 | 7.5 | High |
| CS0007 | CWE-94 | 9.9 | Critical |
| CS0009 | LLM01 | 9.6 | Critical |

These values were retrieved from the published results and classified using the severity thresholds. They were not independently recalculated from the original input metrics.

**Limitation:** Without the complete CVSS input vectors, the published case-study scores cannot be independently reconstructed from the materials examined.

#### Conclusion

The CVSS calculation procedure was reproduced and tested with representative input vectors. A rounding discrepancy was identified and corrected. Nevertheless, the absence of case-specific CVSS inputs limits the reproducibility of the numerical results reported in Table 15.



### 4.3 SWRL Rule 1 — Potential Overgeneralization

#### Original Rule

The original OntoSecAI ontology contains a SWRL rule for identifying supply-chain poisoning threats affecting AI libraries:

```text
Library(?L) ^
CompromisedDuringDevelopment(?C) ^
AMLA0011(?A)
    ->
IsThreatenedBy(?L, ?A)
```

The rule is intended to identify libraries threatened by supply-chain poisoning.

#### Identified Logical Limitation

The variable `?C`, representing a compromise during development, is not connected to the library variable `?L` through an object property.

Consequently, the existence of a matching compromise individual can trigger the rule for every individual classified as `Library`, even without evidence that the specific library was compromised.

#### Controlled Experiment

To investigate this behavior, a new individual named `TestLibrarySafe` was created as an instance of the `Library` class.

No compromise-related object property assertions were assigned to this individual.

The experiment produced the following results:

| Experiment | Observation |
|---|---|
| Rule 1 enabled | `TestLibrarySafe IsThreatenedBy AML.A0011` was inferred |
| Rule 1 removed, fresh Protégé session | The inference disappeared |
| Rule 1 restored | The inference reappeared |

During the experiments, an intermediate execution continued displaying the inference after the rule was deleted. After restarting Protégé and executing the remaining 29 rules in a fresh session, the relationship disappeared. This highlighted the importance of controlling the reasoning session when comparing results.

#### Interpretation

The controlled experiments support the conclusion that Rule 1 can generate an overgeneralized threat relationship.

The inference does not establish that `TestLibrarySafe` was actually compromised. It only follows from the conditions represented in the ontology and the rule's logical structure.

A more specific rule would require an explicit relationship connecting the affected library to the compromise event.

#### Reproducibility Implications

This finding does not prevent the original ontology from executing successfully. However, it highlights a limitation in the precision of automated threat identification.

The experiment reproduces the behavior of the original rule while revealing a potential source of false-positive threat associations.

Only selected SWRL rules were examined through controlled experiments. Therefore, these observations should not be generalized to all 30 rules without further testing.



## 5. Discussion and Conclusion

### 5.1 Overall Reproducibility

The reproduction of OntoSecAI was largely successful for the selected components. The original ontology was loaded into Protégé, and all 30 SWRL rules were executed using Drools. Controlled experiments confirmed the expected behavior of Rule 6 (Model Replication) and revealed a potential overgeneralization problem in Rule 1 (Supply Chain Poisoning).

The risk assessment was reproduced successfully after correcting the severity classification. All nine likelihood-impact combinations and the ten published risk calculations produced the expected results.

The CVSS implementation was also reproduced and tested with four representative vectors. However, the published case-study scores could not be independently recalculated because their complete CVSS input vectors were not provided.

These results demonstrate that the approach is executable and partially reproducible, although several aspects of its evaluation remain difficult to verify independently.

### 5.2 Critical Evaluation

The main strength of OntoSecAI is its integration of AI assets, security threats, weaknesses, and mitigation knowledge within a unified ontology. SWRL reasoning enables automatic identification of potential relationships between assets and threats.

However, the reproduction revealed several limitations:

- The risk severity classification in the original notebook does not fully match the published classification.
- The CVSS implementation uses conventional rounding instead of the CVSS v3.1 Roundup convention.
- The absence of case-specific CVSS vectors limits independent verification of published scores.
- Rule 1 can infer a threat for a library without evidence of a compromise specific to that library.
- Executing all 30 SWRL rules does not establish the accuracy of every rule.

These findings highlight the difference between successful execution and complete scientific reproducibility.

### 5.3 Personal Evaluation After Reproduction

The reproduction process provided a deeper understanding of how ontology-based reasoning can support cybersecurity threat modelling.

In particular, the controlled SWRL experiments demonstrated both the usefulness of automated inference and the importance of carefully defining logical conditions. A rule may execute successfully while still producing relationships that are too general.

The Python assessment experiments also showed that relatively small implementation choices, such as severity thresholds and rounding methods, can affect the consistency of reported results.

Overall, OntoSecAI provides an interesting foundation for structured AI security analysis. Nevertheless, its practical reliability depends on precise inference rules, transparent assessment inputs, and rigorous validation.

### 5.4 Conclusion

The baseline reproduced the main operational components of OntoSecAI using the authors' resources. The ontology reasoning process was executed, representative inference rules were verified, and the risk and CVSS assessment procedures were tested.

Two implementation discrepancies were addressed, and a logical limitation affecting threat inference was experimentally demonstrated.

The reproduction is therefore considered successful within its defined scope, while acknowledging that complete verification of all inference rules and published CVSS case-study scores has not been achieved.

These findings provide a foundation for subsequent improvements and extensions of the original approach.


