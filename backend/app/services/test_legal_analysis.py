from app.services.legal_analysis import analyze_legal_document

sample_text = """
The accused was charged under IPC Section 420.
The case also involves Article 21 of the Constitution.
The matter refers to Section 138 of the NI Act.
Legal documents require careful examination.
Artificial Intelligence can help analyze legal documents.
"""

result = analyze_legal_document(sample_text)

print("\n========== BHARATLEX AI ANALYSIS ==========")

print("\nDOCUMENT SUMMARY:")
print(result["summary"])

print("\nLEGAL ENTITIES:")
for entity in result["legal_entities"]:
    print(f"{entity['type']}: {entity['value']}")

print("\nTOTAL ENTITIES FOUND:")
print(result["total_entities_found"])

print("\nANALYSIS STATUS:")
print(result["analysis_status"])

print("\n========== ANALYSIS COMPLETED ==========")