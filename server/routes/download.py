from flask import Blueprint, send_from_directory, jsonify
import os

download_bp = Blueprint('download', __name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORAGE_FOLDER = os.path.join(BASE_DIR, "outbox")

os.makedirs(STORAGE_FOLDER, exist_ok=True)


@download_bp.route('/files', methods=['GET'])
def list_files():
    files = os.listdir(STORAGE_FOLDER)
    return jsonify({"files": files})


@download_bp.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    return send_from_directory(STORAGE_FOLDER, filename, as_attachment=True)