# 🏦 MVP Bank Fraud Detection System

**AI-Powered Financial Document Fraud Detection**

A complete MVP (Minimum Viable Product) system for detecting fraud in bank statements, salary slips, loan documents, and other financial paperwork.

---

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [How It Works](#how-it-works)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

### 🔍 Core Fraud Detection Capabilities

- **File-Level Forensics**: Metadata extraction and analysis
- **Digital Editing Detection**: Identifies signs of manipulation
- **Metadata Tampering Analysis**: Detects suspicious file properties
- **Transaction Behavior Analysis**: Identifies financial anomalies
- **Format Consistency Checks**: Validates structural integrity
- **Comprehensive Risk Scoring**: 0-100 authenticity score

### 📊 Analysis Results

Each document analysis provides:
- **Authenticity Score**: 0-100 (higher = more authentic)
- **Fraud Risk Level**: Low, Medium, High, or Critical
- **Technical Forensic Flags**: Document-level manipulation indicators
- **Behavioral Flags**: Financial behavior anomalies
- **Structural Inconsistencies**: Format and data validation issues
- **Recommended Action**: Approve, Manual Review, or Reject

### 🎯 User Interface

- Modern, intuitive web interface
- Drag-and-drop file upload
- Real-time progress indication
- Beautiful result visualization
- One-click report download

---

## 📁 Project Structure

```
mvp-bank-fraud/
├── backend/
│   ├── app.py                      # Main Flask application
│   ├── config.py                   # Configuration settings
│   ├── requirements.txt            # Python dependencies
│   ├── routes/
│   │   ├── __init__.py
│   │   └── upload.py              # Upload and analysis endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── document_analyzer.py   # Main fraud detection logic
│   │   ├── metadata_extractor.py  # Metadata analysis
│   │   └── transaction_analyzer.py # Financial behavior analysis
│   ├── utils/
│   │   ├── __init__.py
│   │   └── helpers.py             # Helper functions
│   └── uploads/                    # Uploaded files storage
│
├── frontend/
│   ├── index.html                  # Main HTML
│   ├── css/
│   │   └── style.css              # Styling
│   └── js/
│       └── app.js                 # JavaScript logic
│
└── README.md                       # This file
```

---

## 🛠️ Prerequisites

Before you start, ensure you have:

- **Python 3.8 or higher** installed
  - Download from: https://www.python.org/downloads/
  - Make sure to check "Add Python to PATH" during installation

- **pip** (Python package manager) - usually comes with Python
  - Verify: Open PowerShell and run `pip --version`

- **A text editor or IDE** (VS Code, PyCharm, etc.)

- **Modern web browser** (Chrome, Firefox, Edge, Safari)

---

## 📦 Installation

### Step 1: Create Project Directory

```powershell
cd Desktop
mkdir mvp-bank-fraud
cd mvp-bank-fraud
```

### Step 2: Create Python Virtual Environment

It's best practice to use a virtual environment to isolate dependencies:

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\Activate.ps1

# You should see (venv) at the start of your terminal
```

**Note**: If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 3: Install Python Dependencies

```powershell
# Make sure you're in the project root directory with venv activated
cd backend
pip install -r requirements.txt
```

This installs:
- **Flask**: Web framework
- **Flask-CORS**: Cross-Origin Resource Sharing support
- **Pillow**: Image processing
- **PyPDF2**: PDF manipulation
- **OpenCV**: Computer vision
- **NumPy & Pandas**: Data analysis

⏱️ This may take 2-5 minutes depending on internet speed.

### Step 4: Verify Installation

```powershell
python -m pip list
```

You should see all packages listed.

---

## ▶️ Running the Application

### Method 1: Run Both Server and UI (Recommended for Beginners)

**Terminal 1 - Start Backend Server:**

```powershell
# Navigate to backend folder
cd "C:\Users\alok sharma\Desktop\mvp-bank-fraud\backend"

# Activate virtual environment if not already active
..\venv\Scripts\Activate.ps1

# Run Flask app
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

**Terminal 2 - Open Frontend UI:**

```powershell
# In a new PowerShell window
cd "C:\Users\alok sharma\Desktop\mvp-bank-fraud\frontend"

# Open in browser
start index.html

# Or manually open: 
# File → Open File → navigate to index.html
```

### Method 2: Using Python's Built-in Server (Alternative)

If you want to serve the frontend with Python:

```powershell
# In frontend directory
python -m http.server 8000

# Then visit: http://localhost:8000
```

---

## 🔌 API Documentation

### Base URL
```
http://localhost:5000
```

### Health Check

**Endpoint**: `GET /health`

**Response**:
```json
{
  "status": "healthy",
  "service": "MVP Bank Fraud Detection API",
  "version": "1.0.0"
}
```

### Upload & Analyze Document

**Endpoint**: `POST /upload`

**Request**:
- Content-Type: `multipart/form-data`
- Body: `file` parameter containing the document

**Response** (Success - 200):
```json
{
  "success": true,
  "data": {
    "file_name": "bank_statement.pdf",
    "analysis": {
      "document_authenticity_score": 85,
      "fraud_risk_level": "Low",
      "digital_editing_detected": false,
      "recommended_action": "Approve",
      "summary_assessment": "..."
    }
  }
}
```

**Response** (Error - 400/500):
```json
{
  "success": false,
  "error": "File type not allowed"
}
```

### Supported File Types

- **PDF**: `.pdf`
- **Images**: `.jpg`, `.jpeg`, `.png`, `.tiff`, `.bmp`
- **Max Size**: 16 MB

---

## 🧠 How It Works

### 1. **File Forensics Analysis**
   - Extracts file metadata (creation date, size, format)
   - Checks for suspicious patterns
   - Analyzes DPI and resolution (for images)

### 2. **Metadata Extraction**
   - PDF: Checks creation date, producer, modification history
   - Images: Extracts EXIF data, checks for editing software
   - Detects signs of document manipulation

### 3. **Digital Editing Detection**
   - Identifies editing software usage (Photoshop, GIMP, etc.)
   - Checks for compression artifacts
   - Analyzes pixel-level anomalies

### 4. **Transaction Analysis** (Sample)
   - Detects sudden high-value deposits
   - Identifies structuring patterns
   - Flags circular fund movements
   - Checks for artificial balance inflation

### 5. **Risk Scoring**
   - Calculates comprehensive fraud score
   - Maximum 100 points for authenticity
   - Deducts points for each flag/anomaly
   - Returns actionable recommendation

---

## 📊 Risk Score Interpretation

| Score | Level | Recommendation |
|-------|-------|-----------------|
| 80-100 | Low | ✅ Approve |
| 60-80 | Medium | ⚠️ Manual Review |
| 30-60 | High | ⚠️ Manual Review |
| 0-30 | Critical | ❌ Reject |

---

## 🔧 Customization

### Change Port

Edit `backend/app.py`: Line 46
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change 5000 to your port
```

### Adjust File Size Limit

Edit `backend/config.py`: Line 8
```python
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # Change 16 to desired size in MB
```

### Add More File Types

Edit `backend/config.py`: Line 9
```python
ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png', 'tiff', 'bmp', 'docx'}
```

---

## 🐛 Troubleshooting

### Issue: "Module not found" error

**Solution:**
```powershell
# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Reinstall requirements
pip install -r requirements.txt
```

### Issue: Port 5000 already in use

**Solution:**
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (replace PID with the number found)
taskkill /PID <PID> /F

# Or change port in app.py
```

### Issue: CORS error in browser console

**Solution:**
- Backend must be running on `http://localhost:5000`
- Frontend must access it via the same URL
- Ensure Flask-CORS is installed: `pip install Flask-CORS`

### Issue: File upload fails

**Solution:**
1. Check file size (max 16MB)
2. Verify file format is supported
3. Check browser console for detailed error
4. Ensure uploads folder exists and is writable

### Issue: Frontend won't load

**Solution:**
```powershell
# If using http.server:
python -m http.server 8000

# Then visit: http://localhost:8000
# If using direct file:
start index.html  # Windows
open index.html   # Mac
```

---

## 📚 Next Steps & Improvements

For production deployment, consider:

1. **Enhanced OCR**: Integrate Tesseract for document text extraction
2. **ML Models**: Add machine learning for pattern detection
3. **Database**: Store analysis history
4. **Authentication**: Add user login system
5. **Admin Dashboard**: Monitor all analyses
6. **Batch Processing**: Process multiple documents
7. **Report Generation**: PDF/Excel reports
8. **Mobile App**: React Native mobile support

---

## 📝 Sample Test Files

To test the system:

1. **Bank Statement**: Download a sample PDF from your bank
2. **Salary Slip**: Create a simple document
3. **Screenshot**: Take a screenshot of Excel data and upload as image
4. **Mixed Format**: Try both PDF and image formats

---

## 💡 Tips & Best Practices

- **Start Small**: Test with 2-3 documents first
- **Monitor Logs**: Check backend console for detailed analysis info
- **Save Results**: Download JSON reports for audit trail
- **Batch Testing**: Use multiple files to understand patterns
- **Keep Backend Running**: Don't close terminal with Flask server

---

## 📞 Support

For issues or questions:

1. Check the **Troubleshooting** section
2. Review **API Documentation**
3. Check browser console (F12) for errors
4. Check Python terminal for backend errors

---

## 📄 License

This MVP is for educational and authorized use only.

---

## ✅ Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Backend running (`python app.py`)
- [ ] Frontend accessible (`index.html` in browser)
- [ ] Test upload successful
- [ ] Analysis results displaying

**Congratulations! Your fraud detection system is ready! 🎉**

---

**Last Updated**: February 2026  
**Version**: 1.0.0 MVP
