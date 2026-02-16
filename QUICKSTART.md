# Quick Start Guide for Beginners

## ⚡ 5-Minute Setup

If you're completely new to Python and web development, follow these simple steps:

### 1️⃣ Install Python (if not already installed)

1. Go to https://www.python.org/downloads/
2. Download "Windows installer (64-bit)"
3. Run the installer
4. **IMPORTANT**: Check the box "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete

### 2️⃣ Open PowerShell and Navigate to Project

```powershell
# Copy-paste this entire block into PowerShell:

cd Desktop
cd mvp-bank-fraud
dir  # You should see: backend, frontend, README.md
```

### 3️⃣ Set Up Virtual Environment (One-time setup)

```powershell
# Copy-paste this entire block:

python -m venv venv
.\venv\Scripts\Activate.ps1
cd backend
pip install -r requirements.txt
```

⏳ **This takes 2-5 minutes. Don't close the terminal!**

### 4️⃣ Start the Backend Server

```powershell
# The terminal shows: (venv) ...
# If not, run: .\venv\Scripts\Activate.ps1

# Then run:
python app.py
```

✅ **Success!** You'll see:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

**Leave this terminal OPEN!**

### 5️⃣ Open the Frontend in Browser

1. Open File Explorer
2. Navigate to: `Desktop\mvp-bank-fraud\frontend`
3. Right-click `index.html`
4. Select "Open with" → Choose your browser (Chrome/Firefox)

🎉 **You're done! The app is running!**

---

## 🧪 Test It

1. **Find a PDF** (bank statement, salary slip, or any PDF)
2. **Drag and drop** it onto the upload area
3. **Wait** for analysis
4. **View results** with risk score and findings

---

## 🛑 When Done, How to Stop

Press `CTRL+C` in the PowerShell terminal running `python app.py`

---

## ⚠️ Common Mistakes to Avoid

| Mistake | Solution |
|---------|----------|
| "Python not found" | Reinstall Python and check "Add to PATH" |
| Virtual env won't activate | Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| "Port 5000 already in use" | Close other Python programs or use different port |
| Frontend blank page | Make sure backend is running first |
| CORS errors in console | Backend must run on `http://localhost:5000` |

---

## 📱 Next Time You Want to Use It

```powershell
# Terminal 1 - Start Backend
cd Desktop\mvp-bank-fraud\backend
..\venv\Scripts\Activate.ps1
python app.py

# Terminal 2 - Open Frontend
# Navigate to: Desktop\mvp-bank-fraud\frontend\index.html
# Double-click it
```

---

## 🎓 What Each Part Does

| Part | What It Does |
|------|-------------|
| `backend/app.py` | The brain - analyzes documents |
| `backend/services/` | The analysis logic |
| `frontend/index.html` | The pretty interface you see |
| `frontend/js/app.js` | Makes buttons and upload work |
| `venv/` | Python packages - created by you |

---

## ✅ You're All Set!

If everything worked:
- ✅ Python installed and working
- ✅ Backend running on port 5000
- ✅ Frontend accessible in browser
- ✅ Ready to test fraud detection

**Now explore the fraud detection features!**

---

## 🆘 Still Stuck?

1. Check **README.md** → Troubleshooting section
2. Look at terminal error messages carefully
3. Google the error message
4. Most common: Python not in PATH or dependencies not installed

---

Enjoy! 🚀
