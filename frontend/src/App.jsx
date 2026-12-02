import { useState } from "react";
import { jsPDF } from "jspdf";
import "./App.css";

function App() {
  const [documentType, setDocumentType] = useState("legal");
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const handleUpload = async () => {
    if (!file) {
      setError("Please select a document first.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("document_type", documentType);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/documents/upload",
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Document analysis failed.");
      }

      setResult(data);
    } catch (err) {
      setError(err.message || "Could not connect to the backend.");
    } finally {
      setLoading(false);
    }
  };

  const downloadReport = () => {
    if (!result) return;

    const pdf = new jsPDF();
    const pageWidth = pdf.internal.pageSize.getWidth();
    const pageHeight = pdf.internal.pageSize.getHeight();
    const margin = 18;
    const contentWidth = pageWidth - margin * 2;
    let y = 20;

    const addText = (text, options = {}) => {
      const {
        fontSize = 10,
        color = [65, 75, 68],
        bold = false,
        gap = 7,
      } = options;

      pdf.setFont("helvetica", bold ? "bold" : "normal");
      pdf.setFontSize(fontSize);
      pdf.setTextColor(...color);

      const lines = pdf.splitTextToSize(
        String(text),
        contentWidth
      );

      const requiredHeight = lines.length * (fontSize * 0.45) + gap;

      if (y + requiredHeight > pageHeight - 20) {
        pdf.addPage();
        y = 20;
      }

      pdf.text(lines, margin, y);
      y += requiredHeight;
    };

    const addSection = (heading) => {
      y += 4;
      addText(heading, {
        fontSize: 13,
        color: [23, 75, 57],
        bold: true,
        gap: 9,
      });
    };

    // Header
    pdf.setFillColor(23, 75, 57);
    pdf.rect(0, 0, pageWidth, 40, "F");

    pdf.setTextColor(255, 255, 255);
    pdf.setFont("helvetica", "bold");
    pdf.setFontSize(21);
    pdf.text("BharatLex AI", margin, 19);

    pdf.setFont("helvetica", "normal");
    pdf.setFontSize(9);
    pdf.text("DOCUMENT ANALYSIS REPORT", margin, 29);

    y = 53;

    addText("Document Details", {
      fontSize: 15,
      color: [23, 75, 57],
      bold: true,
      gap: 10,
    });

    addText(`Filename: ${result.filename}`);
    addText(`Document type: ${result.document_type}`);
    addText(`Analysis status: ${result.analysis_status}`);

    if (result.page_count !== null) {
      addText(`Number of pages: ${result.page_count}`);
    }

    addText(`OCR used: ${result.ocr_used ? "Yes" : "No"}`);
    addText(`Text length: ${result.original_text_length} characters`);

    addSection("Document Summary");
    addText(result.summary || "No summary available.", {
      fontSize: 10,
      gap: 8,
    });

    if (result.document_type === "legal") {
      addSection("Legal References");

      addText(
        `Total references found: ${result.total_entities_found}`
      );

      if (result.legal_entities?.length) {
        result.legal_entities.forEach((entity, index) => {
          addText(`${index + 1}. ${entity.type}: ${entity.value}`);
        });
      } else {
        addText("No matching legal references found.");
      }
    }

    if (result.document_type === "medical") {
      addSection("Extracted Medical Information");

      Object.entries(result.medical_information || {}).forEach(
        ([key, value]) => {
          const formattedValue = Array.isArray(value)
            ? value.length
              ? value.join(", ")
              : "Not found"
            : value || "Not found";

          addText(
            `${key.replaceAll("_", " ")}: ${formattedValue}`
          );
        }
      );
    }

    addSection("Important Disclaimer");

    addText(
      "This report contains automatically extracted information. " +
      "Results may contain errors and should be independently checked. " +
      "This report is for informational purposes only and does not " +
      "replace advice from a qualified lawyer or medical professional.",
      { fontSize: 9 }
    );

    // Footer on every page
    const totalPages = pdf.internal.getNumberOfPages();

    for (let page = 1; page <= totalPages; page++) {
      pdf.setPage(page);
      pdf.setFontSize(8);
      pdf.setTextColor(130, 140, 132);
      pdf.text(
        `BharatLex AI | Page ${page} of ${totalPages}`,
        margin,
        pageHeight - 10
      );
    }

    const safeName = (result.filename || "document")
      .replace(/\.[^/.]+$/, "")
      .replace(/[^a-z0-9_-]/gi, "_");

    pdf.save(`BharatLex_${safeName}_Report.pdf`);
  };

  return (
    <div className="app">
      <nav className="navbar">
        <a href="#" className="brand">
          <span className="brand-icon">B</span>
          <span>BharatLex<span className="brand-ai"> AI</span></span>
        </a>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#features">Features</a>
          <a href="#analyzer">Document Analyzer</a>
        </div>

        <a href="#analyzer" className="nav-button">
          Get Started <span>↗</span>
        </a>
      </nav>

      <main>
        <section className="hero" id="home">
          <div className="hero-content">
            <div className="eyebrow">
              <span className="status-dot"></span>
              AI-POWERED DOCUMENT INTELLIGENCE
            </div>

            <h1>
              Understand your
              <br />
              documents. <span>Know your rights.</span>
            </h1>

            <p className="hero-description">
              Making complex legal and medical documents easier to understand
              through intelligent document analysis.
            </p>

            <div className="hero-actions">
              <a href="#analyzer" className="primary-button">
                Analyze a Document <span>→</span>
              </a>
              <a href="#features" className="secondary-button">
                Explore Features
              </a>
            </div>

            <div className="hero-note">
              <span>✦</span> Built to make essential information more accessible
            </div>
          </div>

          <div className="hero-visual">
            <div className="visual-glow"></div>

            <div className="document-card">
              <div className="document-top">
                <span className="document-symbol">✧</span>
                <span className="document-label">BHARATLEX INTELLIGENCE</span>
                <span className="document-dots">•••</span>
              </div>

              <div className="document-lines">
                <div className="line-heading"></div>
                <div className="line"></div>
                <div className="line short"></div>
                <div className="line"></div>
                <div className="line medium"></div>
              </div>

              <div className="analysis-box">
                <span className="analysis-check">✓</span>
                <div>
                  <strong>Document analyzed</strong>
                  <small>Information extracted successfully</small>
                </div>
              </div>

              <div className="document-footer">
                <span>AI DOCUMENT ANALYSIS</span>
                <span>01 / 02</span>
              </div>
            </div>

            <div className="floating-tag tag-one">
              <span>⚖</span> Legal Intelligence
            </div>

            <div className="floating-tag tag-two">
              <span>✚</span> Medical Insights
            </div>
          </div>
        </section>

        <section className="stats">
          <div>
            <strong>01</strong>
            <span>Upload your document</span>
          </div>
          <div>
            <strong>02</strong>
            <span>AI extracts information</span>
          </div>
          <div>
            <strong>03</strong>
            <span>Understand the results</span>
          </div>
        </section>

        <section className="features-section" id="features">
          <div className="section-heading">
            <span className="section-label">WHAT WE OFFER</span>
            <h2>Clarity in every document.</h2>
            <p>
              One platform to help you understand important information
              hidden in complex paperwork.
            </p>
          </div>

          <div className="feature-grid">
            <div className="feature-card">
              <div className="feature-icon legal-icon">⚖</div>
              <h3>Legal Document Analysis</h3>
              <p>
                Extract important legal references, identify sections and
                generate simplified document summaries.
              </p>
              <a href="#analyzer" onClick={() => setDocumentType("legal")}>
                Explore legal analysis →
              </a>
            </div>

            <div className="feature-card">
              <div className="feature-icon medical-icon">✚</div>
              <h3>Medical Document Analysis</h3>
              <p>
                Extract useful information from medical bills and other
                supported medical documents.
              </p>
              <a href="#analyzer" onClick={() => setDocumentType("medical")}>
                Explore medical analysis →
              </a>
            </div>

            <div className="feature-card">
              <div className="feature-icon summary-icon">✧</div>
              <h3>Intelligent Summaries</h3>
              <p>
                Turn lengthy documents into shorter summaries that are
                easier to read and understand.
              </p>
              <a href="#analyzer">Try document summaries →</a>
            </div>
          </div>
        </section>

        <section className="analyzer-section" id="analyzer">
          <div className="analyzer-heading">
            <span className="section-label">GET STARTED</span>
            <h2>Your document, made simpler.</h2>
            <p>
              Choose a document category and upload your file for analysis.
            </p>
          </div>

          <div className="analyzer-panel">
            <div className="analyzer-tabs">
              <button
                className={documentType === "legal" ? "active" : ""}
                onClick={() => {
                  setDocumentType("legal");
                  setResult(null);
                  setError("");
                }}
              >
                Legal Document
              </button>

              <button
                className={documentType === "medical" ? "active" : ""}
                onClick={() => {
                  setDocumentType("medical");
                  setResult(null);
                  setError("");
                }}
              >
                Medical Document
              </button>
            </div>

            <label className="upload-area">
              <input
                type="file"
                accept=".pdf,.docx"
                onChange={(event) => {
                  setFile(event.target.files[0]);
                  setResult(null);
                  setError("");
                }}
              />

              <div className="upload-icon">↑</div>
              <h3>Upload your document</h3>
              <p>Drag and drop your file here or click to browse</p>
              <span>Supported formats: PDF, DOCX</span>

              {file && (
                <div className="selected-file">
                  {file.name}
                </div>
              )}
            </label>

            <button
              className="analyze-button"
              onClick={handleUpload}
              disabled={loading}
            >
              {loading ? "Analyzing document..." : "Analyze Document →"}
            </button>

            {error && <div className="error-message">{error}</div>}

            {result && (
              <div className="results">
                <div className="results-header">
                  <div>
                    <span className="section-label">ANALYSIS COMPLETE</span>
                    <h3>Document insights</h3>
                  </div>
                  <span className="success-status">Completed</span>
                </div>

                <div className="result-meta">
                  <span><strong>File:</strong> {result.filename}</span>
                  <span><strong>Type:</strong> {result.document_type}</span>
                  {result.page_count !== null && (
                    <span><strong>Pages:</strong> {result.page_count}</span>
                  )}
                  <span>
                    <strong>OCR:</strong> {result.ocr_used ? "Used" : "Not required"}
                  </span>
                </div>

                <div className="result-card">
                  <h4>Document Summary</h4>
                  <p>{result.summary || "No summary could be generated."}</p>
                </div>

                {result.document_type === "legal" && (
                  <div className="result-card">
                    <h4>Legal References Found</h4>
                    <p>Total references: {result.total_entities_found}</p>

                    {result.legal_entities.length > 0 ? (
                      result.legal_entities.map((entity, index) => (
                        <div className="entity-row" key={index}>
                          <span>{entity.type}</span>
                          <strong>{entity.value}</strong>
                        </div>
                      ))
                    ) : (
                      <p>No matching legal references were found.</p>
                    )}
                  </div>
                )}

                {result.document_type === "medical" && (
                  <div className="result-card">
                    <h4>Extracted Medical Information</h4>

                    {Object.entries(result.medical_information).map(
                      ([key, value]) => (
                        <div className="entity-row" key={key}>
                          <span>{key.replaceAll("_", " ")}</span>
                          <strong>
                            {Array.isArray(value)
                              ? value.length
                                ? value.join(", ")
                                : "Not found"
                              : value || "Not found"}
                          </strong>
                        </div>
                      )
                    )}
                  </div>
                )}

                <button
                  className="analyze-button download-button"
                  onClick={downloadReport}
                >
                  Download Analysis Report (PDF)
                </button>

                <p className="disclaimer">
                  These results are automated and may contain errors. They
                  are intended for informational purposes only, not as a
                  substitute for advice from a qualified lawyer or medical
                  professional.
                </p>
              </div>
            )}
          </div>
        </section>

        <section className="closing-section">
          <span className="section-label">BHARATLEX AI</span>
          <h2>Making information easier for everyone.</h2>
          <p>
            Because understanding important documents should not be a
            privilege.
          </p>
          <a href="#analyzer" className="primary-button">
            Analyze Your Document →
          </a>
        </section>
      </main>

      <footer>
        <a href="#home" className="brand">
          <span className="brand-icon">B</span>
          <span>BharatLex<span className="brand-ai"> AI</span></span>
        </a>
        <span>
          © 2026 BharatLex AI. Built for accessible document understanding.
        </span>
      </footer>
    </div>
  );
}

export default App;