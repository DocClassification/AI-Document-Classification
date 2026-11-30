import React, { useRef, useState } from "react";
import "./App.css";

function App() {
  const fileInput = useRef(null);

  const [selectedFile, setSelectedFile] = useState("");

  const [processingResult, setProcessingResult] =
    useState(null);

  const [loading, setLoading] =
    useState(false);

  const handleFileChange = async (event) => {
    const file =
      event.target.files[0];

    if (!file) return;

    setSelectedFile(file.name);

    setLoading(true);

    try {
      const formData =
        new FormData();
      formData.append(
        "file",
        file
      );

      const response =
        await fetch(
          "http://localhost:5000/upload",
          {
            method: "POST",
            body: formData,
          }
        );

      const data =
        await response.json();
      setProcessingResult(
        data
      );
    }

    catch (error) {
      console.error(error);
      alert(
        "Error processing file"
      );
    }

    finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">

      <header className="navbar">

        <div className="logo">
          Legal<span>Docs</span>
        </div>

        <nav>
          <a href="#home">Home</a>
          <a href="#documents">Documents</a>
          <a href="#search">Search</a>
        </nav>

        <div className="profile">
          User
        </div>

      </header>

      <main className="container" id="home">
        <section className="welcome">
          <h1>
            Welcome to LegalDocs
          </h1>

          <p>
            Your centralized platform for legal
            document classification and records
            management.
          </p>
        </section>

        <section className="dashboard">

          <div className="card">
            <h3>Total Documents</h3>

            <p className="number">
              {processingResult ? 1 : 0}
            </p>

            <small>
              Documents uploaded
            </small>
          </div>

          <div className="card">
            <h3>
              Classified Documents
            </h3>

            <p className="number">
              {processingResult ? 1 : 0}
            </p>

            <small>
              Documents categorized
            </small>
          </div>

          <div className="card">
            <h3>
              Pending Review
            </h3>

            <p className="number">
              0
            </p>

            <small>
              Awaiting user review
            </small>
          </div>

        </section>

        <section className="upload-section">

          <h2>
            Upload a Document
          </h2>

          <p>
            Select a legal document to get
            started.
          </p>

          <input
            type="file"
            ref={fileInput}
            onChange={handleFileChange}
            accept=".pdf,.png,.jpg,.jpeg,.doc,.docx"
            hidden
          />

          <button className="upload-button" onClick={() => fileInput.current.click()}>
            + Choose Document
          </button>

          {selectedFile && (
            <p className="file-name">
              Selected: {selectedFile}
            </p>
          )}

          {loading && (
            <p
              className="file-name"
            >
              Processing...
            </p>
          )}

        </section>

        <section className="search-section" id="search">

          <h2>
            Find a Document
          </h2>

          <input
            type="text"
            placeholder="Search by document name, category, or keyword..."
          />

        </section>

        <section className="documents" id="documents">

          <h2>
            Processing Results
          </h2>

          {!processingResult ? (

            <div className="empty-state">

              <div className="document-icon">
                📄
              </div>

              <h3>
                No documents yet
              </h3>

              <p>
                Your uploaded documents
                will appear here.
              </p>

            </div>

          ) : (

            <div
              style={{
                textAlign: "left",
                padding: "15px",
              }}
            >

              <h3>
                File:
                {" "}
                {
                  processingResult.filename
                }
              </h3>

              <br />

              <h3>
                Metadata
              </h3>

              <pre
                style={{whiteSpace: "pre-wrap",}}>
                {
                  JSON.stringify(processingResult.metadata, null, 2)
                }
              </pre>

              <br />

              <h3>
                Text Preview
              </h3>

              <p>
                {
                  processingResult.preview
                }
              </p>

            </div>

          )}

        </section>

      </main>

      <footer>
        LegalDocs – AI-Powered
        Document Classification
        and Records Management
      </footer>
    </div>
  );
}

export default App;