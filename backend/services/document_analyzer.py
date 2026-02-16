"""
Document Analyzer Service
Main service for comprehensive fraud detection
"""

import os
import json
from utils.helpers import format_risk_score
from services.metadata_extractor import MetadataExtractor
from services.transaction_analyzer import TransactionAnalyzer

class DocumentAnalyzer:
    """Main document analyzer for fraud detection"""
    
    def __init__(self, filepath):
        self.filepath = filepath
        self.filename = os.path.basename(filepath)
        self.file_extension = os.path.splitext(filepath)[1].lower()
        
        # Initialize risk counters
        self.risk_score = 0
        self.findings = []
        self.analysis_result = {}
    
    def analyze(self):
        """Perform comprehensive fraud detection analysis"""
        
        # Initialize result structure
        self.analysis_result = {
            'document_authenticity_score': 100,  # Starts at 100, deducted for each flag
            'fraud_risk_level': 'Low',
            'layering_detected_probability': 0,
            'digital_editing_detected': False,
            'metadata_tampering': False,
            'transaction_anomalies_detected': False,
            'structural_inconsistencies': [],
            'behavioral_flags': [],
            'technical_forensic_flags': [],
            'summary_assessment': '',
            'recommended_action': 'Approve'
        }
        
        # Stage 1: File-level forensics
        self._perform_file_forensics()
        
        # Stage 2: Metadata analysis
        self._analyze_metadata()
        
        # Stage 3: Format consistency
        self._check_format_consistency()
        
        # Stage 4: Transaction analysis (if we have transaction data)
        self._analyze_transactions()
        
        # Calculate final scores
        self._calculate_final_scores()
        
        return self.analysis_result
    
    def _perform_file_forensics(self):
        """Stage 1: File-level forensic analysis"""
        file_forensics = {
            'file_metadata': MetadataExtractor.analyze_file_properties(self.filepath),
            'suspicious_patterns': []
        }
        
        # Check for metadata indicators
        file_size = file_forensics['file_metadata'].get('file_size', 0)
        
        # Very small or suspiciously sized files
        if file_size < 1024:  # Less than 1KB
            file_forensics['suspicious_patterns'].append('Suspiciously small file size')
            self.risk_score += 10
        
        # Check file extension
        if self.file_extension in ['.pdf']:
            # Try PDF metadata analysis
            pdf_meta = MetadataExtractor.extract_pdf_metadata(self.filepath)
            if pdf_meta and 'error' not in pdf_meta:
                file_forensics['pdf_analysis'] = pdf_meta
        
        elif self.file_extension in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']:
            # Image metadata analysis
            img_meta = MetadataExtractor.extract_image_metadata(self.filepath)
            if img_meta and 'error' not in img_meta:
                file_forensics['image_analysis'] = img_meta
                
                # Check for suspicious DPI (poor quality scans often have lower DPI)
                dpi = img_meta.get('dpi', (0, 0))
                if isinstance(dpi, tuple) and dpi[0] < 150:
                    file_forensics['suspicious_patterns'].append('Low resolution (potential poor quality scan)')
                    self.risk_score += 15
        
        if file_forensics['suspicious_patterns']:
            self.analysis_result['technical_forensic_flags'].extend(file_forensics['suspicious_patterns'])
    
    def _analyze_metadata(self):
        """Stage 2: Analyze document metadata for tampering signs"""
        
        if self.file_extension == '.pdf':
            pdf_meta = MetadataExtractor.extract_pdf_metadata(self.filepath)
            
            if pdf_meta and 'error' not in pdf_meta:
                # Check if PDF creation date is recent but claims to be old
                info = pdf_meta.get('info', {})
                if '/CreationDate' in info:
                    self.analysis_result['technical_forensic_flags'].append(
                        'PDF creation date found - verify against statement period'
                    )
                
                # Check for editing history
                if '/Producer' in info:
                    producer = info.get('/Producer', '')
                    if any(editor in producer for editor in ['Photoshop', 'GIMP', 'Illustrator', 'Acrobat']):
                        self.analysis_result['digital_editing_detected'] = True
                        self.analysis_result['technical_forensic_flags'].append(
                            f'Document edited in {producer}'
                        )
                        self.risk_score += 25
        
        elif self.file_extension in ['.jpg', '.jpeg', '.png']:
            img_meta = MetadataExtractor.extract_image_metadata(self.filepath)
            
            if img_meta and 'error' not in img_meta:
                exif = img_meta.get('exif', {})
                
                # Check for edited image markers
                if 'Software' in exif:
                    software = exif.get('Software', '')
                    if any(editor in software for editor in ['Photoshop', 'GIMP', 'paint.net']):
                        self.analysis_result['digital_editing_detected'] = True
                        self.analysis_result['technical_forensic_flags'].append(
                            f'Image edited with {software}'
                        )
                        self.risk_score += 25
    
    def _check_format_consistency(self):
        """Stage 3: Check structural consistency"""
        # This would typically parse document content
        # For MVP, we add placeholder checks
        
        consistency_checks = {
            'font_uniformity': 'Not analyzed in MVP',
            'column_alignment': 'Sample check: Document appears consistent',
            'page_numbering': 'Manual verification recommended'
        }
        
        self.analysis_result['structural_inconsistencies'].append(
            'Full structural analysis requires OCR/document parsing - recommended for production'
        )
    
    def _analyze_transactions(self):
        """Stage 4: Analyze transaction patterns"""
        # In production, this would parse actual transaction data
        # For MVP demo, we create sample analysis
        
        ta = TransactionAnalyzer()
        
        # Sample transactions for demonstration
        sample_transactions = [
            {'date': '2024-01-05', 'amount': 50000, 'type': 'credit'},
            {'date': '2024-01-10', 'amount': 5000, 'type': 'debit'},
            {'date': '2024-02-01', 'amount': 100000, 'type': 'credit'},
            {'date': '2024-02-02', 'amount': 95000, 'type': 'debit'},
        ]
        
        analysis = ta.analyze_transaction_pattern(sample_transactions)
        
        if analysis['flags'] or analysis['anomalies']:
            self.analysis_result['transaction_anomalies_detected'] = True
            self.analysis_result['behavioral_flags'].extend(analysis['flags'])
            self.analysis_result['structural_inconsistencies'].extend(
                [str(a) for a in analysis['anomalies']]
            )
            self.risk_score += analysis['risk_score']
    
    def _calculate_final_scores(self):
        """Calculate final fraud risk assessment"""
        
        # Calculate authenticity score (100 - risk_score)
        self.analysis_result['document_authenticity_score'] = max(0, 100 - self.risk_score)
        
        # Determine fraud risk level
        if self.risk_score >= 80:
            self.analysis_result['fraud_risk_level'] = 'Critical'
            self.analysis_result['recommended_action'] = 'Reject'
        elif self.risk_score >= 60:
            self.analysis_result['fraud_risk_level'] = 'High'
            self.analysis_result['recommended_action'] = 'Manual Review'
        elif self.risk_score >= 30:
            self.analysis_result['fraud_risk_level'] = 'Medium'
            self.analysis_result['recommended_action'] = 'Manual Review'
        else:
            self.analysis_result['fraud_risk_level'] = 'Low'
            self.analysis_result['recommended_action'] = 'Approve'
        
        # Set layering probability based on findings
        if any('scan' in str(f).lower() for f in self.analysis_result['technical_forensic_flags']):
            self.analysis_result['layering_detected_probability'] = 65
        
        # Generate summary
        self._generate_summary()
    
    def _generate_summary(self):
        """Generate human-readable summary assessment"""
        
        summary_parts = [
            f"Document authenticity score: {self.analysis_result['document_authenticity_score']}/100",
            f"Fraud risk level: {self.analysis_result['fraud_risk_level']}"
        ]
        
        if self.analysis_result['digital_editing_detected']:
            summary_parts.append("⚠️ Digital editing detected")
        
        if self.analysis_result['transaction_anomalies_detected']:
            summary_parts.append("⚠️ Behavioral transaction anomalies detected")
        
        if len(self.analysis_result['technical_forensic_flags']) > 0:
            summary_parts.append(f"Found {len(self.analysis_result['technical_forensic_flags'])} technical flags")
        
        summary_parts.append(
            f"Recommended action: {self.analysis_result['recommended_action']}"
        )
        
        self.analysis_result['summary_assessment'] = ". ".join(summary_parts) + "."
