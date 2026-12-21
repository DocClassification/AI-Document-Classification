import { useRef, useState } from "react";
import { Upload, FileText, CheckCircle } from "lucide-react";
import "./UploadDocuments.css";


function UploadDocuments() {
  console.log("roger");
  const fileInput = useRef(null);

  const [selectedFile, setSelectedFile] = useState(null);
  const [processingResult, setProcessingResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileChange = async (event) => {
    const file = event.target.files[0];

    if (!file) return;

    setSelectedFile(file.name);
    setProcessingResult(null);
    setLoading(true);

    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await fetch(
        "http://localhost:5000/upload",
        {
          method: "POST",
          body: formData,
        }
      );

      if (!response.ok) {
        throw new Error("Document upload failed");
      }

      const data = await response.json();
      setProcessingResult(data);
    } catch (error) {
      console.error(error);
      alert("Error processing file. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="upload-page">
      <div className="page-heading">
        <h1>Upload Documents</h1>
        <p>
          Upload legal documents for AI-powered classification
          and metadata extraction.
        </p>
      </div>

      <section className="upload-container">
        <div className="upload-icon">
          <Upload size={32} />
        </div>

        <h2>Select a Document</h2>

        <p>
          Choose a legal document from your computer
          to begin processing.
        </p>

        <input
          type="file"
          ref={fileInput}
          onChange={handleFileChange}
          accept=".pdf,.png,.jpg,.jpeg,"
          hidden
        />

        <button
          className="choose-file-button"
          onClick={() => fileInput.current.click()}
          disabled={loading}
        >
          <Upload size={18} />
          Choose Document
        </button>

        {selectedFile && (
          <div className="selected-file">
            <FileText size={18} />
            <span>{selectedFile}</span>
          </div>
        )}

        {loading && (
          <p className="processing-message">
            Processing your document...
          </p>
        )}
      </section>

      {processingResult && (
        <section className="upload-result">
          <div className="result-heading">
            <CheckCircle size={22} />
            <h2>Document Processed</h2>
          </div>

          <h3>Document Information</h3>
          <p><strong>Filename:</strong> {processingResult.filename}</p>
          <p><strong>Document Type:</strong> {processingResult.document_type}</p>

          <h3>Extracted Metadata</h3>
          <pre>
            {JSON.stringify(processingResult.metadata, null, 2)}
          </pre>

          <h3>Text Preview</h3>
          <p className="text-preview">
            {processingResult.preview}
          </p>
          <h3>Identified Legal Clauses</h3>
          {processingResult.clauses?.length > 0 ? (
              <div className="identified-clauses">
                {processingResult.clauses.map((clause, index) => (
                    <div key={index} className="clause-card">
                      <h4>{clause.category}</h4>
                      <p> {clause.text}</p>
                      <p> <strong> Model Score:</strong>{" "} {clause.score.toFixed(4)} </p>
                    </div>
                    )
                    )}
                </div>
          ) : (
              <p> No clauses identified.</p>
          )}
          {processingResult.clause_analysis?.truncated && (
              <p> *Clause analysis is limited to the first 60,000 characters.</p>
          )}
        </section>
      )}
    </div>
  );
}

export default UploadDocuments;
