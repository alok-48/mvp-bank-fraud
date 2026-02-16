"""
Metadata and Document Extraction Service
Analyzes file metadata for signs of tampering
"""

import os
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS
import PyPDF2
import json

class MetadataExtractor:
    """Extract and analyze document metadata"""
    
    @staticmethod
    def extract_image_metadata(filepath):
        """Extract metadata from image files"""
        try:
            image = Image.open(filepath)
            metadata = {
                'format': image.format,
                'size': image.size,
                'mode': image.mode,
                'dpi': image.info.get('dpi', 'Unknown'),
                'is_animated': getattr(image, 'is_animated', False)
            }
            
            # Extract EXIF data if available
            exif_data = MetadataExtractor._extract_exif(image)
            if exif_data:
                metadata['exif'] = exif_data
            
            return metadata
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def _extract_exif(image):
        """Extract EXIF metadata from image"""
        try:
            exif_data = image._getexif()
            if exif_data is None:
                return {}
            
            result = {}
            for tag_id, value in exif_data.items():
                tag_name = TAGS.get(tag_id, tag_id)
                result[tag_name] = str(value)
            return result
        except Exception:
            return {}
    
    @staticmethod
    def extract_pdf_metadata(filepath):
        """Extract metadata from PDF files"""
        try:
            with open(filepath, 'rb') as pdf_file:
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                metadata = {
                    'pages': len(pdf_reader.pages),
                    'info': {}
                }
                
                # Extract document info
                if pdf_reader.metadata:
                    for key, value in pdf_reader.metadata.items():
                        metadata['info'][key] = str(value)
                
                return metadata
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def analyze_file_properties(filepath):
        """Analyze general file properties"""
        try:
            stat_info = os.stat(filepath)
            return {
                'file_size': stat_info.st_size,
                'created_time': datetime.fromtimestamp(stat_info.st_ctime).isoformat(),
                'modified_time': datetime.fromtimestamp(stat_info.st_mtime).isoformat(),
                'accessed_time': datetime.fromtimestamp(stat_info.st_atime).isoformat()
            }
        except Exception as e:
            return {'error': str(e)}
