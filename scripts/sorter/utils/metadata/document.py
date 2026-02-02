"""
Document metadata extractor

Extracts metadata from document files including author, title, creation date, and other properties.
"""

import os
import subprocess
from typing import Dict, Any, Optional
from pathlib import Path
from datetime import datetime

from .base import MetadataExtractor


class DocumentMetadataExtractor(MetadataExtractor):
    """Extracts metadata from document files."""
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the document metadata extractor.
        
        Args:
            config: Configuration options for document extraction
        """
        super().__init__(config)
        self._python_docx_available = self._check_python_docx_availability()
        self._pypdf_available = self._check_pypdf_availability()
        self._msoffcrypto_available = self._check_msoffcrypto_availability()
    
    def _check_python_docx_availability(self) -> bool:
        """Check if python-docx is available."""
        try:
            import docx
            return True
        except ImportError:
            return False
    
    def _check_pypdf_availability(self) -> bool:
        """Check if pypdf is available."""
        try:
            import pypdf
            return True
        except ImportError:
            return False
    
    def _check_msoffcrypto_availability(self) -> bool:
        """Check if msoffcrypto-tool is available."""
        try:
            import msoffcrypto
            return True
        except ImportError:
            return False
    
    def can_extract(self, file_path: Path) -> bool:
        """Check if this extractor can handle the given file.
        
        Args:
            file_path: Path to the file to check
            
        Returns:
            True if this extractor can handle the file, False otherwise
        """
        return file_path.suffix.lower() in self.supported_extensions
    
    def extract_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from the given document file.
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Dictionary containing extracted metadata
        """
        metadata = {
            'file_type': 'document',
            'extracted_at': datetime.now(),
            'extraction_method': 'basic'
        }
        
        # Basic file metadata
        try:
            stat = file_path.stat()
            metadata.update({
                'file_size': stat.st_size,
                'file_extension': file_path.suffix.lower(),
                'modification_time': datetime.fromtimestamp(stat.st_mtime),
                'creation_time': datetime.fromtimestamp(stat.st_ctime)
            })
        except (OSError, AttributeError) as e:
            metadata['file_error'] = str(e)
        
        # Enhanced metadata based on file type
        file_ext = file_path.suffix.lower()
        
        if file_ext in ['.docx', '.doc'] and self._python_docx_available:
            try:
                docx_data = self._extract_docx_metadata(file_path)
                if docx_data:
                    metadata.update(docx_data)
                    metadata['extraction_method'] = 'python-docx'
            except Exception as e:
                metadata['docx_error'] = str(e)
        
        elif file_ext in ['.pdf'] and self._pypdf_available:
            try:
                pdf_data = self._extract_pdf_metadata(file_path)
                if pdf_data:
                    metadata.update(pdf_data)
                    metadata['extraction_method'] = 'pypdf'
            except Exception as e:
                metadata['pdf_error'] = str(e)
        
        elif file_ext in ['.txt']:
            try:
                txt_data = self._extract_txt_metadata(file_path)
                if txt_data:
                    metadata.update(txt_data)
                    metadata['extraction_method'] = 'text_analysis'
            except Exception as e:
                metadata['txt_error'] = str(e)
        
        return metadata
    
    def _extract_docx_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from DOCX files.
        
        Args:
            file_path: Path to the DOCX file
            
        Returns:
            Dictionary containing DOCX metadata
        """
        import docx
        
        metadata = {}
        
        try:
            doc = docx.Document(str(file_path))
            
            # Extract core properties
            core_props = doc.core_properties
            
            if core_props.title:
                metadata['title'] = core_props.title
            
            if core_props.author:
                metadata['author'] = core_props.author
            
            if core_props.subject:
                metadata['subject'] = core_props.subject
            
            if core_props.keywords:
                metadata['keywords'] = core_props.keywords
            
            if core_props.comments:
                metadata['comments'] = core_props.comments
            
            if core_props.category:
                metadata['category'] = core_props.category
            
            if core_props.created:
                metadata['created'] = core_props.created
            
            if core_props.modified:
                metadata['modified'] = core_props.modified
            
            if core_props.last_modified_by:
                metadata['last_modified_by'] = core_props.last_modified_by
            
            if core_props.revision:
                metadata['revision'] = core_props.revision
            
            # Extract document statistics
            metadata['paragraph_count'] = len(doc.paragraphs)
            metadata['word_count'] = self._count_docx_words(doc)
            metadata['character_count'] = self._count_docx_characters(doc)
            
            # Extract text content for analysis
            text_content = '\n'.join([paragraph.text for paragraph in doc.paragraphs])
            if text_content.strip():
                metadata['text_length'] = len(text_content)
                metadata['has_content'] = True
                
                # Basic text analysis
                metadata.update(self._analyze_text_content(text_content))
            else:
                metadata['has_content'] = False
            
        except Exception:
            pass
        
        return metadata
    
    def _extract_pdf_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from PDF files.
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Dictionary containing PDF metadata
        """
        import pypdf
        
        metadata = {}
        
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = pypdf.PdfReader(file)
                
                # Extract basic PDF info
                if pdf_reader.metadata:
                    pdf_metadata = pdf_reader.metadata
                    
                    if pdf_metadata.get('/Title'):
                        metadata['title'] = pdf_metadata['/Title']
                    
                    if pdf_metadata.get('/Author'):
                        metadata['author'] = pdf_metadata['/Author']
                    
                    if pdf_metadata.get('/Subject'):
                        metadata['subject'] = pdf_metadata['/Subject']
                    
                    if pdf_metadata.get('/Keywords'):
                        metadata['keywords'] = pdf_metadata['/Keywords']
                    
                    if pdf_metadata.get('/Creator'):
                        metadata['creator'] = pdf_metadata['/Creator']
                    
                    if pdf_metadata.get('/Producer'):
                        metadata['producer'] = pdf_metadata['/Producer']
                    
                    if pdf_metadata.get('/CreationDate'):
                        metadata['created'] = pdf_metadata['/CreationDate']
                    
                    if pdf_metadata.get('/ModDate'):
                        metadata['modified'] = pdf_metadata['/ModDate']
                
                # Extract document statistics
                metadata['page_count'] = len(pdf_reader.pages)
                
                # Extract text content for analysis
                text_content = ""
                try:
                    for page in pdf_reader.pages:
                        text_content += page.extract_text() + "\n"
                except Exception:
                    pass
                
                if text_content.strip():
                    metadata['text_length'] = len(text_content)
                    metadata['has_content'] = True
                    metadata['word_count'] = len(text_content.split())
                    metadata['character_count'] = len(text_content)
                    
                    # Basic text analysis
                    metadata.update(self._analyze_text_content(text_content))
                else:
                    metadata['has_content'] = False
                
        except Exception:
            pass
        
        return metadata
    
    def _extract_txt_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from plain text files.
        
        Args:
            file_path: Path to the text file
            
        Returns:
            Dictionary containing text file metadata
        """
        metadata = {}
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
            
            if content.strip():
                metadata['has_content'] = True
                metadata['text_length'] = len(content)
                metadata['word_count'] = len(content.split())
                metadata['character_count'] = len(content)
                metadata['line_count'] = len(content.splitlines())
                
                # Basic text analysis
                metadata.update(self._analyze_text_content(content))
                
                # Try to extract title from first line
                first_line = content.splitlines()[0].strip()
                if len(first_line) < 100 and first_line:
                    metadata['potential_title'] = first_line
            else:
                metadata['has_content'] = False
        
        except Exception:
            pass
        
        return metadata
    
    def _analyze_text_content(self, text: str) -> Dict[str, Any]:
        """Analyze text content for basic statistics.
        
        Args:
            text: Text content to analyze
            
        Returns:
            Dictionary containing text analysis results
        """
        analysis = {}
        
        try:
            # Basic statistics
            words = text.split()
            sentences = text.split('.')
            
            analysis['average_word_length'] = sum(len(word) for word in words) / len(words) if words else 0
            analysis['average_sentence_length'] = sum(len(sent.split()) for sent in sentences if sent.strip()) / len([s for s in sentences if s.strip()]) if sentences else 0
            
            # Language detection (very basic)
            common_english_words = ['the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by']
            word_count = len(words)
            english_word_count = sum(1 for word in words if word.lower() in common_english_words)
            
            if word_count > 0:
                english_ratio = english_word_count / word_count
                analysis['likely_english'] = english_ratio > 0.05  # 5% threshold
            else:
                analysis['likely_english'] = False
            
        except Exception:
            pass
        
        return analysis
    
    def _count_docx_words(self, doc) -> int:
        """Count words in a DOCX document.
        
        Args:
            doc: python-docx Document object
            
        Returns:
            Word count
        """
        try:
            return sum(len(paragraph.text.split()) for paragraph in doc.paragraphs)
        except Exception:
            return 0
    
    def _count_docx_characters(self, doc) -> int:
        """Count characters in a DOCX document.
        
        Args:
            doc: python-docx Document object
            
        Returns:
            Character count
        """
        try:
            return sum(len(paragraph.text) for paragraph in doc.paragraphs)
        except Exception:
            return 0
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this extractor."""
        return "Document Metadata"
    
    @property
    def supported_extensions(self) -> list:
        """Return list of supported document file extensions."""
        return ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx']
    
    @property
    def priority(self) -> int:
        """Return priority for this extractor."""
        return 4  # Lower priority for documents
    
    def is_available(self) -> bool:
        """Check if any document extraction method is available."""
        return True  # Basic text analysis is always available
    
    def get_dependency_info(self) -> Dict[str, str]:
        """Get information about required dependencies."""
        info = {}
        if not self._python_docx_available:
            info['python-docx'] = "For Microsoft Word document metadata extraction"
        if not self._pypdf_available:
            info['pypdf'] = "For PDF document metadata extraction"
        if not self._msoffcrypto_available:
            info['msoffcrypto-tool'] = "For encrypted Office document handling"
        return info


__all__ = ['DocumentMetadataExtractor']
