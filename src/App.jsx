
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Sidebar from "./components/Sidebar";
import Topbar from "./components/Topbar";
import Footer from "./components/Footer";

import Dashboard from "./pages/Dashboard";
import UploadDocuments from "./pages/UploadDocuments";
import DocumentsLibrary from "./pages/DocumentsLibrary";
import ReviewQueue from "./pages/ReviewQueue";
import ContactUs from "./pages/ContactUs";

import "./App.css";

function AppLayout() {
  return (
    <div className="app-layout">
      <Sidebar />

      <div className="main-area">
        <Topbar />

        <main className="page-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/upload" element={<UploadDocuments />} />
            <Route path="/documents" element={<DocumentsLibrary />} />
            <Route path="/review" element={<ReviewQueue />} />
            <Route path="/contact" element={<ContactUs />} />
          </Routes>
        </main>

        <Footer />
      </div>
    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <AppLayout />
    </BrowserRouter>
  );
}

export default App;
