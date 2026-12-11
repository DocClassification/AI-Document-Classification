import {
  ClipboardCheck,
  FileText,
  Clock,
  Eye,
  CheckCircle,
  XCircle,
} from "lucide-react";

import "./ReviewQueue.css";

function ReviewQueue() {
  return (
    <div className="review-queue-page">
      <div className="page-heading">
        <h1>Review Queue</h1>
        <p>
          Review and verify AI-generated document classifications
          and extracted metadata.
        </p>
      </div>

      <section className="review-summary">
        <div className="review-summary-card">
          <div className="review-summary-icon">
            <Clock size={22} />
          </div>
          <div>
            <h3>Pending Reviews</h3>
            <p>0</p>
          </div>
        </div>

        <div className="review-summary-card">
          <div className="review-summary-icon completed">
            <CheckCircle size={22} />
          </div>
          <div>
            <h3>Reviewed Documents</h3>
            <p>0</p>
          </div>
        </div>
      </section>

      <section className="review-container">
        <div className="review-heading">
          <div>
            <h2>Documents Awaiting Review</h2>
            <p>
              Check the classification and metadata before approval.
            </p>
          </div>

          <span className="review-count">0 Pending</span>
        </div>

        <div className="review-empty-state">
          <div className="review-empty-icon">
            <ClipboardCheck size={36} />
          </div>

          <h3>No documents awaiting review</h3>

          <p>
            Documents requiring verification will appear here
            once they have been processed.
          </p>
        </div>
      </section>
    </div>
  );
}

export default ReviewQueue;
