BharatLex AI – Intelligent Legal & Medical Document Analysis

<p align="center">
  <strong>Making complex documents easier to understand through AI-powered document intelligence.</strong>
</p>---

About the Project

BharatLex AI is an AI-powered document intelligence platform designed to simplify the analysis of Indian legal and medical documents.

Legal documents and medical bills often contain complex terminology and important information that can be difficult to identify manually.

BharatLex AI helps users extract relevant information, identify important references, and generate simplified document summaries through an easy-to-use web application.

Problem Statement

Understanding legal and medical documents can be time-consuming and challenging for ordinary users.

Important details such as legal sections, medical bill amounts, dates, invoice information, and other relevant entities may be difficult to locate in lengthy documents.

BharatLex AI aims to make this information more accessible through automated document processing and information extraction.

Key Features

1. Legal Document Analysis

- Extracts relevant legal references.
- Identifies Indian Penal Code (IPC) sections.
- Identifies constitutional articles.
- Detects other supported legal references.
- Generates simplified document summaries.

2. Medical Document Analysis

- Extracts hospital or pharmacy details.
- Identifies patient or customer information when available.
- Extracts invoice numbers and GSTIN.
- Identifies dates, amounts, and phone numbers.
- Extracts relevant medical bill information.

3. Document Processing

- Supports PDF and DOCX uploads.
- Extracts text from documents.
- Uses OCR as a fallback for scanned PDF pages.
- Processes extracted information for analysis.

4. Report Generation

- Displays extracted information in a structured format.
- Generates downloadable PDF analysis reports.
- Provides document metadata and summaries.

Technology Stack

Component| Technologies
Frontend| React.js, Vite, JavaScript
Backend| Python, FastAPI
Document Processing| PyMuPDF, python-docx
OCR| Tesseract OCR
PDF Reports| jsPDF
Version Control| Git, GitHub

System Architecture

              USER
                |
                v
       REACT FRONTEND
                |
                v
          FASTAPI BACKEND
                |
                v
       DOCUMENT UPLOAD
                |
                v
       TEXT EXTRACTION
          /         \
         /           \
      PDF            DOCX
       |               |
   PyMuPDF         python-docx
       |
   OCR FALLBACK
   (Tesseract)
         |
         v
   TEXT PROCESSING
         |
         v
   DOCUMENT ANALYSIS
       /       \
      /         \
   LEGAL       MEDICAL
  ANALYSIS     ANALYSIS
      \         /
       \       /
         v
   INFORMATION EXTRACTION
         |
         v
    SUMMARY GENERATION
         |
         v
    RESULTS DISPLAY
         |
         v
    PDF REPORT EXPORT

Project Structure

BharatLex_AI/
│
├── backend/
│   ├── app/
│   │   ├── services/
│   │   │   ├── document_service.py
│   │   │   ├── legal_analysis.py
│   │   │   ├── medical_analysis.py
│   │   │   ├── pdf_extractor.py
│   │   │   └── summarizer.py
│   │   │
│   │   └── main.py
│   │
│   ├── datasets/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── datasets/
├── docs/
├── .gitignore
└── README.md

Installation and Setup

Prerequisites

- Python 3.10 or later
- Node.js and npm
- Git
- Tesseract OCR (for scanned PDF processing)

1. Clone the Repository

git clone https://github.com/nandan-m25/BharatLex-AI.git
cd BharatLex-AI

2. Backend Setup

Open a terminal:

cd backend
python -m venv venv

Activate the virtual environment.

Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Start the backend:

uvicorn app.main:app --reload

Backend API:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

3. Frontend Setup

Open another terminal:

cd frontend
npm install

Start the frontend:

npm run dev

Open the application:

http://localhost:5173

How to Use

1. Open BharatLex AI in your browser.
2. Select Legal Document or Medical Document.
3. Upload a PDF or DOCX file.
4. Click Analyze Document.
5. View the extracted information and document summary.
6. Download the generated PDF report.

Future Enhancements

- Integration of advanced NLP and transformer-based models.
- Improved contextual legal document understanding.
- Multilingual document processing for Indian languages.
- Improved OCR accuracy for scanned documents.
- Advanced medical bill analysis and validation.
- Secure document storage and user authentication.
- Expanded support for additional Indian legal document formats.

Important Disclaimer

BharatLex AI is an informational document analysis tool. Its automated outputs may contain errors or omissions. It does not provide legal advice, medical advice, diagnosis, or professional verification. Always consult qualified professionals for important decisions.

Author

Nandan

GitHub: "@nandan-m25" (https://github.com/nandan-m25)

Project Repository: "BharatLex AI" (https://github.com/nandan-m25/BharatLex-AI)

---

<p align="center">
  <strong>BharatLex AI – Making Document Intelligence Accessible.</strong>
</p>