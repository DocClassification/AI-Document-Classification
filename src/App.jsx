
import React, { useRef, useState } from "react";
import "./App.css";

function App() {
  const fileInput = useRef(null);
  const [selectedFile, setSelectedFile] = useState("");

  const handleFileChange = (event) => {
    const file = event.target.files[0];

    if (file) {
      setSelectedFile(file.name);
    }
  };

  return (
    <div className="app">
      <header className="navbar">
        <div className="logo">Legal<span>Docs</span></div>

        <nav>
          <a href="#home">Home</a>
          <a href="#documents">Documents</a>
          <a href="#search">Search</a>
        </nav>

        <div className="profile">User</div>
      </header>

      <main className="container" id="home">
        <section className="welcome">
          <h1>Welcome to LegalDocs</h1>
          <p>
            Your centralized platform for legal document
            classification and records management.
          </p>
        </section>

        <section className="dashboard">
          <div className="card">
            <h3>Total Documents</h3>
            <p className="number">0</p>
            <small>Documents uploaded</small>
          </div>

          <div className="card">
            <h3>Classified Documents</h3>
            <p className="number">0</p>
            <small>Documents categorized</small>
          </div>

          <div className="card">
            <h3>Pending Review</h3>
            <p className="number">0</p>
            <small>Awaiting user review</small>
          </div>
        </section>

        <section className="upload-section">
          <h2>Upload a Document</h2>
          <p>Select a legal document to get started.</p>

          <input
            type="file"
            ref={fileInput}
            onChange={handleFileChange}
            accept=".pdf,.png,.jpg,.jpeg,.doc,.docx"
            hidden
          />

          <button
            className="upload-button"
            onClick={() => fileInput.current.click()}
          >
            + Choose Document
          </button>

          {selectedFile && (
            <p className="file-name">
              Selected: {selectedFile}
            </p>
          )}
        </section>

        <section className="search-section" id="search">
          <h2>Find a Document</h2>
          <input
            type="text"
            placeholder="Search by document name, category, or keyword..."
          />
        </section>

        <section className="documents" id="documents">
          <h2>Recent Documents</h2>

          <div className="empty-state">
            <div className="document-icon">📄</div>
            <h3>No documents yet</h3>
            <p>Your uploaded documents will appear here.</p>
          </div>
        </section>
      </main>

      <footer>
        LegalDocs – AI-Powered Document Classification
        and Records Management
      </footer>
    </div>
  );
}

export default App;
