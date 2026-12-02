from app.services.medical_analysis import analyze_medical_document

sample_text = """
CITY CARE HOSPITAL
Patient Name: Rahul Sharma

Date of Admission: 10/11/2026
Date of Discharge: 14/11/2026

Diagnosis: Accident-related injuries.

Treatment: The patient received medical treatment
and was kept under observation.

Hospital Bill Amount: Rs. 45,000

Follow-up: The patient should attend a follow-up
appointment after discharge.
"""

result = analyze_medical_document(sample_text)

print("\n========== MEDICAL DOCUMENT ANALYSIS ==========")

print("\nSUMMARY:")
print(result["summary"])

print("\nMEDICAL INFORMATION:")

for key, value in result["medical_information"].items():
    print(f"{key}: {value}")

print("\nSTATUS:")
print(result["analysis_status"])

print("\nMEDICAL ANALYSIS TEST COMPLETED!")