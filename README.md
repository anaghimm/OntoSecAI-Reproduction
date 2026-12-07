
# OntoSecAI — Reproducibility Study

## 1. Project Overview

This project aims to reproduce and critically evaluate the OntoSecAI approach for ontology-driven security threat modelling in AI-enabled systems.

The reproduction uses the authors' ontology, SWRL inference rules, and Python assessment notebooks.


## 2. Original Research

**Paper:** OntoSecAI: Ontology-driven security automation for AI-enabled systems

**Authors:**
- Ubaid Ullah
- Muhammad Haleem
- Asad Ullah

**Publication:** PLOS ONE, Volume 20, Issue 12 (2025)

**Publication Date:** December 18, 2025

**DOI:** https://doi.org/10.1371/journal.pone.0337806

**Original GitHub Repository:**
https://github.com/UbaidUllahResearch/OntologyDrivenAISecurity



## 3. Reproduction Environment

- Protégé with SWRLTab and Drools
- Python 3.13.2
- Jupyter notebooks
- Visual Studio Code
- Windows

## 4. Baseline Reproduction

### Ontology and SWRL Reasoning

The original ontology was loaded into Protégé, and its 30 SWRL rules were executed using Drools.

Representative positive and negative inference tests were conducted. These experiments verified Model Replication inference and identified a potential overgeneralization in the Supply Chain Poisoning rule.

### Risk Assessment

The risk calculation was reproduced and compared with the article's published results.

- 9/9 likelihood-impact combinations validated.
- 10/10 published risk calculations matched.
- An inconsistency in the original severity classification was identified and corrected.

### Vulnerability Assessment

The CVSS calculation was tested using four representative input vectors.

- 4/4 test vectors passed after correcting the rounding method.
- Published vulnerability scores and severity labels were compared with Table 15.
- Independent recalculation of published case-study scores remains limited by missing CVSS input vectors.

### Detailed Reproducibility Report

See [Reproducibility Report](reports/Reproducibility_Report.md) for the experimental procedure, comparison with published results, corrections, limitations, and critical evaluation.

See [SWRL Experiments](results/SWRL_Experiments.md) for the controlled inference tests.


## 5. Corrections and Limitations

Document:
- Risk severity classification correction
- CVSS rounding correction
- Missing published CVSS input vectors
- SWRL Rule 1 overgeneralization

## 6. Repository Structure

Explain the notebooks/, ontology/, results/, evidence/, and reports/ folders.


## 7. Reproduction Instructions

### Prerequisites

- Windows
- Python 3.13
- Jupyter Notebook or Visual Studio Code with Jupyter support
- Protégé with SWRLTab and Drools

### 1. Obtain the Original Resources

Download the original OntoSecAI resources from:

https://github.com/UbaidUllahResearch/OntologyDrivenAISecurity

The original resources include:
- `AISecurityKnowledgeBase.rdf`
- `RiskAssessment.ipynb`
- `VulnerabilityAssessment.ipynb`

These files are credited to the original authors.

### 2. Reproduce Ontology Reasoning

1. Open `AISecurityKnowledgeBase.rdf` in Protégé.
2. Navigate to SWRLTab.
3. Click `OWL+SWRL -> Drools`.
4. Execute the rules using `Run Drools`.
5. Inspect the results in the `Inferred Axioms` tab.

The controlled ontology experiment is available in:

`ontology/experiments/TEST_ONTOSECAI.owx`

Detailed experimental observations are documented in:

`results/SWRL_Experiments.md`

### 3. Reproduce Risk Assessment

1. Open `notebooks/modified/RiskAssessmentModified.ipynb`.
2. Select a Python kernel.
3. Run the notebook cells.
4. Examine the risk classification tests and comparison with Table 14 of the original article.

### 4. Reproduce CVSS Assessment

1. Open `notebooks/modified/VulnerabilityAssessmentModified.ipynb`.
2. Select a Python kernel.
3. Run the notebook cells.
4. Examine the CVSS test vectors and corrected rounding behavior.

The published scores from Table 15 are documented for comparison, but their original CVSS input vectors are unavailable.

### 5. Review Results

See:
- `reports/Reproducibility_Report.md` for the complete reproduction analysis.
- `results/SWRL_Experiments.md` for SWRL inference experiments.

The original authors' implementation and the modified reproduction notebooks should be treated as separate versions.


## 8. Attribution

This project is an independent reproducibility study based on the original research by Ullah, Haleem, and Ullah (2025).

The original ontology, SWRL rules, and assessment notebooks are credited to their respective authors. Any modifications, experiments, and reproducibility findings are documented separately.


---

## Interactive AI Security Monitoring Dashboard

This project extends the reproduced OntoSecAI framework with a
lightweight Python monitoring prototype and an interactive Streamlit
dashboard.

### Features

- Simulation of AI security events through a graphical interface
- Identification of potential indirect prompt-injection scenarios
- RDF-based retrieval of security mitigation recommendations
- Interactive event history and alert inspection
- Ontology-backed mitigation names and descriptions
- Automated functional tests

### Technologies

- Python 3
- RDFLib 7.6.0
- Streamlit 1.68.0
- OWL/RDF ontology
- Protégé and SWRL for ontology reasoning experiments

### Installation

Clone the repository:

```bash
git clone https://github.com/anaghimm/OntoSecAI-Reproduction.git
cd OntoSecAI-Reproduction
```

Install the monitoring dependencies:

```bash
python -m pip install -r requirements.txt
```

### Run the Dashboard

Start the application:

```bash
python -m streamlit run monitoring/dashboard.py
```

Open http://localhost:8501 in your browser.

### How to Use

1. Click "Run Monitoring" to analyze the predefined simulated events.
2. Examine the security events and their detection status.
3. Select a flagged event to inspect its threat identifier.
4. Review the mitigation recommendations retrieved from the ontology.
5. Use "Simulate a New Security Event" to create additional test scenarios.
6. Run monitoring again to analyze the newly created events.

### Automated Tests

Run:

```bash
python monitoring/test_monitor.py
```

The four implemented tests validate:

- Potential threat identification for a flagged retrieved document
- Handling of an unflagged document
- Retrieval of six Prompt Injection mitigations
- Filtering of unrelated event types

Observed result: 4/4 tests passed.

### Research Contributions

The extended OntoSecAI framework includes:

1. A corrected Supply Chain Poisoning SWRL rule.
2. An ontology extension for RAG indirect prompt injection.
3. A new mitigation: RAG.M0001 — Retrieved Content Trust Boundary Enforcement.
4. Corrections to risk classification and CVSS rounding calculations.
5. A lightweight Python monitoring prototype with a graphical interface.

### Limitations

The monitoring prototype uses simulated events and a supplied
crafted-prompt detection flag. It does not inspect real document
contents or perform automatic malicious-text classification.

Python-based monitoring is separate from the SWRL reasoning
experiments conducted in Protégé.

Mitigation recommendations are retrieved from the ontology but
are not automatically applied.

The prototype demonstrates functional feasibility rather than
production-ready intrusion detection.


## AI Assistance Disclosure

ChatGPT Plus was used as a learning assistant during this project, particularly for planning reproducibility experiments and structuring documentation.

The experiments were executed locally by me. Reported results were checked against the observed outputs and the original scientific article.

