from src.symptom_extractor import extract_symptoms

patient_input = "I have fever for 3 days with severe headache and chest pain."

result = extract_symptoms(patient_input)

print("Extracted Data:")
print(result)
print(type(result))
