"""
Audio metadata extractor

Extracts metadata from audio files including duration, bitrate, codec information, and other properties.
"""

import os
import subprocess
import json
from typing import Dict, Any, Optional
from pathlib import Path
from datetime import datetime, timedelta

from .base import MetadataExtractor


class AudioMetadataExtractor(MetadataExtractor):
    """Extracts metadata from audio files."""
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the audio metadata extractor.
        
        Args:
            config: Configuration options for audio extraction
        """
        super().__init__(config)
        self._ffprobe_available = self._check_ffprobe_availability()
        self._mutagen_available = self._check_mutagen_availability()
    
    def _check_ffprobe_availability(self) -> bool:
        """Check if ffprobe is available."""
        try:
            result = subprocess.run(['ffprobe', '-version'], 
                                  capture_output=True, text=True, timeout=5)
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def _check_mutagen_availability(self) -> bool:
        """Check if mutagen is available."""
        try:
            import mutagen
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
        """Extract metadata from the given audio file.
        
        Args:
            file_path: Path to the audio file
            
        Returns:
            Dictionary containing extracted metadata
        """
        metadata = {
            'file_type': 'audio',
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
        
        # Fallback to mutagen if ffprobe failed
        elif self._mutagen_available:
            try:
                mutagen_data = self._extract_with_mutagen(file_path)
                if mutagen_data:
                    metadata.update(mutagen_data)
                    metadata['extraction_method'] = 'mutagen'
            except Exception as e:
                metadata['mutagen_error'] = str(e)
        
        return metadata
    
    def _extract_with_ffprobe(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata using ffprobe.
        
        Args:
            file_path: Path to the audio file
            
        Returns:
            Dictionary containing ffprobe-extracted metadata
        """
        # Run ffprobe to get JSON output
        cmd = [
            'ffprobe',
            '-v', 'error',
            '-select_streams', 'a:0',
            '-show_entries', 'stream=duration,codec_name,bit_rate,sample_rate,channels',
            '-show_entries', 'format=duration,size,bit_rate,tags',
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
                
                if 'duration' in stream:
                    metadata['duration'] = float(stream['duration'])
                    metadata['duration_category'] = self._categorize_duration(float(stream['duration']))
                
                if 'codec_name' in stream:
                    metadata['audio_codec'] = stream['codec_name']
                
                if 'sample_rate' in stream:
                    metadata['sample_rate'] = int(stream['sample_rate'])
                
                if 'channels' in stream:
                    metadata['channels'] = stream['channels']
                
                if 'bit_rate' in stream:
                    metadata['audio_bit_rate'] = int(stream['bit_rate'])
            
            # Extract format information and tags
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
                
                # Extract tags (metadata like title, artist, album, etc.)
                if 'tags' in format_info and format_info['tags']:
                    tags = format_info['tags']
                    
                    # Common audio tags
                    tag_mapping = {
                        'title': 'title',
                        'artist': 'artist',
                        'album': 'album',
                        'albumartist': 'album_artist',
                        'date': 'year',
                        'track': 'track_number',
                        'genre': 'genre',
                        'albumartist': 'album_artist',
                        'composer': 'composer',
                        'comment': 'comment'
                    }
                    
                    for tag_key, metadata_key in tag_mapping.items():
                        if tag_key in tags:
                            metadata[metadata_key] = tags[tag_key]
                    
                    metadata['tags'] = tags
            
            return metadata
            
        except (json.JSONDecodeError, KeyError, ValueError):
            return {}
    
    def _extract_with_mutagen(self, file_path: Path) -> Dict[str, Any]:
        """Extract metadata using mutagen.
        
        Args:
            file_path: Path to the audio file
            
        Returns:
            Dictionary containing mutagen-extracted metadata
        """
        import mutagen
        
        metadata = {}
        
        try:
            audio_file = mutagen.File(str(file_path))
            
            if audio_file is None:
                return {}
            
            # Get duration if available
            if hasattr(audio_file, 'info') and hasattr(audio_file.info, 'length'):
                metadata['duration'] = audio_file.info.length
                metadata['duration_category'] = self._categorize_duration(audio_file.info.length)
            
            # Get bitrate if available
            if hasattr(audio_file.info, 'bitrate'):
                metadata['bitrate'] = audio_file.info.bitrate
            
            # Get sample rate if available
            if hasattr(audio_file.info, 'sample_rate'):
                metadata['sample_rate'] = audio_file.info.sample_rate
            
            # Get channels if available
            if hasattr(audio_file.info, 'channels'):
                metadata['channels'] = audio_file.info.channels
            
            # Extract tags
            if hasattr(audio_file, 'tags') and audio_file.tags:
                tags = {}
                
                for key, value in audio_file.tags.items():
                    # Handle different tag formats
                    if isinstance(value, list) and len(value) > 0:
                        tags[key] = str(value[0])
                    else:
                        tags[key] = str(value)
                
                # Map common tags
                tag_mapping = {
                    'TIT2': 'title',
                    'TPE1': 'artist',
                    'TALB': 'album',
                    'TPE2': 'album_artist',
                    'TDRC': 'year',
                    'TRCK': 'track_number',
                    'TCON': 'genre',
                    'TPE3': 'composer',
                    'COMM': 'comment',
                    'TITLE': 'title',
                    'ARTIST': 'artist',
                    'ALBUM': 'album',
                    'DATE': 'year',
                    'TRACKNUMBER': 'track_number',
                    'GENRE': 'genre'
                }
                
                for tag_key, metadata_key in tag_mapping.items():
                    if tag_key in tags:
                        metadata[metadata_key] = tags[tag_key]
                
                metadata['tags'] = tags
            
        except Exception:
            pass
        
        return metadata
    
    def _categorize_duration(self, duration_seconds: float) -> str:
        """Categorize audio duration.
        
        Args:
            duration_seconds: Duration in seconds
            
        Returns:
            Duration category string
        """
        if duration_seconds < 60:  # < 1 minute
            return 'short'
        elif duration_seconds < 300:  # 1-5 minutes
            return 'medium'
        elif duration_seconds < 600:  # 5-10 minutes
            return 'long'
        else:  # > 10 minutes
            return 'extended'
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this extractor."""
        return "Audio Metadata"
    
    @property
    def supported_extensions(self) -> list:
        """Return list of supported audio file extensions."""
        return ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a', '.opus']
    
    @property
    def priority(self) -> int:
        """Return priority for this extractor."""
        return 3  # Lower priority for audio
    
    def is_available(self) -> bool:
        """Check if any audio extraction method is available."""
        return self._ffprobe_available or self._mutagen_available
    
    def get_dependency_info(self) -> Dict[str, str]:
        """Get information about required dependencies."""
        info = {}
        if not self._ffprobe_available:
            info['ffprobe'] = "FFprobe for comprehensive audio metadata extraction"
        if not self._mutagen_available:
            info['mutagen'] = "Mutagen for audio tag and metadata extraction"
        return info


__all__ = ['AudioMetadataExtractor']
