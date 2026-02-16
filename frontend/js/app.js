/**
 * MVP Bank Fraud Detection System - Frontend
 * Handles UI interactions and API communication
 */

const API_BASE_URL = 'http://localhost:5000';
let currentAnalysisResult = null;

// ===== DOM Element Caching =====
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const uploadProgress = document.getElementById('uploadProgress');
const progressFill = document.getElementById('progressFill');
const progressText = document.getElementById('progressText');
const resultsSection = document.getElementById('resultsSection');

// ===== Drag & Drop Handlers =====
uploadArea.addEventListener('click', () => fileInput.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFileUpload(files[0]);
    }
});

// ===== File Input Handler =====
fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFileUpload(e.target.files[0]);
    }
});

// ===== Main Upload Function =====
function handleFileUpload(file) {
    // Validate file
    const maxSize = 16 * 1024 * 1024; // 16MB
    if (file.size > maxSize) {
        alert('File size exceeds 16MB limit');
        return;
    }

    const validTypes = ['application/pdf', 'image/jpeg', 'image/png', 'image/bmp', 'image/tiff'];
    if (!validTypes.includes(file.type)) {
        alert('Invalid file type. Please upload PDF or image files only.');
        return;
    }

    // Show progress
    uploadProgress.classList.remove('hidden');
    progressFill.style.width = '0%';
    progressText.textContent = 'Analyzing document...';

    // Simulate progress
    let progress = 0;
    const progressInterval = setInterval(() => {
        progress += Math.random() * 30;
        if (progress > 90) progress = 90;
        progressFill.style.width = progress + '%';
    }, 200);

    // Upload file
    const formData = new FormData();
    formData.append('file', file);

    fetch(`${API_BASE_URL}/upload`, {
        method: 'POST',
        body: formData
    })
        .then(response => {
            clearInterval(progressInterval);
            progressFill.style.width = '100%';
            
            if (!response.ok) {
                return response.json().then(data => {
                    throw new Error(data.error || 'Upload failed');
                });
            }
            return response.json();
        })
        .then(data => {
            if (data.success && data.data) {
                currentAnalysisResult = data.data.analysis;
                displayResults(data.data.analysis);
                
                setTimeout(() => {
                    uploadProgress.classList.add('hidden');
                }, 1000);
            } else {
                throw new Error(data.error || 'Analysis failed');
            }
        })
        .catch(error => {
            clearInterval(progressInterval);
            progressText.textContent = `Error: ${error.message}`;
            setTimeout(() => {
                uploadProgress.classList.add('hidden');
            }, 3000);
            console.error('Upload error:', error);
        });
}

// ===== Display Results =====
function displayResults(analysis) {
    // Show results section
    resultsSection.classList.remove('hidden');
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });

    // Display risk score card
    displayRiskScore(analysis);

    // Display analysis details
    displayAnalysisDetails(analysis);

    // Display findings
    displayFindings(analysis);

    // Display summary
    document.getElementById('summary').textContent = analysis.summary_assessment;
}

// ===== Risk Score Display =====
function displayRiskScore(analysis) {
    const score = analysis.document_authenticity_score;
    const riskLevel = analysis.fraud_risk_level;
    
    let bgClass = 'low';
    if (riskLevel === 'Critical') bgClass = 'critical';
    else if (riskLevel === 'High') bgClass = 'high';
    else if (riskLevel === 'Medium') bgClass = 'medium';

    const riskScoreCard = document.getElementById('riskScoreCard');
    riskScoreCard.className = `risk-score-card ${bgClass}`;
    riskScoreCard.innerHTML = `
        <h3>Document Authenticity Score</h3>
        <div class="risk-score-value">${score}</div>
        <div class="risk-score-label">out of 100</div>
    `;
}

