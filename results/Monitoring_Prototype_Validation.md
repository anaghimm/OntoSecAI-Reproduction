
# OntoSecAI — Monitoring Prototype Validation

## 1. Objective

Implement a lightweight Python security-monitoring prototype
that processes simulated AI security events and retrieves
ontology-based mitigation recommendations.

## 2. Implementation

- Language: Python
- RDF library: RDFLib 7.6.0
- Knowledge base: OntoSecAI_Extended.rdf
- Ontology size: 3,911 RDF triples
- Input format: JSON
- Monitoring implementation: monitoring/monitor.py

The prototype applies a Python detection condition and
retrieves mitigation relationships from the extended ontology.

It does not execute SWRL rules or analyze actual document text.

## 3. Simulated Scenarios

### E001 — Indirect Prompt Injection

System: RAGAssistant
Document: ExternalDocument
Detection flag: True

Expected: Potential threat AML.A0013.

Observed: Potential threat AML.A0013 identified.
Six mitigations retrieved:
- AML.M0003
- AML.M0015
- OWASP.M0010
- OWASP.M0019
- OWASP.M0022
- RAG.M0001

Result: PASS

### E002 — Benign Document

System: UnrelatedAssistant
Document: BenignDocument
Detection flag: False

Expected: No threat detected by the implemented condition.

Observed: No threat detected.

Result: PASS

## 4. Automated Validation

Test file: monitoring/test_monitor.py

| Test | Result |
|---|---|
| Flagged document produces an alert | PASS |
| Unflagged document produces no alert | PASS |
| Six mitigations are retrieved | PASS |
| Unrelated event type produces no alert | PASS |

Total: 4/4 tests passed.

## 5. Scientific Interpretation

The prototype demonstrates that simulated security events
can be processed using Python and enriched with mitigation
knowledge retrieved from the extended OntoSecAI ontology.

The retrieval of RAG.M0001 verifies integration of the
new mitigation into the knowledge base.

## 6. Limitations

- Events are simulated rather than collected from live systems.
- The crafted-prompt detection flag is supplied as input.
- Threat identification uses a Python condition, not SWRL reasoning.
- Recommended mitigations are not automatically deployed.
- The tests establish functional correctness for selected
  scenarios, not real-world detection accuracy.
- No runtime performance or scalability benchmark was conducted.
