"""
Metadata extractor factory

Creates and manages metadata extractor instances.
"""

from typing import Dict, Type, Any, List
from pathlib import Path

from .base import MetadataExtractor
from .image import ImageMetadataExtractor
from .video import VideoMetadataExtractor
from .audio import AudioMetadataExtractor
from .document import DocumentMetadataExtractor


class MetadataExtractorFactory:
    """Factory class for creating metadata extractor instances."""
    
    _extractors: Dict[str, Type[MetadataExtractor]] = {
        'image': ImageMetadataExtractor,
        'video': VideoMetadataExtractor,
        'audio': AudioMetadataExtractor,
        'document': DocumentMetadataExtractor,
    }
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the factory with configuration.
        
        Args:
            config: Global configuration for extractors
        """
        self.config = config or {}
        self._extractor_instances: Dict[str, MetadataExtractor] = {}
    
    def get_extractor(self, file_path: Path) -> MetadataExtractor:
        """Get the appropriate extractor for a file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            Metadata extractor instance
            
        Raises:
            ValueError: If no suitable extractor is found
        """
        file_ext = file_path.suffix.lower()
        
        # Find the first extractor that can handle this file
        for extractor_name, extractor_class in self._extractors.items():
            if extractor_name not in self._extractor_instances:
                # Create instance with merged config
                extractor_config = self.config.get(extractor_name, {})
                self._extractor_instances[extractor_name] = extractor_class(extractor_config)
            
            extractor = self._extractor_instances[extractor_name]
            if extractor.can_extract(file_path):
                return extractor
        
        raise ValueError(f"No extractor available for file: {file_path}")
    
    def extract_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from a file using the appropriate extractor.
        
        Args:
            file_path: Path to the file
            
        Returns:
            Dictionary containing extracted metadata
        """
        extractor = self.get_extractor(file_path)
        return extractor.extract_metadata(file_path)
    
    @classmethod
    def create_extractor(cls, extractor_name: str, config: Dict[str, Any] = None) -> MetadataExtractor:
        """Create a specific metadata extractor instance.
        
        Args:
            extractor_name: Name of the extractor to create
            config: Configuration dictionary for the extractor
            
        Returns:
            Extractor instance
            
        Raises:
            ValueError: If extractor_name is not supported
        """
        if extractor_name not in cls._extractors:
            available_extractors = ', '.join(cls._extractors.keys())
            raise ValueError(f"Unknown extractor '{extractor_name}'. Available extractors: {available_extractors}")
        
        extractor_class = cls._extractors[extractor_name]
        return extractor_class(config or {})
    
    @classmethod
    def get_available_extractors(cls) -> Dict[str, Dict[str, Any]]:
        """Get information about all available extractors.
        
        Returns:
            Dictionary mapping extractor names to their info
        """
        extractors = {}
        for name, extractor_class in cls._extractors.items():
            # Create a temporary instance to get properties
            temp_instance = extractor_class()
            
            extractors[name] = {
                'name': temp_instance.name,
                'supported_extensions': temp_instance.supported_extensions,
                'priority': temp_instance.priority,
                'is_available': temp_instance.is_available(),
                'dependencies': temp_instance.get_dependency_info()
            }
        
        return extractors
    
    @classmethod
    def register_extractor(cls, name: str, extractor_class: Type[MetadataExtractor]) -> None:
        """Register a new extractor.
        
        Args:
            name: Extractor name
            extractor_class: Extractor class to register
        """
        if not issubclass(extractor_class, MetadataExtractor):
            raise ValueError(f"Extractor class must inherit from MetadataExtractor")
        
        cls._extractors[name] = extractor_class
    
    @classmethod
    def is_extractor_available(cls, extractor_name: str) -> bool:
        """Check if an extractor is available.
        
        Args:
            extractor_name: Name of the extractor to check
            
        Returns:
            True if extractor is available, False otherwise
        """
        if extractor_name not in cls._extractors:
            return False
        
        extractor_class = cls._extractors[extractor_name]
        temp_instance = extractor_class()
        return temp_instance.is_available()
    
    def get_all_extractors_for_file(self, file_path: Path) -> List[MetadataExtractor]:
        """Get all extractors that can handle a specific file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            List of extractor instances that can handle the file
        """
        suitable_extractors = []
        
        for extractor_name, extractor_class in self._extractors.items():
            if extractor_name not in self._extractor_instances:
                extractor_config = self.config.get(extractor_name, {})
                self._extractor_instances[extractor_name] = extractor_class(extractor_config)
            
            extractor = self._extractor_instances[extractor_name]
            if extractor.can_extract(file_path):
                suitable_extractors.append(extractor)
        
        # Sort by priority (lower number = higher priority)
        suitable_extractors.sort(key=lambda x: x.priority)
        return suitable_extractors
    
    def extract_all_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata from a file using all suitable extractors.
        
        Args:
            file_path: Path to the file
            
        Returns:
            Dictionary containing combined metadata from all extractors
        """
        extractors = self.get_all_extractors_for_file(file_path)
        
        if not extractors:
            raise ValueError(f"No extractors available for file: {file_path}")
        
        # Use the highest priority extractor for primary extraction
        primary_extractor = extractors[0]
        metadata = primary_extractor.extract_metadata(file_path)
        
        # Add information about other available extractors
        metadata['available_extractors'] = [ext.name for ext in extractors]
        metadata['primary_extractor'] = primary_extractor.name
        
        return metadata


__all__ = ['MetadataExtractorFactory']
