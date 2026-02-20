from src.llm_engine import query_llm
from src.rag.rag_engine import retrieve_relevant_context

def classify_triage(case_summary: str) -> str:
    """
    Classifies patient into LOW, MEDIUM, or HIGH risk
    using RAG-supported reasoning.
    """

    retrieved_context = retrieve_relevant_context(case_summary)

    prompt = f"""
    You are a clinical triage assistant.

    Use the medical guidelines below to classify risk safely.

    Medical Guidelines:
    {retrieved_context}

    Case Summary:
    {case_summary}

    Classify into one category ONLY:
    LOW RISK
    MEDIUM RISK
    HIGH RISK

    Return ONLY the category name.
    """

    response = query_llm(prompt)

    return response.strip()