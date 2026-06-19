import streamlit as st

from src.classifier import detect_persona
from src.rag_pipeline import ingest_documents, retrieve
from src.escalator import should_escalate
from src.generator import generate_response

st.set_page_config(
    page_title="Persona Adaptive Support Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Persona Adaptive Customer Support Agent")

# Load knowledge base
ingest_documents()

query = st.chat_input("Ask your support question...")

if query:

    st.chat_message("user").write(query)

    # Persona Detection
    persona = detect_persona(query)

    st.subheader("Detected Persona")
    st.success(persona)

    # Retrieval
    results = retrieve(query)

    documents = results["documents"][0]
    metadata = results["metadatas"][0]

    context = "\n".join(documents)

    st.subheader("Retrieved Sources")

    for item in metadata:
        st.write(f"📄 {item['source']}")

    # Escalation Check
    escalate = should_escalate(query)

    if escalate:

        st.error("Escalated to Human Support Agent")

        handoff = {
            "persona": persona,
            "issue": query,
            "documents_used": [
                item["source"] for item in metadata
            ],
            "recommendation":
            "Human support investigation required."
        }

        st.subheader("Human Handoff Summary")
        st.json(handoff)

    else:

        response = generate_response(
            query=query,
            persona=persona,
            context=context
        )

        st.subheader("AI Response")
        st.chat_message("assistant").write(response)