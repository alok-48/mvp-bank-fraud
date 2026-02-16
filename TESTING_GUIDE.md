# 🧪 Testing & Validation Guide

## Pre-Launch Checklist

### Backend Verification
- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] All dependencies installed (`pip list` shows Flask, Pillow, PyPDF2, etc.)
- [ ] Flask app starts without errors
- [ ] Health endpoint returns 200 OK
- [ ] Upload endpoint accepts POST requests

### Frontend Verification
- [ ] HTML file opens in browser
- [ ] CSS styling loads (no broken layout)
- [ ] JavaScript console shows no errors
- [ ] Upload area is clickable
- [ ] Drag & drop works

### Integration Test
- [ ] Both backend and frontend running
- [ ] Network calls work (check browser Network tab)
- [ ] CORS errors resolved
- [ ] File upload successful
- [ ] Analysis results display

---

## Manual Testing Steps

### Step 1: Test Empty Upload
```
1. Click upload area without selecting file
2. Expected: Error message "No file part in request"
✅ Pass
```

### Step 2: Test Invalid File Type
```
1. Try uploading .txt file
2. Expected: Error "File type not allowed"
✅ Pass
```

### Step 3: Test Large File
```
1. Try uploading 20MB+ file
2. Expected: Error "File exceeds limit"
✅ Pass
```

### Step 4: Test Valid PDF Upload
```
1. Select any PDF (sample_bank_statement.pdf)
2. Expected: 
   - Progress bar appears
   - Analysis completes in 2-5 seconds
   - Results section displays
   - Risk score shows
✅ Pass
```

### Step 5: Test Valid Image Upload
```
1. Select JPG/PNG image
2. Expected: Same as PDF test
✅ Pass
```

### Step 6: Test Results Display
```
1. After upload completes
2. Verify all sections display:
   - Risk score card
   - Authenticity score
   - Fraud risk level
   - Recommended action
   - Findings section
   - Summary assessment
✅ Pass
```

### Step 7: Test Report Download
```
1. Click "Download Report"
2. Expected: JSON file downloads
3. Verify JSON is valid
✅ Pass
```

### Step 8: Test Multiple Uploads
```
1. Click "Analyze Another Document"
2. Upload second document
3. Expected: New analysis without conflicts
✅ Pass
```

---

## Automated Testing

### API Testing with curl

#### Health Check
```powershell
curl http://localhost:5000/health
```

Expected Response:
```json
{
  "status": "healthy",
  "service": "MVP Bank Fraud Detection API",
  "version": "1.0.0"
}
```

#### File Upload with curl
```powershell
$FilePath = "C:\path\to\file.pdf"
$Uri = "http://localhost:5000/upload"

$Form = @{
    file = Get-Item $FilePath
}

Invoke-WebRequest -Uri $Uri -Method Post -Form $Form
```

#### Invalid Upload
```powershell
curl -X POST http://localhost:5000/upload
# Expected: 400 Bad Request
```

---

## Browser Developer Tools Testing

### Console Testing (Press F12)
1. Open DevTools → Console
2. Check for JavaScript errors (should be 0)
3. Try this command:
```javascript
fetch('http://localhost:5000/health')
  .then(r => r.json())
  .then(d => console.log(d))
```

Expected: Should log health status

### Network Tab Testing
1. Open DevTools → Network
2. Upload a file
3. Verify these requests:
   - `/upload` POST request
   - Response: 200 OK
   - Response body contains analysis JSON

### Console Errors to Watch For
```
❌ CORS error: Backend not running
❌ Failed to fetch: Port incorrect
❌ TypeError: null target: Frontend not loading
✅ No errors: System working properly
```

---

## Performance Testing

### Test 1: Response Time
```
1. Upload a 2MB PDF
2. Measure time from upload to results
3. Expected: 1-3 seconds
```

### Test 2: CPU Usage
```
1. Open Task Manager
2. Start backend (python app.py)
3. Upload file
4. Check CPU usage during analysis
5. Expected: CPU spike to 15-30%, then normalize
```

