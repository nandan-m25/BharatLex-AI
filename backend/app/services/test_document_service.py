from app.services.document_service import analyze_document_text

sample_text = """
The accused was charged under IPC Section 420.
The case involves Article 21 of the Constitution.
The matter also refers to Section 138 of the NI Act.
This legal document requires detailed analysis.
"""

result = analyze_document_text(sample_text)

print("\n========== DOCUMENT SERVICE TEST ==========")

print("\nSUMMARY:")
print(result["summary"])

print("\nLEGAL ENTITIES:")
for entity in result["legal_entities"]:
    print(entity)

print("\nTOTAL ENTITIES:")
print(result["total_entities_found"])

print("\nSTATUS:")
print(result["analysis_status"])

print("\nDOCUMENT SERVICE TEST COMPLETED!")