
from pathlib import Path
from rdflib import Graph

ontology_path = Path(__file__).parent / "OntoSecAI_Extended.rdf"

graph = Graph()
graph.parse(ontology_path, format="xml")

print("Ontology loaded successfully!")
print("Total RDF triples:", len(graph))


from rdflib import Namespace

# Original OntoSecAI namespace
HES = Namespace(
    "http://www.semanticweb.org/ubaid/ontologies/2023/5/HES#"
)

# Prompt Injection threat
threat = HES["AML.A0013"]

# Retrieve associated mitigations
mitigations = list(graph.objects(
    subject=threat,
    predicate=HES.IsMitigatedBy
))

print("\nThreat: Prompt Injection (AML.A0013)")
print("Number of mitigations:", len(mitigations))

for mitigation in sorted(mitigations, key=str):
    print("-", str(mitigation).split("#")[-1])

