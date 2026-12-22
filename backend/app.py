# backend/app.py

import os
import uuid
from jinja2 import Environment, FileSystemLoader
from flask import Flask, request, jsonify, render_template
from flask.templating import Template
from flask_migrate import Migrate
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from legalbert import generate_embedding
from classifier import classify_document
from clause_identifier import identify_clauses
from ocr import OCRProcessor
from preprocess import extract_entities
from metadata import generate_metadata
app = Flask(__name__, template_folder='AI-Document-Classification')
CORS(app)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR,"uploads",)
os.makedirs(UPLOAD_FOLDER, exist_ok=True,)
ALLOWED_EXTENSIONS = {".pdf",".png",".jpg",".jpeg",}
app.config["MAX_CONTENT_LENGTH"] = (16 * 1024 * 1024)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)

ocr = OCRProcessor()

class FileData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    file_name = db.Column(db.String(100), unique=False, nullable=False)
    file_path = db.Column(db.String(100), unique=False, nullable=True)
    file_type = db.Column(db.String(100), unique=False, nullable=True)
    file_metadata = db.Column(db.JSON, unique=False, nullable=False)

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


        f = FileData(file_name=original_filename, file_path=filepath, file_type=document_type, file_metadata=metadata)
        db.session.add(f)
        db.session.commit()

        biles = FileData.query.all()
        print([{"id": u.id, "filename": u.file_name, "dType":u.file_type, "metadata":u.file_metadata} for u in biles])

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
@app.route("/documents", methods=["GET", "POST"])
def index():
    files = FileData.query.all()
    if request.method == "GET":
        return jsonify([{"id":u.id,"filename":u.file_name, "dType":u.file_type, "metadata":u.file_metadata} for u in files])
    elif request.method == "POST":
        print(int(request.data) ,'gotcha')
        id = int(request.data)
        data =db.session.get(FileData, id)
        db.session.delete(data)
        db.session.commit()
        return jsonify([{"id":u.id,"filename":u.file_name, "dType":u.file_type, "metadata":u.file_metadata} for u in files])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)