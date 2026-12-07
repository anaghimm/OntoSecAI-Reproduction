
# Case Study — RAG Indirect Prompt Injection

## 1. Objective

Extend OntoSecAI to identify potential indirect prompt-injection threats in Retrieval-Augmented Generation (RAG) systems.

Unlike direct prompt injection, this scenario involves malicious instructions embedded in documents retrieved by an AI assistant.

## 2. Ontology Extension

### New Class
- RetrievedDocument (subclass of Data)

### New Object Property
- RetrievesDocument
  - Domain: System
  - Range: RetrievedDocument

### Reused Concepts
- System
- CraftedPrompts
- Contains
- AMLA0013 (Prompt Injection)
- IsThreatenedBy

## 3. Case Study Scenario

Three individuals were created:

- RAGAssistant: instance of System
- ExternalDocument: instance of RetrievedDocument
- InjectedPrompt: instance of CraftedPrompts

The following relationships were asserted:

RAGAssistant RetrievesDocument ExternalDocument

ExternalDocument Contains InjectedPrompt

## 4. New SWRL Rule

System(?S) ^
RetrievesDocument(?S, ?D) ^
RetrievedDocument(?D) ^
Contains(?D, ?P) ^
CraftedPrompts(?P) ^
AMLA0013(?T)
->
IsThreatenedBy(?S, ?T)

The rule requires an explicit connection between the AI system, the retrieved document, and the crafted prompt.

## 5. Experimental Evaluation

The extended ontology was executed using SWRLTab and Drools in Protégé.

31 SWRL rules were successfully exported.

### Positive Test

The RAGAssistant retrieves ExternalDocument, which contains InjectedPrompt.

Observed inference:

RAGAssistant IsThreatenedBy AML.A0013

Result: PASS

### Negative Test

A second individual, UnrelatedAssistant, was created as an instance of System.

No document retrieval relationship was asserted for this individual.

The inference:

UnrelatedAssistant IsThreatenedBy AML.A0013

was absent.

Result: PASS

## 6. Discussion

The new rule extends the original prompt-injection modelling approach by explicitly representing the retrieval of a document containing malicious instructions.

In the tested scenario, the rule identifies the potentially threatened RAG assistant without producing the same association for an unrelated system.

The experiment demonstrates the expected behavior for two controlled cases. It does not constitute an exhaustive evaluation of detection accuracy.

## 7. Limitations

- The malicious prompt is represented through ontology assertions rather than automatically extracted from document text.
- The rule identifies a potential threat, not a confirmed successful attack.
- Broader evaluation is needed across multiple RAG scenarios.
- The new rule has not yet been independently isolated from every other rule that might produce the same conclusion.

## 8. Mitigation Extension and SPARQL Verification

A new mitigation, RAG.M0001 (Retrieved Content Trust Boundary Enforcement), was introduced and linked to AML.A0013 using IsMitigatedBy.

A SPARQL query was executed to retrieve the mitigations associated with Prompt Injection.

Results:
- Original mitigations retrieved: 5
- New RAG-specific mitigation retrieved: 1
- Total results: 6/6

The query successfully retrieved all six mitigation individuals, confirming that the extended mitigation knowledge is accessible through SPARQL.

This verifies knowledge retrieval, not the practical effectiveness of the proposed mitigation.

Evidence: evidence/RAG_Mitigation_SPARQL.png
