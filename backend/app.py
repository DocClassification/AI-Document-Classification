# backend/app.py

import os
import uuid
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
from legalbert import generate_embedding
from classifier import classify_document
from clause_identifier import identify_clauses
from ocr import OCRProcessor
from preprocess import extract_entities
from metadata import generate_metadata
app = Flask(__name__)
CORS(app)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR,"uploads",)
os.makedirs(UPLOAD_FOLDER, exist_ok=True,)
ALLOWED_EXTENSIONS = {".pdf",".png",".jpg",".jpeg",}
app.config["MAX_CONTENT_LENGTH"] = (16 * 1024 * 1024)

ocr = OCRProcessor()

def allowed_file(filename):
    extension = os.path.splitext(filename)[1].lower()
    return extension in ALLOWED_EXTENSIONS

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"success": False, "error": "No file provided.",}), 400
    uploaded_file = request.files["file"]

    if uploaded_file.filename == "":
        return jsonify({"success": False, "error": "No file selected.",}), 400

    if not allowed_file(uploaded_file.filename):
        return jsonify({"success": False, "error": "Unsupported file type.",}), 400

    original_filename = secure_filename( uploaded_file.filename)
    extension = os.path.splitext(original_filename)[1].lower()
    stored_filename = f"{uuid.uuid4().hex}{extension}"
    filepath = os.path.join(UPLOAD_FOLDER, stored_filename,)
    uploaded_file.save(filepath)

    try:
        text = ocr.extract_text(filepath)
        if not text or not text.strip():
            return jsonify({"success": False, "error": "Unable to extracted from the document.",}), 422
        entities = extract_entities(text)
        metadata = generate_metadata(original_filename, entities)
        embedding = generate_embedding(text)
        document_type = classify_document(text)
        clause_result = {"clauses": [], "analyzed_characters": 0,"truncated": False,}

        if document_type in ["Contract","Lease"]:
            clause_result = identify_clauses(text)
        return jsonify({
            "success": True,
            "filename": original_filename,
            "preview": text[:400],
            "metadata": metadata,
            "legalbert": True,
            "embedding_size": (embedding.shape[1]),
            "document_type": document_type,
            "classification_method": "rule-based",
            "clauses": clause_result["clauses"],
            "clause_analysis": {
                "analyzed_characters":
                    clause_result["analyzed_characters"],
                "truncated":
                    clause_result["truncated"],
            },
        })

    except Exception as error:
        app.logger.exception("Document procesing failed")
        return jsonify({
            "success": False,
            "error": "Document processing failed.",
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)