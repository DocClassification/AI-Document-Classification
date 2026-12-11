import {
  Mail,
  MessageSquare,
  Send,
  ArrowLeft,
} from "lucide-react";

import { Link } from "react-router-dom";
import "./ContactUs.css";

function ContactUs() {
  const handleSubmit = (event) => {
    event.preventDefault();

    alert("Thank you for contacting LegalDocs!");
    event.target.reset();
  };

  return (
    <div className="contact-page">
      <div className="contact-heading">
        <Link to="/" className="back-link">
          <ArrowLeft size={17} />
          Back to Dashboard
        </Link>

        <h1>Contact Us</h1>

        <p>
          Have a question or need assistance?
          We'd be happy to hear from you.
        </p>
      </div>

      <div className="contact-layout">
        <section className="contact-information">
          <div className="contact-info-icon">
            <MessageSquare size={26} />
          </div>

          <h2>Get in Touch</h2>

          <p>
            Have questions about LegalDocs or need help
            with document management? Send us a message.
          </p>

          <div className="contact-detail">
            <Mail size={20} />
            <div>
              <h3>Email</h3>
              <span>Contact through this form</span>
            </div>
          </div>
        </section>

        <section className="contact-form-container">
          <h2>Send Us a Message</h2>

          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="contact-name">Full Name</label>
              <input
                id="contact-name"
                type="text"
                placeholder="Enter your name"
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="contact-email">Email Address</label>
              <input
                id="contact-email"
                type="email"
                placeholder="Enter your email"
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="contact-subject">Subject</label>
              <input
                id="contact-subject"
                type="text"
                placeholder="What is your message about?"
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="contact-message">Message</label>
              <textarea
                id="contact-message"
                rows="5"
                placeholder="Write your message here..."
                required
              />
            </div>

            <button type="submit" className="contact-submit-button">
              <Send size={17} />
              Send Message
            </button>
          </form>
        </section>
      </div>
    </div>
  );
}

export default ContactUs;
