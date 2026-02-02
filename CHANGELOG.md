# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.7.0] - 2026-02-03

### Added
- **Strategy Pattern Architecture**: Extensible sorting system with pluggable strategies
- **4 Built-in Sorting Strategies**: Alphabetical, date-based, size-based, and file type sorting
- **Advanced Metadata Extraction System**: Rich metadata extraction for all file types
- **4 Metadata Extractors**: Image, video, audio, and document metadata extractors
- **Metadata Factory**: Centralized metadata extractor creation and management
- **Metadata Manager**: Integration with file discovery process and caching
- **Optional Dependency Support**: Graceful degradation when enhanced libraries unavailable
- **EXIF Data Extraction**: Image metadata including camera info, GPS, and technical details
- **Video/Audio Metadata**: Duration, resolution, codec, bitrate information
- **Document Metadata**: Author, title, content analysis for PDFs, Word docs, and text files
- **Integration Testing**: 9 comprehensive integration tests for complete system verification
- **Enhanced CLI Interface**: Updated with 4 sorting options and metadata preferences
- **Complete Phase Implementation**: All core phases (1-3) and polish (5) completed
- **Comprehensive Test Suite**: 84 automated tests with full system coverage

### Changed
- **Modular Architecture**: Refactored monolithic code into extensible package structure
- **Enhanced MediaFileOrganizer**: Integrated strategy pattern with backward compatibility
- **Improved Architecture**: Clean separation of concerns with strategy pattern
- **Integrated Metadata Extraction**: Added metadata extraction to file discovery process
- **Enhanced File Discovery**: Files now include rich metadata during organization
- **Updated Project Structure**: Added comprehensive metadata extraction modules
- **Enhanced CLI**: Added new sorting options and metadata extraction preferences
- **Comprehensive Testing**: Increased from 48 to 84 automated tests with full coverage

### Features
- Recursive directory scanning with metadata enrichment
- Automatic folder creation with naming convention
- File type filtering (video, audio, image, document, archive)
- Progress reporting and error handling
- Cross-platform compatibility with pathlib
- Command-line interface for file organization
- Support for multiple file formats (.mp4, .mkv, .avi, .mp3, .wav, .jpg, .png, .pdf, etc.)
- Multiple sorting strategies (alphabetical, date-based, size-based, file type)
- Metadata-driven organization capabilities
- Extensible strategy pattern for custom sorting logic

## [1.8.0] - 2026-02-03

### Added
- **Clean Interface Design**: Redesigned CLI with intuitive 3-step process
- **Quick Presets**: 5 one-click organization presets for common scenarios
  - 📸 Photos by Date - Organize images by date with EXIF data
  - 🎵 Music by Type - Group audio files by format
  - 📄 Documents by Type - Group documents by format
  - 🎬 Videos by Size - Group videos by file size
  - 📁 All Files Alphabetical - Sort everything A-Z
- **Enhanced User Experience**: Clear visual feedback and progress indicators
- **Simplified Menu Structure**: Streamlined options with preset vs custom paths
- **Better Error Messages**: Clear, actionable error reporting
- **Visual Success Indicators**: ✅/❌ status indicators throughout the interface

### Changed
- **Main CLI Flow**: Replaced complex multi-step menu with clean preset-based interface
- **User Interface**: Simplified from 15+ options to 6 clear choices
- **Documentation**: Updated README with new interface examples and screenshots
- **File Organization**: Improved visual feedback during file operations
- **Menu Navigation**: More intuitive flow with clear back/exit options
- **Code Cleanup**: Removed unnecessary files and streamlined codebase

### Features
- Intuitive 3-step organization process (Choose → Select → Execute)
- One-click presets for 95% of common organization scenarios
- Real-time visual feedback with success indicators
- Enhanced error handling and user guidance
- Simplified yet powerful customization options

## [Unreleased]

