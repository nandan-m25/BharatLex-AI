from app.nlp.legal_entity_extractor import extract_legal_entities

sample_text = """
The accused was charged under IPC Section 420.
The matter also involves Article 21 of the Constitution.
The case refers to Section 138 of the NI Act.
"""

entities = extract_legal_entities(sample_text)

print("\nLEGAL ENTITIES EXTRACTED:\n")

for entity in entities:
    print(f"Type: {entity['type']}")
    print(f"Value: {entity['value']}")
    print("-" * 40)

print("\nLegal entity extraction completed successfully!")