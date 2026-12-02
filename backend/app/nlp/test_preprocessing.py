from app.nlp.preprocessing import preprocess_legal_text

# Sample Indian legal text
sample_text = """
    SECTION 420     OF THE INDIAN PENAL CODE

    Whoever cheats and thereby dishonestly
    induces the person deceived...
"""

# Process the text
cleaned_text = preprocess_legal_text(sample_text)

print("ORIGINAL TEXT:")
print(sample_text)

print("\nCLEANED TEXT:")
print(cleaned_text)

print("\nPreprocessing test completed successfully!")