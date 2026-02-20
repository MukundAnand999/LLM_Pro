import sys
import os
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from src.symptom_extractor import extract_symptoms
from src.case_summary import generate_case_summary
from src.triage_classifier import classify_triage
from src.rag.rag_engine import retrieve_relevant_context

st.set_page_config(page_title="LLM OPD Automation", layout="wide")

st.title("🏥 LLM-Based OPD Automation System")
st.markdown("---")

patient_input = st.text_area("🩺 Enter Patient Symptoms", height=150)

if st.button("🚀 Process Case"):

    start_time = time.time()

    with st.spinner("Processing case..."):

        # Extraction
        symptoms = extract_symptoms(patient_input)

        # Retrieve context separately (for display)
        retrieval_query = " ".join(symptoms.get("symptoms", []))
        retrieved_context = retrieve_relevant_context(retrieval_query)

        # Summary
        summary = generate_case_summary(symptoms)

        # Triage
        triage = classify_triage(summary)

    end_time = time.time()
    total_time = round(end_time - start_time, 2)

    col1, col2 = st.columns(2)

    # LEFT COLUMN
    with col1:
        st.subheader("📋 Extracted Symptoms")
        st.json(symptoms)

        st.subheader("📚 Retrieved Medical Guidelines")
        st.info(retrieved_context)

    # RIGHT COLUMN
    with col2:
        st.subheader("📝 Case Summary")
        st.write(summary)

        st.subheader("🚦 Triage Level")

        if "HIGH" in triage:
            st.error(triage)
        elif "MEDIUM" in triage:
            st.warning(triage)
        else:
            st.success(triage)

        st.subheader("⏱ Processing Time")
        st.write(f"{total_time} seconds")