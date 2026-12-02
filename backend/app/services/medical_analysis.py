import re

from app.nlp.preprocessing import preprocess_legal_text
from app.services.summarizer import generate_summary


def extract_medical_information(text: str) -> dict:

    information = {
        "hospital_or_pharmacy_name": None,
        "patient_or_customer_name": None,
        "invoice_number": None,
        "gstin": None,
        "invoice_date": None,
        "total_bill_amount": None,
        "dates": [],
        "amounts": [],
        "phone_numbers": []
    }

    # 1. Extract dates
    date_pattern = (
        r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b"
        r"|\b\d{1,2}[-\s](?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|"
        r"Sep|Oct|Nov|Dec)[a-z]*[-\s,]*\d{2,4}\b"
    )

    information["dates"] = list(dict.fromkeys(
        re.findall(date_pattern, text, re.IGNORECASE)
    ))

    # 2. Extract currency amounts
    amount_pattern = (
        r"(?:₹|Rs\.?|INR)\s*[\d,]+(?:\.\d{1,2})?"
        r"|\b\d{1,3}(?:,\d{3})+(?:\.\d{1,2})?\b"
    )

    information["amounts"] = list(dict.fromkeys(
        re.findall(amount_pattern, text, re.IGNORECASE)
    ))

    # 3. Extract Indian phone numbers
    information["phone_numbers"] = list(dict.fromkeys(
        re.findall(r"\b[6-9]\d{9}\b", text)
    ))

    # 4. Extract invoice number
    invoice = re.search(
        r"Invoice\s*(?:No\.?|Number)\s*[:#]?\s*([A-Z0-9/-]+)",
        text,
        re.IGNORECASE
    )

    if invoice:
        information["invoice_number"] = invoice.group(1)

    # 5. Extract GSTIN
    gstin = re.search(
        r"\b\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]\b",
        text,
        re.IGNORECASE
    )

    if gstin:
        information["gstin"] = gstin.group(0)

    # 6. Extract invoice date
    invoice_date = re.search(
        r"Invoice\s*Date\s*[:#]?\s*"
        r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|"
        r"\d{1,2}[-\s](?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|"
        r"Sep|Oct|Nov|Dec)[a-z]*[-\s,]*\d{2,4})",
        text,
        re.IGNORECASE
    )

    if invoice_date:
        information["invoice_date"] = invoice_date.group(1)

    # 7. Extract customer or patient name
    customer = re.search(
        r"(?:C\.?\s*Person|Patient\s*Name|Customer\s*Name)"
        r"\s*[:\-]?\s*([A-Za-z][A-Za-z .'-]*?)"
        r"\s+(?=Address\b|Phone\b|GSTIN\b|Invoice\b|$)",
        text,
        re.IGNORECASE
    )

    if customer:
        information["patient_or_customer_name"] = (
            customer.group(1).strip()
        )

    # 8. Extract hospital or pharmacy name
    organization = re.search(
        r"^\s*([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){1,5})",
        text
    )

    if organization:
        information["hospital_or_pharmacy_name"] = (
            organization.group(1).strip()
        )

    # 9. Estimate total amount
    # This is a heuristic, not verified accounting.
    numeric_amounts = []

    for amount in information["amounts"]:
        cleaned = re.sub(r"[^\d.]", "", amount)

        try:
            numeric_amounts.append(float(cleaned))
        except ValueError:
            continue

    if numeric_amounts:
        information["total_bill_amount"] = (
            f"{max(numeric_amounts):,.2f}"
        )

    return information


def analyze_medical_document(text: str) -> dict:

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Medical document text cannot be empty.")

    cleaned_text = preprocess_legal_text(text)

    summary = generate_summary(
        cleaned_text,
        max_sentences=5
    )

    medical_information = extract_medical_information(
        cleaned_text
    )

    return {
        "original_text_length": len(text),
        "cleaned_text_length": len(cleaned_text),
        "summary": summary,
        "medical_information": medical_information,
        "analysis_status": "Completed"
    }