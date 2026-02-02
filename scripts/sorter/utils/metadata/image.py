"""
Image metadata extractor

Extracts metadata from image files including EXIF data, resolution, and other properties.
"""

import os
from typing import Dict, Any, Optional
from pathlib import Path
from datetime import datetime

from .base import MetadataExtractor


class ImageMetadataExtractor(MetadataExtractor):
    """Extracts metadata from image files."""
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the image metadata extractor.
        
        Args:
            config: Configuration options for image extraction
        """
        super().__init__(config)
        self._pil_available = self._check_pil_availability()
    
    def _check_pil_availability(self) -> bool:
        """Check if PIL/Pillow is available."""
        try:
            from PIL import Image
            from PIL.ExifTags import TAGS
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
        """Extract metadata from the given image file.
        
        Args:
            file_path: Path to the image file
            
        Returns:
            Dictionary containing extracted metadata
        """
        metadata = {
            'file_type': 'image',
            'extracted_at': datetime.now(),
            'extraction_method': 'basic' if not self._pil_available else 'pil'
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
        
        # Enhanced metadata with PIL if available
        if self._pil_available:
            try:
                metadata.update(self._extract_with_pil(file_path))
            except Exception as e:
                metadata['pil_error'] = str(e)
        
        return metadata
    
    def _extract_with_pil(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata using PIL/Pillow.
        
        Args:
            file_path: Path to the image file
            
        Returns:
            Dictionary containing PIL-extracted metadata
        """
        from PIL import Image
        from PIL.ExifTags import TAGS, GPSTAGS
        
        metadata = {}
        
        with Image.open(file_path) as img:
            # Basic image properties
            metadata.update({
                'width': img.width,
                'height': img.height,
                'format': img.format,
                'mode': img.mode,
                'has_transparency': img.mode in ('RGBA', 'LA') or 'transparency' in img.info,
                'megapixels': round((img.width * img.height) / 1000000, 2)
            })
            
            # Calculate resolution category
            total_pixels = img.width * img.height
            if total_pixels < 640 * 480:
                resolution_category = 'low'
            elif total_pixels < 1920 * 1080:
                resolution_category = 'medium'
            elif total_pixels < 3840 * 2160:
                resolution_category = 'high'
            else:
                resolution_category = 'ultra'
            
            metadata['resolution_category'] = resolution_category
            
            # EXIF data
            exif_data = self._extract_exif_data(img)
            if exif_data:
                metadata['exif'] = exif_data
                
                # Extract specific useful EXIF fields
                if 'DateTime' in exif_data:
                    try:
                        metadata['photo_taken'] = datetime.strptime(exif_data['DateTime'], '%Y:%m:%d %H:%M:%S')
                    except ValueError:
                        pass
                
                if 'Make' in exif_data and 'Model' in exif_data:
                    metadata['camera'] = f"{exif_data['Make']} {exif_data['Model']}"
                
                if 'FocalLength' in exif_data:
                    metadata['focal_length'] = exif_data['FocalLength']
                
                if 'FNumber' in exif_data:
                    metadata['aperture'] = exif_data['FNumber']
                
                if 'ExposureTime' in exif_data:
                    metadata['exposure_time'] = exif_data['ExposureTime']
                
                if 'ISOSpeedRatings' in exif_data:
                    metadata['iso'] = exif_data['ISOSpeedRatings']
                
                if 'Flash' in exif_data:
                    metadata['flash_used'] = exif_data['Flash']
            
            # GPS data
            gps_data = self._extract_gps_data(img)
            if gps_data:
                metadata['gps'] = gps_data
            
            # Image info
            if hasattr(img, '_getexif') and img._getexif():
                metadata['has_exif'] = True
            else:
                metadata['has_exif'] = False
        
        return metadata
    
    def _extract_exif_data(self, img) -> Dict[str, Any]:
        """Extract EXIF data from image.
        
        Args:
            img: PIL Image object
            
        Returns:
            Dictionary containing EXIF data
        """
        from PIL.ExifTags import TAGS
        
        exif_data = {}
        
        try:
            exif = img._getexif()
            if exif:
                for tag_id, value in exif.items():
                    tag = TAGS.get(tag_id, tag_id)
                    exif_data[tag] = value
        except Exception:
            pass
        
        return exif_data
    
    def _extract_gps_data(self, img) -> Optional[Dict[str, Any]]:
        """Extract GPS data from image EXIF.
        
        Args:
            img: PIL Image object
            
        Returns:
            Dictionary containing GPS data or None if not available
        """
        from PIL.ExifTags import TAGS, GPSTAGS
        
        try:
            exif = img._getexif()
            if not exif:
                return None
            
            gps_info = {}
            for key, value in exif.items():
                tag = TAGS.get(key, key)
                if tag == "GPSInfo":
                    for gps_tag_id, gps_value in value.items():
                        gps_tag = GPSTAGS.get(gps_tag_id, gps_tag_id)
                        gps_info[gps_tag] = gps_value
            
            if gps_info:
                return gps_info
        except Exception:
            pass
        
        return None
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this extractor."""
        return "Image Metadata"
    
    @property
    def supported_extensions(self) -> list:
        """Return list of supported image file extensions."""
        return ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg']
    
    @property
    def priority(self) -> int:
        """Return priority for this extractor."""
        return 1  # High priority for images
    
    def is_available(self) -> bool:
        """Check if PIL/Pillow is available."""
        return self._pil_available
    
    def get_dependency_info(self) -> Dict[str, str]:
        """Get information about required dependencies."""
        info = {}
        if not self._pil_available:
            info['Pillow'] = "Python Imaging Library for enhanced image metadata extraction"
        return info


__all__ = ['ImageMetadataExtractor']
