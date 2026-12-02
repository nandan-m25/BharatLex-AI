from app.nlp.preprocessing import preprocess_legal_text
from app.nlp.legal_entity_extractor import extract_legal_entities
from app.services.summarizer import generate_summary


def analyze_legal_document(text):

    # Step 1: Clean document text
    cleaned_text = preprocess_legal_text(text)

    # Step 2: Extract legal entities
    entities = extract_legal_entities(cleaned_text)

    # Step 3: Generate summary
    summary = generate_summary(cleaned_text, max_sentences=5)

    return {
        "original_text_length": len(text),
        "cleaned_text_length": len(cleaned_text),
        "summary": summary,
        "legal_entities": entities,
        "total_entities_found": len(entities),
        "analysis_status": "Completed"
    }