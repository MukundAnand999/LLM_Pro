


from sympy import python



import json
from src.llm_engine import query_llm

def extract_symptoms(patient_text: str) -> dict:
    """
    Extract structured symptom information from patient input.
    Returns parsed JSON as dictionary.
    """

    prompt = f"""
    You are a medical assistant.

    Extract structured clinical information from the patient description below.

    Return ONLY pure JSON (no markdown, no explanation).

    Format:
    {{
        "symptoms": [],
        "duration": "",
        "severity": "",
        "possible_red_flags": []
    }}

    Patient description:
    {patient_text}
    """

    response = query_llm(prompt)

    # Remove markdown formatting if present
    response = response.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON returned", "raw_output": response}
