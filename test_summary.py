from src.symptom_extractor import extract_symptoms
from src.case_summary import generate_case_summary

patient_input = "I have fever for 3 days with severe headache and chest pain."

symptoms = extract_symptoms(patient_input)

summary = generate_case_summary(symptoms)

print("CASE SUMMARY:")
print(summary)
