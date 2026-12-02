from pathlib import Path

from app.services.pdf_extractor import extract_text_from_pdf
from app.services.legal_analysis import analyze_legal_document


def analyze_uploaded_pdf(file_path):

    # Step 1: Extract text from PDF
    extraction_result = extract_text_from_pdf(file_path)

    extracted_text = extraction_result["extracted_text"]

    # Step 2: Validate extracted text
    if not extracted_text or not extracted_text.strip():
        raise ValueError("No readable text found in PDF.")

    # Step 3: Analyze extracted legal text
    analysis_result = analyze_legal_document(extracted_text)

    # Step 4: Combine results
    return {
        "filename": Path(file_path).name,
        "total_pages": extraction_result["total_pages"],
        "extracted_text_length": len(extracted_text),
        "summary": analysis_result["summary"],
        "legal_entities": analysis_result["legal_entities"],
        "total_entities_found": analysis_result["total_entities_found"],
        "analysis_status": analysis_result["analysis_status"]
    }