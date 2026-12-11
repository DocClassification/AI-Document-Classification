import { Mail, ShieldCheck } from "lucide-react";
import { Link } from "react-router-dom";
import "./Footer.css";

function Footer() {
  return (
    <footer className="legal-footer">
      <div className="footer-content">
        <div className="footer-brand">
          <h2>LegalDocs</h2>
          <p>
            AI-powered document classification and
            records management.
          </p>
        </div>

        <div className="footer-links">
          <h3>Quick Links</h3>

          <Link to="/contact">
            <Mail size={16} />
            Contact Us
          </Link>
        </div>

        <div className="footer-security">
          <ShieldCheck size={20} />
          <span>Smarter Document Management</span>
        </div>
      </div>

      <div className="footer-bottom">
        <p>
          © {new Date().getFullYear()} LegalDocs.
          All rights reserved.
        </p>
      </div>
    </footer>
  );
}

export default Footer;
