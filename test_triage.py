from src.symptom_extractor import extract_symptoms
from src.case_summary import generate_case_summary
from src.triage_classifier import classify_triage

patient_input = "I have fever for 3 days with severe headache and chest pain."

symptoms = extract_symptoms(patient_input)
summary = generate_case_summary(symptoms)
triage = classify_triage(summary)

print("TRIAGE LEVEL:")
print(triage)
