from src.llm_engine import query_llm
from src.rag.rag_engine import retrieve_relevant_context
import json

def generate_case_summary(symptom_data: dict) -> str:
    """
    Generates a professional OPD case summary
    using Retrieval-Augmented Generation.
    """

    symptom_json = json.dumps(symptom_data, indent=2)

    # Create retrieval query
    retrieval_query = " ".join(symptom_data.get("symptoms", []))

    # Retrieve relevant medical context
    retrieved_context = retrieve_relevant_context(retrieval_query)

    prompt = f"""
    You are a clinical documentation assistant.

    Use the medical guidelines below to ensure safe reasoning.

    Medical Guidelines:
    {retrieved_context}

    Structured Symptom Data:
    {symptom_json}

    Generate a professional OPD case summary.
    """

    response = query_llm(prompt)

    return response.strip()