import io
from contextlib import redirect_stdout

import streamlit as st
from rdflib import Literal

from monitor import HES, analyze_event, events, graph


st.set_page_config(
    page_title="OntoSecAI Security Dashboard",
    page_icon="🛡️",
    layout="wide",
)


def process_event(event):
    """Reuse the existing Python monitor and capture its explanation."""
    output = io.StringIO()
    with redirect_stdout(output):
        analyze_event(event)

    explanation = output.getvalue()
    detected = "Status: POTENTIAL THREAT" in explanation

    return {
        "event_id": event["event_id"],
        "system": event["system"],
        "document": event["document"],
        "status": "Potential threat" if detected else "No rule matched",
        "threat": "AML.A0013" if detected else None,
        "explanation": explanation,
        "original_event": event,
    }


def get_annotation(entity_uri, possible_names):
    """Return a text annotation for an ontology individual, when available."""
    for predicate, value in graph.predicate_objects(entity_uri):
        property_name = str(predicate).rsplit("#", 1)[-1].rsplit("/", 1)[-1]
        if property_name.lower() in possible_names and isinstance(value, Literal):
            return str(value)
    return None


# Session state: custom events are temporary and local to this browser session.
if "custom_events" not in st.session_state:
    st.session_state["custom_events"] = []

st.title("🛡️ OntoSecAI Security Dashboard")
st.caption("Ontology-driven AI security monitoring | Simulated event demonstration")
st.divider()

with st.sidebar:
    st.header("Knowledge Base")
    st.metric("RDF Triples", f"{len(graph):,}")
    st.metric("Loaded Events", len(events) + len(st.session_state["custom_events"]))
    st.divider()
    st.info(
        "This prototype processes simulated events. It uses Python detection "
        "logic and retrieves mitigations from the extended OntoSecAI ontology."
    )

st.subheader("Security Monitoring")

with st.expander("➕ Simulate a New Security Event"):
    with st.form("event_simulator", clear_on_submit=True):
        system_name = st.text_input("AI System", value="DemoRAGAssistant")
        document_name = st.text_input("Retrieved Document", value="TestDocument")
        crafted_prompt = st.checkbox(
            "Document flagged as containing a crafted prompt"
        )
        submitted = st.form_submit_button("Add Simulated Event")

    if submitted:
        if not system_name.strip() or not document_name.strip():
            st.error("System and document names are required.")
        else:
            event_id = f"E{len(events) + len(st.session_state['custom_events']) + 1:03d}"
            new_event = {
                "event_id": event_id,
                "event_type": "document_retrieved",
                "system": system_name.strip(),
                "document": document_name.strip(),
                "crafted_prompt_detected": crafted_prompt,
            }
            st.session_state["custom_events"].append(new_event)
            st.success(
                f"Event {event_id} added. Click Run Monitoring to analyze it."
            )

if st.button("▶ Run Monitoring", type="primary"):
    all_events = events + st.session_state["custom_events"]
    st.session_state["results"] = [process_event(event) for event in all_events]

# Everything that needs 'selected' must remain inside this branch.
if "results" not in st.session_state:
    st.info("Click 'Run Monitoring' to analyze the loaded events.")
else:
    results = st.session_state["results"]
    alerts = [result for result in results if result["threat"] is not None]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Events", len(results))
    col2.metric("Potential Threats", len(alerts))
    col3.metric("No Rule Matched", len(results) - len(alerts))

    st.divider()
    st.subheader("Event History")
    table_data = [
        {
            "Event ID": result["event_id"],
            "System": result["system"],
            "Document": result["document"],
            "Status": result["status"],
            "Threat ID": result["threat"] or "—",
        }
        for result in results
    ]
    st.dataframe(table_data, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("Event Details")

    if results:
        selected_index = st.selectbox(
            "Select an event to inspect:",
            options=range(len(results)),
            format_func=lambda i: (
                f"{results[i]['event_id']} — {results[i]['system']}"
            ),
        )
        selected = results[selected_index]

        if selected["threat"]:
            st.warning(
                "Potential security threat identified: Indirect Prompt Injection"
            )
            st.write("**Threat ID:**", selected["threat"])
            st.write("**Affected system:**", selected["system"])
            st.write("**Retrieved document:**", selected["document"])

            st.subheader("Recommended Mitigations")
            threat_uri = HES[selected["threat"]]
            mitigation_uris = sorted(
                set(graph.objects(threat_uri, HES.IsMitigatedBy)), key=str
            )

            for mitigation_uri in mitigation_uris:
                mitigation_id = str(mitigation_uri).split("#")[-1]
                name = get_annotation(mitigation_uri, {"name", "label"})
                description = get_annotation(
                    mitigation_uri, {"description", "comment", "definition"}
                )

                with st.container(border=True):
                    st.markdown(f"**🛡️ {mitigation_id} — {name or mitigation_id}**")
                    if description:
                        st.write(description)
                    else:
                        st.caption(
                            "No description available in the exported ontology."
                        )

            st.caption(
                f"{len(mitigation_uris)} mitigations retrieved "
                "from the extended ontology."
            )
        else:
            st.success("No threat matched the implemented monitoring rule.")

        # These are available for both alert and non-alert events.
        with st.expander("View original event data"):
            st.json(selected["original_event"])

        with st.expander("View monitoring explanation"):
            st.code(selected["explanation"], language="text")
    else:
        st.info("No events were available for analysis.")

st.divider()
st.caption(
    "OntoSecAI Research Prototype | Simulated events — "
    "not a production intrusion detection system"
)
