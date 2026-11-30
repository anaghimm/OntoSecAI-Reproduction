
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

To be completed with verified execution steps.

## 8. Attribution

This project is an independent reproducibility study based on the original research by Ullah, Haleem, and Ullah (2025).

The original ontology, SWRL rules, and assessment notebooks are credited to their respective authors. Any modifications, experiments, and reproducibility findings are documented separately.



## AI Assistance Disclosure

ChatGPT Plus was used as a learning assistant during this project, particularly for planning reproducibility experiments and structuring documentation.

The experiments were executed locally by the student. Reported results were checked against the observed outputs and the original scientific article.

