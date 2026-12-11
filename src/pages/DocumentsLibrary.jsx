import {
  Search,
  FileText,
  Filter,
  FolderOpen,
} from "lucide-react";

import "./DocumentsLibrary.css";

function DocumentsLibrary() {
  return (
    <div className="documents-library-page">
      <div className="page-heading">
        <h1>Documents Library</h1>
        <p>
          Browse and manage your stored legal documents.
        </p>
      </div>

      <section className="library-toolbar">
        <div className="library-search">
          <Search size={19} />

          <input
            type="text"
            placeholder="Search documents by name..."
            aria-label="Search documents by name"
          />
        </div>

        <button className="filter-button">
          <Filter size={18} />
          Filters
        </button>
      </section>

      <section className="library-container">
        <div className="library-heading">
          <div>
            <h2>All Documents</h2>
            <p>Your uploaded legal records will appear here.</p>
          </div>

          <span className="document-count">0 Documents</span>
        </div>

        <div className="library-empty-state">
          <div className="library-empty-icon">
            <FolderOpen size={36} />
          </div>

          <h3>No documents found</h3>

          <p>
            Documents will appear here once they have
            been uploaded and stored.
          </p>
        </div>
      </section>
    </div>
  );
}

export default DocumentsLibrary;
