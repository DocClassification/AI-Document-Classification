import {
  FileText,
  CheckCircle,
  Clock,
  ArrowRight,
} from "lucide-react";

import "./Dashboard.css";

function Dashboard() {
  const statistics = [
    {
      title: "Total Documents",
      value: "0",
      description: "Documents uploaded",
      icon: FileText,
    },
    {
      title: "Classified Documents",
      value: "0",
      description: "Documents categorized",
      icon: CheckCircle,
    },
    {
      title: "Pending Review",
      value: "0",
      description: "Awaiting review",
      icon: Clock,
    },
  ];

  return (
    <div className="dashboard-page">
      <div className="page-heading">
        <h1>Dashboard</h1>
        <p>
          Welcome to LegalDocs. Here's an overview of your
          document management workspace.
        </p>
      </div>

      <section className="statistics-grid">
        {statistics.map((item) => {
          const Icon = item.icon;

          return (
            <div className="stat-card" key={item.title}>
              <div className="stat-card-icon">
                <Icon size={22} />
              </div>

              <h3>{item.title}</h3>
              <p className="stat-value">{item.value}</p>
              <span>{item.description}</span>
            </div>
          );
        })}
      </section>

      <section className="recent-documents">
        <div className="section-heading">
          <div>
            <h2>Recent Documents</h2>
            <p>Your recently uploaded documents will appear here.</p>
          </div>

          <button className="view-all-button">
            View All <ArrowRight size={16} />
          </button>
        </div>

        <div className="dashboard-empty-state">
          <FileText size={38} />
          <h3>No documents yet</h3>
          <p>
            Upload your first legal document to get started.
          </p>
        </div>
      </section>
    </div>
  );
}

export default Dashboard;
