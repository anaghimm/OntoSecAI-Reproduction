
import json
from pathlib import Path
from rdflib import Graph, Namespace

BASE = Path(__file__).resolve().parent

HES = Namespace(
    "http://www.semanticweb.org/ubaid/ontologies/2023/5/HES#"
)

# Load the extended ontology
graph = Graph()
graph.parse(BASE / "OntoSecAI_Extended.rdf", format="xml")

# Load simulated security events
with open(BASE / "events.json", encoding="utf-8") as file:
    events = json.load(file)


def get_mitigations(threat_id):
    """Retrieve mitigations from the ontology."""
    threat = HES[threat_id]

    return sorted({
        str(mitigation).split("#")[-1]
        for mitigation in graph.objects(
            threat,
            HES.IsMitigatedBy
        )
    })


def analyze_event(event):
    print(f"\n--- Event {event['event_id']} ---")
    print("System:", event["system"])
    print("Document:", event["document"])

    # Simplified detection rule for indirect prompt injection
    if (
        event["event_type"] == "document_retrieved"
        and event["crafted_prompt_detected"] is True
    ):
        threat_id = "AML.A0013"

        print("Status: POTENTIAL THREAT")
        print("Threat:", threat_id)
        print("Attack: Indirect Prompt Injection")

        mitigations = get_mitigations(threat_id)

        print("Recommended mitigations:")
        for mitigation in mitigations:
            print(" -", mitigation)

    else:
        print("Status: NO THREAT DETECTED")


if __name__ == "__main__":
    print("=== ONTOSECAI SECURITY MONITOR ===")
    print("Ontology triples:", len(graph))
    print("Total events:", len(events))

    for event in events:
        analyze_event(event)
