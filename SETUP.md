# MVPs Bank Fraud Detection System - Setup Guide

## Initial Setup

1. **Install Python 3.8+** from python.org
   - Check "Add Python to PATH" during installation

2. **Clone/Download this repository**

3. **Navigate to project directory**
   ```bash
   cd mvp-bank-fraud
   ```

4. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

5. **Activate virtual environment**
   - Windows: `.\venv\Scripts\Activate.ps1`
   - Mac/Linux: `source venv/bin/activate`

6. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

## Running the Application

### Terminal 1 - Backend Server:
```bash
cd backend
python app.py
```
Server runs on: http://localhost:5000

### Terminal 2 - Frontend UI:
```bash
# Navigate to frontend folder and open index.html in browser
# Or use Python server:
python -m http.server 8000
```
UI runs on: http://localhost:8000

## Features

- 🔍 Digital editing detection
- 📊 Transaction anomaly analysis
- 📄 Metadata tampering detection
- 🎯 Comprehensive fraud risk scoring
- 💾 JSON report download

## API Endpoints

- `GET /health` - Health check
- `POST /upload` - Upload and analyze document
- `POST /analyze` - Analyze specific file

## Supported File Types

- PDF documents
- JPG/JPEG images
- PNG images
- TIFF images
- BMP images
- Maximum: 16MB per file

## Troubleshooting

1. **Port already in use**: Change port in app.py or kill process
2. **Module not found**: Ensure virtual environment is activated
3. **CORS errors**: Make sure backend is running first
4. **File upload fails**: Check file size and format

## Next Steps

- Test with sample bank statements
- Customize fraud detection rules in services/
- Add database for result storage
- Implement authentication
- Deploy to production server

Enjoy! 🎉