// ===== Analysis Details Display =====
function displayAnalysisDetails(analysis) {
    // Fraud Risk Level
    const riskLevel = analysis.fraud_risk_level;
    let riskBadgeClass = 'low';
    if (riskLevel === 'Critical') riskBadgeClass = 'critical';
    else if (riskLevel === 'High') riskBadgeClass = 'high';
    else if (riskLevel === 'Medium') riskBadgeClass = 'medium';
    
    document.getElementById('fraudRiskLevel').className = `risk-badge ${riskBadgeClass}`;
    document.getElementById('fraudRiskLevel').textContent = riskLevel;

    // Authenticity Score
    const authenticityBar = document.getElementById('authenticityBar');
    authenticityBar.style.width = analysis.document_authenticity_score + '%';
    document.getElementById('authenticityScore').textContent = 
        `${analysis.document_authenticity_score}/100`;

    // Recommended Action
    const action = analysis.recommended_action.toLowerCase();
    let actionClass = 'approve';
    if (action === 'reject') actionClass = 'reject';
    else if (action === 'manual review') actionClass = 'manual';

    document.getElementById('recommendedAction').className = `action-badge ${actionClass}`;
    document.getElementById('recommendedAction').textContent = analysis.recommended_action;
}

// ===== Findings Display =====
function displayFindings(analysis) {
    // Technical Forensic Flags
    const technicalFlags = document.getElementById('technicalFlags');
    const technicalFlagsList = document.getElementById('technicalFlagsList');
    
    if (analysis.technical_forensic_flags && analysis.technical_forensic_flags.length > 0) {
        technicalFlagsList.innerHTML = analysis.technical_forensic_flags
            .map(flag => `<li>${escapeHtml(flag)}</li>`)
            .join('');
        technicalFlags.classList.remove('hidden');
    } else {
        technicalFlags.classList.add('hidden');
    }

    // Behavioral Flags
    const behavioralFlags = document.getElementById('behavioralFlags');
    const behavioralFlagsList = document.getElementById('behavioralFlagsList');
    
    if (analysis.behavioral_flags && analysis.behavioral_flags.length > 0) {
        const flagsHtml = analysis.behavioral_flags
            .map(flag => {
                const desc = typeof flag === 'string' ? flag : flag.description || '';
                return `<li>${escapeHtml(desc)}</li>`;
            })
            .join('');
        behavioralFlagsList.innerHTML = flagsHtml;
        behavioralFlags.classList.remove('hidden');
    } else {
        behavioralFlags.classList.add('hidden');
    }

    // Structural Inconsistencies
    const structuralIssues = document.getElementById('structuralIssues');
    const structuralIssuesList = document.getElementById('structuralIssuesList');
    
    if (analysis.structural_inconsistencies && analysis.structural_inconsistencies.length > 0) {
        structuralIssuesList.innerHTML = analysis.structural_inconsistencies
            .map(issue => `<li>${escapeHtml(issue)}</li>`)
            .join('');
        structuralIssues.classList.remove('hidden');
    } else {
        structuralIssues.classList.add('hidden');
    }

    // Digital Editing
    if (analysis.digital_editing_detected) {
        document.getElementById('editingDetected').classList.remove('hidden');
    } else {
        document.getElementById('editingDetected').classList.add('hidden');
    }

    // Transaction Anomalies
    if (analysis.transaction_anomalies_detected) {
        document.getElementById('transactionAnomalies').classList.remove('hidden');
    } else {
        document.getElementById('transactionAnomalies').classList.add('hidden');
    }
}

// ===== Reset Analysis =====
function resetAnalysis() {
    fileInput.value = '';
    resultsSection.classList.add('hidden');
    uploadProgress.classList.add('hidden');
    currentAnalysisResult = null;

    // Reset upload area
    uploadArea.classList.remove('dragover');
    
    // Scroll back to upload
    uploadArea.scrollIntoView({ behavior: 'smooth' });
}

// ===== Download Report =====
function downloadReport() {
    if (!currentAnalysisResult) {
        alert('No analysis result available');
        return;
    }

    // Create JSON report
    const report = {
        timestamp: new Date().toISOString(),
        analysis: currentAnalysisResult
    };

    // Convert to JSON and download
    const dataStr = JSON.stringify(report, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `fraud_analysis_${Date.now()}.json`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
}

// ===== Utility Functions =====
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// ===== API Health Check =====
window.addEventListener('load', () => {
    fetch(`${API_BASE_URL}/health`)
        .then(response => response.json())
        .then(data => {
            console.log('API Status:', data.status);
        })
        .catch(error => {
            console.warn('Backend not running. Please start the Flask server.');
            console.warn('Run: python backend/app.py');
        });
});
