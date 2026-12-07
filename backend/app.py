# backend/app.py

from legalbert import generate_embedding

from classifier import classify_document

from flask import (Flask, request, jsonify)

from flask_cors import CORS

import os

from ocr import OCRProcessor

from preprocess import (extract_entities)

from metadata import (generate_metadata)

app = Flask(__name__)

CORS(app)

UPLOAD_FOLDER = "uploads"

(os.makedirs(UPLOAD_FOLDER, exist_ok=True))

ocr = OCRProcessor()


@app.route("/upload", methods=["POST"])
def upload_file():
    uploaded_file = (request.files["file"])
    filepath = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)

    uploaded_file.save(filepath)

    text = ocr.extract_text(filepath)

    entities = extract_entities(text)

    metadata = (generate_metadata(uploaded_file.filename,entities))

    embedding = generate_embedding(text)

    document_type = classify_document(text)

    return jsonify({
        "success": True,
        "filename": uploaded_file.filename,
        "preview": text[:400],
        "metadata": metadata,
        "legalbert": True,
        "embedding_size": embedding.shape[1],
        "document_type": document_type
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)