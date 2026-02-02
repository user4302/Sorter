"""
Metadata manager

Integrates metadata extraction with the file discovery process.
"""

from typing import Dict, Any, List, Optional
from pathlib import Path
from datetime import datetime

from .factory import MetadataExtractorFactory


class MetadataManager:
    """Manages metadata extraction for files during the discovery process."""
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the metadata manager.
        
        Args:
            config: Configuration for metadata extraction
        """
        self.config = config or {}
        self.factory = MetadataExtractorFactory(config)
        self.enable_extraction = self.config.get('enable_metadata_extraction', True)
        self.cache = {}  # Simple in-memory cache for metadata
        self.cache_enabled = self.config.get('enable_cache', True)
    
    def enrich_file_info(self, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """Enrich file information with metadata.
        
        Args:
            file_info: File information dictionary from discovery process
            
        Returns:
            Enriched file information with metadata
        """
        if not self.enable_extraction:
            return file_info
        
        file_path = file_info['path'] / file_info['file']
        
        # Check cache first
        cache_key = str(file_path)
        if self.cache_enabled and cache_key in self.cache:
            file_info['metadata'] = self.cache[cache_key]
            return file_info
        
        try:
            # Extract metadata
            metadata = self.factory.extract_metadata(file_path)
            file_info['metadata'] = metadata
            
            # Cache the result
            if self.cache_enabled:
                self.cache[cache_key] = metadata
            
        except Exception as e:
            # Add error information instead of failing
            file_info['metadata'] = {
                'extraction_error': str(e),
                'extracted_at': datetime.now(),
                'file_type': 'unknown'
            }
        
        return file_info
    
    def batch_enrich_files(self, file_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Enrich multiple files with metadata.
        
        Args:
            file_list: List of file information dictionaries
            
        Returns:
            List of enriched file information dictionaries
        """
        if not self.enable_extraction:
            return file_list
        
        enriched_files = []
        
        for file_info in file_list:
            try:
                enriched_file = self.enrich_file_info(file_info)
                enriched_files.append(enriched_file)
            except Exception as e:
                # Add error information but keep the file
                file_info['metadata'] = {
                    'extraction_error': str(e),
                    'extracted_at': datetime.now(),
                    'file_type': 'unknown'
                }
                enriched_files.append(file_info)
        
        return enriched_files
    
    def get_metadata_summary(self, file_list: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get a summary of metadata across all files.
        
        Args:
            file_list: List of file information dictionaries with metadata
            
        Returns:
            Dictionary containing metadata summary
        """
        summary = {
            'total_files': len(file_list),
            'files_with_metadata': 0,
            'files_with_errors': 0,
            'file_types': {},
            'extractors_used': set(),
            'extraction_methods': {}
        }
        
        for file_info in file_list:
            metadata = file_info.get('metadata', {})
            
            if 'extraction_error' in metadata:
                summary['files_with_errors'] += 1
            else:
                summary['files_with_metadata'] += 1
                
                # Count file types
                file_type = metadata.get('file_type', 'unknown')
                summary['file_types'][file_type] = summary['file_types'].get(file_type, 0) + 1
                
                # Count extraction methods
                method = metadata.get('extraction_method', 'unknown')
                summary['extraction_methods'][method] = summary['extraction_methods'].get(method, 0) + 1
                
                # Track extractors used
                if 'available_extractors' in metadata:
                    summary['extractors_used'].update(metadata['available_extractors'])
        
        # Convert set to list for JSON serialization
        summary['extractors_used'] = list(summary['extractors_used'])
        
        return summary
    
    def clear_cache(self):
        """Clear the metadata cache."""
        self.cache.clear()
    
    def get_cache_stats(self) -> Dict[str, Any]:
        """Get cache statistics.
        
        Returns:
            Dictionary containing cache statistics
        """
        return {
            'cache_enabled': self.cache_enabled,
            'cache_size': len(self.cache),
            'cache_memory_estimate': sum(len(str(v)) for v in self.cache.values())  # Rough estimate
        }
    
    def get_available_extractors_info(self) -> Dict[str, Any]:
        """Get information about available extractors.
        
        Returns:
            Dictionary containing extractor information
        """
        return self.factory.get_available_extractors()
    
    def is_metadata_available_for_file(self, file_path: Path) -> bool:
        """Check if metadata extraction is available for a file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            True if metadata extraction is available, False otherwise
        """
        try:
            self.factory.get_extractor(file_path)
            return True
        except ValueError:
            return False
    
    def get_extractor_for_file(self, file_path: Path) -> Optional[str]:
        """Get the name of the extractor that would be used for a file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            Extractor name or None if no suitable extractor
        """
        try:
            extractor = self.factory.get_extractor(file_path)
            return extractor.name
        except ValueError:
            return None


__all__ = ['MetadataManager']
