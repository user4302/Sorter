"""
Base metadata extractor interface

Defines the abstract base class that all metadata extractors must implement.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from pathlib import Path


class MetadataExtractor(ABC):
    """Abstract base class for metadata extractors.
    
    All metadata extractors must inherit from this class and implement
    the required methods to extract metadata from specific file types.
    """
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the metadata extractor with configuration.
        
        Args:
            config: Dictionary of configuration options specific to the extractor
        """
        self.config = config or {}
    
    @abstractmethod
    def can_extract(self, file_path: Path) -> bool:
        """Check if this extractor can handle the given file.
        
        Args:
            file_path: Path to the file to check
            
        Returns:
            True if this extractor can handle the file, False otherwise
        """
        pass
    
    @abstractmethod
    def extract_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from the given file.
        
        Args:
            file_path: Path to the file to extract metadata from
            
        Returns:
            Dictionary containing extracted metadata
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Return the human-readable name of this extractor."""
        pass
    
    @property
    @abstractmethod
    def supported_extensions(self) -> list:
        """Return list of supported file extensions."""
        pass
    
    @property
    @abstractmethod
    def priority(self) -> int:
        """Return priority for this extractor (lower number = higher priority)."""
        pass
    
    def is_available(self) -> bool:
        """Check if required dependencies are available.
        
        Returns:
            True if dependencies are available, False otherwise
        """
        return True
    
    def get_dependency_info(self) -> Dict[str, str]:
        """Get information about required dependencies.
        
        Returns:
            Dictionary mapping dependency names to descriptions
        """
        return {}


__all__ = ['MetadataExtractor']
