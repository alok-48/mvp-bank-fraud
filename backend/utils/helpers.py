"""
Helper utilities for the fraud detection system
"""

import os
import json
from config import Config
from datetime import datetime

def allowed_file(filename):
    """Check if uploaded file has allowed extension"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

def get_file_extension(filename):
    """Get file extension"""
    return filename.rsplit('.', 1)[1].lower() if '.' in filename else None

def create_response(success, data=None, message=None, error=None):
    """Create standardized API response"""
    response = {
        'success': success,
        'timestamp': datetime.now().isoformat(),
    }
    if data:
        response['data'] = data
    if message:
        response['message'] = message
    if error:
        response['error'] = error
    return response

def save_analysis_result(analysis_result, filename):
    """Save analysis result to JSON file"""
    try:
        filepath = os.path.join(Config.UPLOAD_FOLDER, f'{filename}_analysis.json')
        with open(filepath, 'w') as f:
            json.dump(analysis_result, f, indent=2)
        return filepath
    except Exception as e:
        print(f"Error saving analysis: {e}")
        return None

def format_risk_score(risk_score):
    """Format risk score with color coding"""
    if risk_score >= 80:
        return {'score': risk_score, 'level': 'Critical', 'color': 'red'}
    elif risk_score >= 60:
        return {'score': risk_score, 'level': 'High', 'color': 'orange'}
    elif risk_score >= 30:
        return {'score': risk_score, 'level': 'Medium', 'color': 'yellow'}
    else:
        return {'score': risk_score, 'level': 'Low', 'color': 'green'}
