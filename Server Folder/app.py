import os
import hashlib
import random
import string
from flask import Flask, send_file, jsonify

app = Flask(__name__)

SERVERDATA_DIR = "/serverdata"
FILE_PATH = os.path.join(SERVERDATA_DIR, "random.txt")

def create_random_file():
    if not os.path.exists(SERVERDATA_DIR):
        os.makedirs(SERVERDATA_DIR)

    # Generate 1KB (1024 bytes) random text
    random_text = ''.join(
        random.choices(string.ascii_letters + string.digits, k=1024)
    )

    with open(FILE_PATH, "w") as f:
        f.write(random_text)

def calculate_checksum():
    sha256 = hashlib.sha256()
    with open(FILE_PATH, "rb") as f:
        sha256.update(f.read())
    return sha256.hexdigest()

@app.route("/generate", methods=["GET"])
def generate_file():
    create_random_file()
    checksum = calculate_checksum()

    return jsonify({
        "message": "File generated successfully",
        "filename": "random.txt",
        "checksum": checksum
    })

@app.route("/download", methods=["GET"])
def download_file():
    checksum = calculate_checksum()
    return send_file(FILE_PATH, as_attachment=True), 200, {
        "X-Checksum-SHA256": checksum
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
