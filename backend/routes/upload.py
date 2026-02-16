"""
Upload and Analysis Routes
Handles document upload and fraud detection analysis
"""

from flask import Blueprint, request, jsonify, current_app
import os
import uuid
from werkzeug.utils import secure_filename
from utils.helpers import allowed_file, create_response, format_risk_score
from services.document_analyzer import DocumentAnalyzer

# Create blueprint
upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/upload', methods=['POST'])
def upload_document():
    """
    Upload document for fraud detection analysis
    
    Expected: multipart/form-data with 'file' field
    Returns: analysis result with fraud risk assessment
    """
    
    # Check if file is in request
    if 'file' not in request.files:
        return jsonify(create_response(
            success=False,
            error='No file part in request'
        )), 400
    
    file = request.files['file']
    
    # Check if file has filename
    if file.filename == '':
        return jsonify(create_response(
            success=False,
            error='No selected file'
        )), 400
    
    # Check if file extension is allowed
    if not allowed_file(file.filename):
        return jsonify(create_response(
            success=False,
            error=f'File type not allowed. Allowed: {", ".join(current_app.config["ALLOWED_EXTENSIONS"])}'
        )), 400
    
    try:
        # Create secure filename
        secure_name = secure_filename(file.filename)
        unique_name = f"{uuid.uuid4()}_{secure_name}"
        
        # Save file to upload folder
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_name)
        file.save(filepath)
        
        # Perform fraud detection analysis
        analyzer = DocumentAnalyzer(filepath)
        analysis_result = analyzer.analyze()
        
        # Format response
        response_data = {
            'file_name': secure_name,
            'file_id': unique_name,
            'analysis': analysis_result,
            'risk_score_formatted': format_risk_score(
                analysis_result['document_authenticity_score']
            )
        }
        
        return jsonify(create_response(
            success=True,
            data=response_data,
            message=f"Document analyzed successfully. Risk Level: {analysis_result['fraud_risk_level']}"
        )), 200
    
    except Exception as e:
        return jsonify(create_response(
            success=False,
            error=f"Error analyzing document: {str(e)}"
        )), 500

@upload_bp.route('/analyze', methods=['POST'])
def analyze_document():
    """
    Alternative endpoint to analyze already-uploaded document
    
    Expected JSON: {'file_path': 'path_to_file'}
    """
    data = request.get_json()
    
    if not data or 'file_path' not in data:
        return jsonify(create_response(
            success=False,
            error='Missing file_path in request'
        )), 400
    
    filepath = data['file_path']
    
    # Security check: ensure file is in uploads folder
    if not filepath.startswith(current_app.config['UPLOAD_FOLDER']):
        return jsonify(create_response(
            success=False,
            error='Invalid file path'
        )), 400
    
    if not os.path.exists(filepath):
        return jsonify(create_response(
            success=False,
            error='File not found'
        )), 404
    
    try:
        analyzer = DocumentAnalyzer(filepath)
        analysis_result = analyzer.analyze()
        
        response_data = {
            'file_name': os.path.basename(filepath),
            'analysis': analysis_result,
            'risk_score_formatted': format_risk_score(
                analysis_result['document_authenticity_score']
            )
        }
        
        return jsonify(create_response(
            success=True,
            data=response_data
        )), 200
    
    except Exception as e:
        return jsonify(create_response(
            success=False,
            error=f"Error analyzing document: {str(e)}"
        )), 500
