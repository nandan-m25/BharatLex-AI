import tempfile
from pathlib import Path

import pymupdf

from app.services.legal_analysis import analyze_legal_document


def create_sample_pdf():

    temp_file = tempfile.NamedTemporaryFile(
        suffix=".pdf",
        delete=False
    )

    pdf_path = Path(temp_file.name)
    temp_file.close()

    doc = pymupdf.open()

    page = doc.new_page()

    sample_text = """
    INDIAN LEGAL DOCUMENT

    Section 420 of the Indian Penal Code.

    Article 21 of the Constitution of India.

    Section 138 of the Negotiable Instruments Act.

    This document contains important legal provisions
    related to Indian law and legal proceedings.
    """

    page.insert_text(
        (50, 50),
        sample_text,
        fontsize=12
    )

    doc.save(str(pdf_path))
    doc.close()

    return pdf_path


def test_pdf_pipeline():

    print("\n========== BHARATLEX AI PDF PIPELINE ==========")

    pdf_path = create_sample_pdf()

    try:

        # Step 1: Open PDF
        doc = pymupdf.open(str(pdf_path))

        print("\nPDF opened successfully!")

        # Step 2: Extract text
        extracted_text = ""

        for page in doc:
            extracted_text += page.get_text("text")

        page_count = len(doc)
        doc.close()

        print("Total pages:", page_count)

        # Step 3: Validate extracted text
        if not extracted_text.strip():
            raise ValueError("No text extracted from PDF.")

        print("\nPDF TEXT EXTRACTION SUCCESSFUL")

        # Step 4: Analyze legal document
        result = analyze_legal_document(extracted_text)

        # Step 5: Display results
        print("\nORIGINAL TEXT LENGTH:")
        print(result["original_text_length"])

        print("\nCLEANED TEXT LENGTH:")
        print(result["cleaned_text_length"])

        print("\nSUMMARY:")
        print(result["summary"])

        print("\nLEGAL ENTITIES:")

        for entity in result["legal_entities"]:
            print(entity)

        print("\nTOTAL ENTITIES FOUND:")
        print(result["total_entities_found"])

        print("\nANALYSIS STATUS:")
        print(result["analysis_status"])

        print("\n========== PDF ANALYSIS COMPLETED ==========")

    finally:
        pdf_path.unlink(missing_ok=True)


if __name__ == "__main__":
    test_pdf_pipeline()