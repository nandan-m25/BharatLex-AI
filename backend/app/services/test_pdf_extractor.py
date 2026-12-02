import tempfile
from pathlib import Path
import pymupdf

from app.services.document_service import analyze_uploaded_pdf


# Sample legal document
sample_text = """
INDIAN LEGAL DOCUMENT

The accused was charged under IPC Section 420.

The case also involves Article 21
of the Constitution of India.

The matter refers to Section 138
of the Negotiable Instruments Act.

Artificial Intelligence can help
analyze lengthy legal documents.
"""


# Create a temporary PDF
with tempfile.TemporaryDirectory() as temp_dir:

    pdf_path = Path(temp_dir) / "sample_legal_document.pdf"

    document = pymupdf.open()
    page = document.new_page()

    page.insert_text(
        (72, 72),
        sample_text,
        fontsize=12
    )

    document.save(str(pdf_path))
    document.close()

    # Analyze PDF
    result = analyze_uploaded_pdf(str(pdf_path))

    print("\n========== BHARATLEX AI PDF ANALYSIS ==========")

    print("\nFILENAME:")
    print(result["filename"])

    print("\nTOTAL PAGES:")
    print(result["total_pages"])

    print("\nSUMMARY:")
    print(result["summary"])

    print("\nLEGAL ENTITIES:")
    for entity in result["legal_entities"]:
        print(entity)

    print("\nTOTAL ENTITIES:")
    print(result["total_entities_found"])

    print("\nSTATUS:")
    print(result["analysis_status"])

    print("\n========== PDF ANALYSIS COMPLETED ==========")