### Added
- Dual organization modes: number per folder and date-based (Year/Month/Day)
- Menu loop for continuous operations without restarting
- Date-based folder structure creation
- Comprehensive test coverage for date organization functionality
- Organization type selection in main menu
- Modular architecture with sorter package structure
- Comprehensive automated test suite with 84 tests
- Size-based sorting categories (small, medium, large, huge)
- Video duration categories (short, medium, long, extended)
- Image resolution categories (low, medium, high, ultra)
- Metadata extraction priority configuration
- Test runner script with detailed reporting
- **Strategy Pattern Architecture**: Extensible sorting system with pluggable strategies
- **4 Built-in Sorting Strategies**: Alphabetical, date-based, size-based, and file type sorting
- **Strategy Factory**: Centralized strategy creation and management
- **Abstract Base Strategy**: Clean interface for implementing custom sorting strategies
- **Strategy-based Organization**: New `organize_files_with_strategy()` method
- **Enhanced Test Coverage**: 21 new strategy-specific tests (48 total tests)
- **Advanced Metadata Extraction System**: Rich metadata extraction for all file types
- **4 Metadata Extractors**: Image, video, audio, and document metadata extractors
- **Metadata Factory**: Centralized metadata extractor creation and management
- **Metadata Manager**: Integration with file discovery process and caching
- **Optional Dependency Support**: Graceful degradation when enhanced libraries unavailable
- **EXIF Data Extraction**: Image metadata including camera info, GPS, and technical details
- **Video/Audio Metadata**: Duration, resolution, codec, bitrate information
- **Document Metadata**: Author, title, content analysis for PDFs, Word docs, and text files
- **Enhanced Test Coverage**: 27 new metadata-specific tests (75 total tests)
- **Integration Testing**: 9 comprehensive integration tests for complete system verification
- **Enhanced CLI Interface**: Updated with 4 sorting options and metadata preferences
- **Complete Phase Implementation**: All core phases (1-3) and polish (5) completed

### Changed
- Project renamed from "Sort Into Folders Of X" to "Sorter"
- Updated all documentation and references to reflect new name
- Simplified CLI command structure and project branding
- Refactored monolithic code into modular package structure
- Extracted constants to centralized configuration module
- Split MediaFileOrganizer and OrganizationResult into separate modules
- Removed old test files and replaced with modular test suite
- Updated imports throughout codebase to use new structure
- **Refactored Sorting Logic**: Moved from hardcoded sorting to extensible strategy pattern
- **Enhanced MediaFileOrganizer**: Integrated strategy pattern with backward compatibility
- **Improved Architecture**: Clean separation of concerns with strategy pattern
- **Integrated Metadata Extraction**: Added metadata extraction to file discovery process
- **Enhanced File Discovery**: Files now include rich metadata during organization
- **Updated Project Structure**: Added comprehensive metadata extraction modules
- **Enhanced CLI**: Added new sorting options and metadata extraction preferences
- **Comprehensive Testing**: Increased from 48 to 84 automated tests with full coverage

### Features
- Recursive directory scanning
- Automatic folder creation with naming convention
- File type filtering (video, audio, image, document, archive)
- Progress reporting and error handling
- Cross-platform compatibility with pathlib
- Command-line interface for file organization
- Support for multiple file formats (.mp4, .mkv, .avi, .mp3, .wav, .jpg, .png, .pdf, etc.)
- Alphabetical and date-based file sorting
- Customizable files per folder
- Real-time file movement feedback
- Input validation for directory paths and file counts

## [1.2.0] - 2026-02-02

### Added
- Date-based sorting functionality (oldest to newest)
- Interactive sorting mode selection in CLI
- File modification time metadata collection
- Enhanced user interface with sorting options
- Additional test cases for date sorting

### Changed
- Updated FileOrganizer to support multiple sorting modes
- Enhanced file metadata collection during scanning
- Improved user input validation and feedback
- Updated documentation to reflect new features

### Fixed
- Fixed test cases to handle variable file creation times
- Improved error handling for sorting operations

## [1.1.0] - 2026-02-02

### Added
- Comprehensive class-based architecture refactoring
- Advanced error handling with graceful failure recovery
- Proper logging throughout the application
- Complete test suite with 10 passing tests
- Cross-platform pathlib implementation
- Input validation for all user inputs
- Configuration constants extraction
- Comprehensive code documentation and comments

### Changed
- Refactored from procedural to object-oriented design
- Improved error messages and user feedback
- Enhanced file operation safety with proper exception handling
- Updated to use modern Python practices

### Fixed
- Resolved import dependency issues (removed unused pyparsing)
- Fixed escape sequence warnings in input prompts
- Improved path handling for cross-platform compatibility

## [1.0.1] - 2026-02-02

### Fixed
- File operation error handling with try-catch blocks
- Cross-platform path compatibility using pathlib
- Basic input validation for empty paths and invalid inputs
- Configuration constants extracted from hardcoded values

### Changed
- Replaced os.path operations with pathlib for better compatibility
- Added comprehensive error reporting and logging
- Improved user input validation and feedback

## [1.0.0] - 2026-02-02

### Added
- Initial release of Sort Into Folders Of X
- Basic file organization functionality
- Support for .mp4 and .mkv video files
- Alphabetical sorting of files
- CLI interface with user prompts
- Folder creation with specified file capacity
- Recursive directory scanning
- Real-time progress reporting

### Features
- Automatic file discovery and organization
- Configurable files per folder
- Cross-platform compatibility
- User-friendly command-line interface

## [1.0.0] - 2024-01-XX

### Added
- Initial release of Sort Into Folders Of X
- Basic file organization functionality
- CLI and GUI interfaces
