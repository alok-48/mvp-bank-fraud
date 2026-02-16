# 📤 **How to Share This MVP with Your Friend**

## **Option 1: Simple Zip File (Easiest)**

### Step 1: Prepare the Project
1. Open File Explorer
2. Navigate to: `Desktop\mvp-bank-fraud`
3. Right-click on the folder
4. Select "Send to" → "Compressed (zipped) folder"
5. This creates `mvp-bank-fraud.zip`

### Step 2: Send to Your Friend
- Email the ZIP file, or
- Share via Google Drive, OneDrive, WhatsApp, etc.

### Step 3: Your Friend's Setup
Your friend should:
1. Extract the ZIP file
2. **On Windows**: Double-click `backend\RUN.bat`
3. **On Mac/Linux**: Follow manual steps below
4. Wait for setup to complete
5. A browser window opens automatically
6. Done! 🎉

---

## **Option 2: GitHub (Professional)**

### Upload to GitHub:
1. Go to https://github.com/new
2. Create repository: `mvp-bank-fraud`
3. Initialize with README
4. Add all files from your project
5. Push to GitHub

### Friend Clones It:
```bash
git clone https://github.com/YOUR_USERNAME/mvp-bank-fraud.git
cd mvp-bank-fraud/backend
```

Then same steps as Option 1 (RUN.bat file)

---

## **Option 3: Manual Instructions for Friend**

Give your friend this step-by-step guide:

### **Requirements:**
- Python 3.8+ installed (from python.org)
- Any modern browser (Chrome, Firefox, Edge)

### **Setup (One-time):**

**Terminal 1 - Start Backend:**
```powershell
cd "path\to\mvp-bank-fraud\backend"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

**Terminal 2 - Open Frontend:**
```powershell
# Navigate to: path\to\mvp-bank-fraud\frontend
# Double-click index.html
```

### **That's it!**

---

## **Files Your Friend Needs**

✅ Must include:
```
mvp-bank-fraud/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt ⭐ IMPORTANT
│   ├── RUN.bat (for Windows)
│   ├── routes/
│   ├── services/
│   └── utils/
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
└── README.md
```

❌ Don't include:
- `venv/` folder (friend will create their own)
- `__pycache__/` folders
- `.pyc` files
- `backend/uploads/*` (will be created automatically)

---

## **Quick Sharing Checklist**

```
□ Create ZIP file of backend/ and frontend/ folders
□ Include requirements.txt
□ Include README.md and QUICKSTART.md
□ Include RUN.bat for Windows users
□ Send to friend

Friend's checklist:
□ Install Python 3.8+
□ Extract ZIP file
□ Double-click RUN.bat (or follow manual steps)
□ Open browser
□ Start using!
```

---

## **If You Use GitHub:**

Create `.gitignore` that includes:
```
venv/
__pycache__/
*.pyc
.DS_Store
backend/uploads/*
```

Push to GitHub, friend can clone:
```
git clone https://github.com/YOU/mvp-bank-fraud.git
cd mvp-bank-fraud/backend
./RUN.bat
```

---

## **Troubleshooting for Your Friend**

| Problem | Solution |
|---------|----------|
| "Python not found" | Install Python, check "Add to PATH" |
| "Permission denied" | Right-click RUN.bat → Run as administrator |
| "Port 5000 in use" | Close other Python programs |
| "Frontend blank" | Make sure backend is running first |
| "Upload fails" | Check file size < 16MB |

---

## **System Requirements for Friend**

- **OS**: Windows 10+, Mac, or Linux
- **Python**: 3.8 or higher
- **Disk Space**: ~500MB
- **RAM**: 2GB minimum
- **Browser**: Modern (Chrome, Firefox, Safari, Edge)

---

## **You're All Set!**

Your friend will be able to:
1. Download/clone the project
2. Run one command (RUN.bat on Windows)
3. Get the full fraud detection system working in minutes

Enjoy showing off your MVP! 🚀
