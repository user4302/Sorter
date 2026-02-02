"""
Video metadata extractor

Extracts metadata from video files including duration, resolution, codec information, and other properties.
"""

import os
import subprocess
import json
from typing import Dict, Any, Optional
from pathlib import Path
from datetime import datetime, timedelta

from .base import MetadataExtractor


class VideoMetadataExtractor(MetadataExtractor):
    """Extracts metadata from video files."""
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the video metadata extractor.
        
        Args:
            config: Configuration options for video extraction
        """
        super().__init__(config)
        self._ffprobe_available = self._check_ffprobe_availability()
        self._opencv_available = self._check_opencv_availability()
    
    def _check_ffprobe_availability(self) -> bool:
        """Check if ffprobe is available."""
        try:
            result = subprocess.run(['ffprobe', '-version'], 
                                  capture_output=True, text=True, timeout=5)
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def _check_opencv_availability(self) -> bool:
        """Check if OpenCV is available."""
        try:
            import cv2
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
        """Extract metadata from the given video file.
        
        Args:
            file_path: Path to the video file
            
        Returns:
            Dictionary containing extracted metadata
        """
        metadata = {
            'file_type': 'video',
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
        
        # Enhanced metadata with ffprobe if available
        if self._ffprobe_available:
            try:
                ffprobe_data = self._extract_with_ffprobe(file_path)
                if ffprobe_data:
                    metadata.update(ffprobe_data)
                    metadata['extraction_method'] = 'ffprobe'
            except Exception as e:
                metadata['ffprobe_error'] = str(e)
        
        # Fallback to OpenCV if ffprobe failed
        elif self._opencv_available:
            try:
                opencv_data = self._extract_with_opencv(file_path)
                if opencv_data:
                    metadata.update(opencv_data)
                    metadata['extraction_method'] = 'opencv'
            except Exception as e:
                metadata['opencv_error'] = str(e)
        
        return metadata
    
    def _extract_with_ffprobe(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata using ffprobe.
        
        Args:
            file_path: Path to the video file
            
        Returns:
            Dictionary containing ffprobe-extracted metadata
        """
        # Run ffprobe to get JSON output
        cmd = [
            'ffprobe',
            '-v', 'error',
            '-select_streams', 'v:0',
            '-show_entries', 'stream=width,height,duration,codec_name,r_frame_rate,bit_rate',
            '-show_entries', 'format=duration,size,bit_rate',
            '-of', 'json',
            str(file_path)
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode != 0:
            return {}
        
        try:
            data = json.loads(result.stdout)
            metadata = {}
            
            # Extract stream information
            if 'streams' in data and data['streams']:
                stream = data['streams'][0]
                
                if 'width' in stream and 'height' in stream:
                    metadata['width'] = stream['width']
                    metadata['height'] = stream['height']
                    metadata['resolution'] = f"{stream['width']}x{stream['height']}"
                    
                    # Calculate resolution category
                    total_pixels = stream['width'] * stream['height']
                    if total_pixels < 640 * 480:
                        metadata['resolution_category'] = 'low'
                    elif total_pixels < 1920 * 1080:
                        metadata['resolution_category'] = 'medium'
                    elif total_pixels < 3840 * 2160:
                        metadata['resolution_category'] = 'high'
                    else:
                        metadata['resolution_category'] = 'ultra'
                
                if 'duration' in stream:
                    metadata['duration'] = float(stream['duration'])
                    metadata['duration_category'] = self._categorize_duration(float(stream['duration']))
                
                if 'codec_name' in stream:
                    metadata['video_codec'] = stream['codec_name']
                
                if 'r_frame_rate' in stream:
                    metadata['frame_rate'] = stream['r_frame_rate']
                
                if 'bit_rate' in stream:
                    metadata['video_bit_rate'] = int(stream['bit_rate'])
            
            # Extract format information
            if 'format' in data:
                format_info = data['format']
                
                if 'duration' in format_info and 'duration' not in metadata:
                    metadata['duration'] = float(format_info['duration'])
                    metadata['duration_category'] = self._categorize_duration(float(format_info['duration']))
                
                if 'size' in format_info:
                    metadata['file_size'] = int(format_info['size'])
                
                if 'bit_rate' in format_info and 'bit_rate' not in metadata:
                    metadata['overall_bit_rate'] = int(format_info['bit_rate'])
                
                if 'format_name' in format_info:
                    metadata['container_format'] = format_info['format_name']
            
            return metadata
            
        except (json.JSONDecodeError, KeyError, ValueError):
            return {}
    
    def _extract_with_opencv(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata using OpenCV.
        
        Args:
            file_path: Path to the video file
            
        Returns:
            Dictionary containing OpenCV-extracted metadata
        """
        import cv2
        
        metadata = {}
        
        try:
            cap = cv2.VideoCapture(str(file_path))
            
            if not cap.isOpened():
                return {}
            
            # Get basic properties
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = cap.get(cv2.CAP_PROP_FPS)
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            metadata.update({
                'width': width,
                'height': height,
                'resolution': f"{width}x{height}",
                'frame_rate': fps,
                'frame_count': frame_count
            })
            
            # Calculate duration
            if fps > 0:
                duration = frame_count / fps
                metadata['duration'] = duration
                metadata['duration_category'] = self._categorize_duration(duration)
            
            # Calculate resolution category
            total_pixels = width * height
            if total_pixels < 640 * 480:
                metadata['resolution_category'] = 'low'
            elif total_pixels < 1920 * 1080:
                metadata['resolution_category'] = 'medium'
            elif total_pixels < 3840 * 2160:
                metadata['resolution_category'] = 'high'
            else:
                metadata['resolution_category'] = 'ultra'
            
            cap.release()
            
        except Exception:
            pass
        
        return metadata
    
    def _categorize_duration(self, duration_seconds: float) -> str:
        """Categorize video duration.
        
        Args:
            duration_seconds: Duration in seconds
            
        Returns:
            Duration category string
        """
        if duration_seconds < 300:  # < 5 minutes
            return 'short'
        elif duration_seconds < 1800:  # 5-30 minutes
            return 'medium'
        elif duration_seconds < 3600:  # 30-60 minutes
            return 'long'
        else:  # > 1 hour
            return 'extended'
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this extractor."""
        return "Video Metadata"
    
    @property
    def supported_extensions(self) -> list:
        """Return list of supported video file extensions."""
        return ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm', '.m4v', '.3gp']
    
    @property
    def priority(self) -> int:
        """Return priority for this extractor."""
        return 2  # Medium priority for videos
    
    def is_available(self) -> bool:
        """Check if any video extraction method is available."""
        return self._ffprobe_available or self._opencv_available
    
    def get_dependency_info(self) -> Dict[str, str]:
        """Get information about required dependencies."""
        info = {}
        if not self._ffprobe_available:
            info['ffprobe'] = "FFprobe for comprehensive video metadata extraction"
        if not self._opencv_available:
            info['opencv-python'] = "OpenCV for basic video metadata extraction"
        return info


__all__ = ['VideoMetadataExtractor']