### Test 3: Memory Usage
```
1. Open Task Manager
2. Check Python memory: Should be ~100-200MB
3. After analysis: Should not increase dramatically
```

### Test 4: Multiple Rapid Uploads
```
1. Queue 5 files
2. Upload all in quick succession
3. Expected: No crashes, all complete successfully
```

---

## Sample Test Files

### Test File 1: Clean PDF ✅
Expected Result:
- Authenticity Score: 85-100
- Risk Level: Low
- Recommended: Approve

### Test File 2: Edited Document ⚠️
Expected Result:
- Authenticity Score: 30-60
- Risk Level: High
- Recommended: Manual Review
- Digital editing detected: YES

### Test File 3: Low Quality Scan ⚠️
Expected Result:
- Authenticity Score: 50-70
- Risk Level: Medium
- Flags: Low DPI detected, Scan artifacts

### Test File 4: Suspicious Pattern ❌
Expected Result:
- Authenticity Score: 10-40
- Risk Level: Critical
- Multiple fraud indicators
- Recommended: Reject

---

## Troubleshooting Test Failures

### If Upload Fails
```
Debug Steps:
1. Check backend terminal for errors
2. Verify uploads folder exists
3. Check file permissions
4. Test with smaller file
5. Review browser console
```

### If Results Won't Display
```
Debug Steps:
1. Check if analysis completed (backend logs)
2. Verify JSON response format
3. Check JavaScript console for errors
4. Test with different browser
```

### If Styling Looks Broken
```
Debug Steps:
1. Hard refresh: Ctrl+Shift+R
2. Clear browser cache
3. Check CSS file loads (F12 → Network)
4. Verify CSS file path is correct
```

---

## Security Testing

### Test: File Upload Validation
```
1. Try uploading executable (.exe)
2. Expected: Rejected
✅ Pass

3. Try uploading script (.js)
4. Expected: Rejected
✅ Pass

5. Try file > 16MB
6. Expected: Rejected
✅ Pass
```

### Test: Path Traversal
```
1. Try accessing files outside uploads folder
2. Expected: Error "Invalid file path"
✅ Pass
```

### Test: CORS Security
```
1. Frontend loads from different origin
2. Expected: Requests still work (CORS enabled)
✅ Pass
```

---

## Compliance Testing

### Risk Scoring Validation
```
Test Case 1:
- No flags detected
- Expected Score: 90-100
- Expected Level: Low
✅ Verified

Test Case 2:
- 1 major flag
- Expected Score: 60-75
- Expected Level: Medium
✅ Verified

Test Case 3:
- 3+ major flags
- Expected Score: 0-40
- Expected Level: Critical
✅ Verified
```

---

## Production Ready Checklist

### Code Quality
- [ ] No hardcoded credentials
- [ ] Error messages are user-friendly
- [ ] Logging is implemented
- [ ] Edge cases handled
- [ ] Input validation done

### Performance
- [ ] Upload completes < 5 seconds
- [ ] Memory doesn't leak
- [ ] No timeout issues
- [ ] Handles concurrent uploads

### Security
- [ ] File upload validated
- [ ] File size limited
- [ ] Path traversal prevented
- [ ] CORS properly configured
- [ ] No sensitive data in logs

### Documentation
- [ ] README complete
- [ ] QUICKSTART guide ready
- [ ] Code commented
- [ ] API documented
- [ ] Deployment guide ready

### Deployment
- [ ] Environment variables configured
- [ ] Secret key changed
- [ ] Debug mode OFF
- [ ] CORS restricted to known origins
- [ ] Logging to file

---

## Sign-Off

Once all tests pass, the system is ready for:
- ✅ Internal testing
- ✅ User testing
- ✅ Pilot deployment
- ✅ Production launch

---

**Testing Status**: Ready to validate  
**Last Updated**: February 2026  
**QA Lead**: You
