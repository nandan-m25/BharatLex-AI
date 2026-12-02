from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from docx import Document
import io

from app.services.pdf_extractor import extract_text_from_pdf
from app.services.legal_analysis import analyze_legal_document
from app.services.medical_analysis import analyze_medical_document

router = APIRouter(
    prefix="/documents",
    tags=["Document Management"]
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    document_type: str = Form(...)
):

    filename = (file.filename or "").lower()

    if not filename.endswith((".pdf", ".docx")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported."
        )

    document_type = document_type.lower().strip()

    if document_type not in ["legal", "medical"]:
        raise HTTPException(
            status_code=400,
            detail="Document type must be legal or medical."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    try:
        if filename.endswith(".pdf"):

            extraction = extract_text_from_pdf(content)

            raw_text = extraction["extracted_text"]
            page_count = extraction["total_pages"]
            ocr_used = extraction["ocr_used"]

        else:

            doc = Document(io.BytesIO(content))

            raw_text = "\n".join(
                paragraph.text
                for paragraph in doc.paragraphs
            )

            page_count = None
            ocr_used = False

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Document extraction failed: {str(error)}"
        )

    if not raw_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found, even after OCR."
        )

    try:
        if document_type == "legal":
            result = analyze_legal_document(raw_text)
        else:
            result = analyze_medical_document(raw_text)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document analysis failed: {str(error)}"
        )

    response = {
        "filename": file.filename,
        "document_type": document_type,
        "file_type": filename.split(".")[-1],
        "page_count": page_count,
        "original_text_length": len(raw_text),
        "ocr_used": ocr_used,
        "summary": result["summary"],
        "analysis_status": result["analysis_status"]
    }

    if document_type == "legal":
        response["legal_entities"] = result["legal_entities"]
        response["total_entities_found"] = result["total_entities_found"]
    else:
        response["medical_information"] = result["medical_information"]

    return response