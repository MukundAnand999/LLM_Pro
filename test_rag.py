from src.rag.rag_engine import retrieve_relevant_context

query = "Patient has severe chest pain and fever"

context = retrieve_relevant_context(query)

print("RETRIEVED CONTEXT:")
print(context)