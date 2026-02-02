# Sorter

🗂️ Smart file organization tool with dual modes: numbered folders and date-based sorting

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.6%2B-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Version](https://img.shields.io/badge/version-1.8.0-green.svg)

## Features ✨

- **Strategy Pattern Architecture**: Extensible sorting system with pluggable strategies
- **Multiple Sorting Strategies**: Alphabetical, date-based, size-based, and file type sorting
- **Advanced Metadata Extraction**: Extract rich metadata from images, videos, audio, and documents
- **Dual Organization Modes**: Choose between numbered folders or date-based organization (Year/Month/Day)
- **Multiple File Type Support**: Supports video, audio, image, document, and archive files
- **Flexible Sorting Options**: 4 built-in sorting strategies with easy extensibility for custom strategies
- **Modular Architecture**: Clean, extensible codebase with strategy pattern and metadata extraction
- **Comprehensive Testing**: 84 automated tests ensuring reliability
- **Cross-Platform Compatibility**: Works on Windows, Linux, and macOS using pathlib
- **Real-time Progress**: Shows file movement progress during operation
- **Interactive CLI**: User-friendly command-line interface with enhanced options
- **Menu Loop**: Returns to main menu after each operation for continuous use
- **EXIF Data Support**: Extract camera info, GPS coordinates, and technical details from images
- **Video/Audio Analysis**: Duration, resolution, codec, and bitrate information extraction
- **Document Intelligence**: Author, title, and content analysis for various document formats

## Tech Stack / Built With 🛠️

- **Python 3.6+** - Core programming language
- **pathlib** - Cross-platform path handling
- **logging** - Comprehensive operation logging
- **Strategy Pattern** - Extensible sorting architecture
- **Metadata Extraction** - Rich file metadata analysis
- **Optional Dependencies**:
  - **Pillow** - Image metadata and EXIF data extraction
  - **ffprobe** - Video/audio metadata extraction
  - **OpenCV** - Alternative video metadata extraction
  - **mutagen** - Audio tag and metadata extraction
  - **python-docx** - Word document metadata extraction
  - **pypdf** - PDF document metadata extraction
- **shutil** - File system operations
- **datetime** - Date-based sorting functionality
- **unittest** - Testing framework

## Prerequisites

- Python 3.6 or higher
- No additional dependencies required (uses Python standard library only)
- For development: uv (recommended) or pip for package management
- **Optional for enhanced metadata extraction**:
  - `uv add pillow` for image EXIF data
  - `uv add opencv-python` for video metadata
  - `uv add mutagen` for audio metadata
  - `uv add python-docx` for Word documents
  - `uv add pypdf` for PDF documents
  - Install ffprobe for comprehensive video/audio metadata

## Installation 📥

```bash
# Clone the repository
git clone https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x.git

# Navigate to the project directory
cd sort-into-folders-of-x

# Navigate to scripts folder
cd scripts
```

## Usage / Quick Start ⚡

### **Simple 3-Step Process:**

1. **Run the application**
2. **Choose your organization method**
3. **Select your source folder**

### **Quick Start Commands:**

```bash
# Clone the repository
git clone https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x.git
cd sort-into-folders-of-x/scripts

# Run the Sorter application
uv run python main.py
```

### **Example Usage:**

#### **🚀 Quick Presets (Recommended):**
```bash
🗂️  SORTER - SMART FILE ORGANIZER
============================================================

🚀 QUICK PRESETS (Recommended for most users):
1. 📸 Photos by Date      - Organize images by date with EXIF data
2. 🎵 Music by Type       - Group audio files by format
3. 📄 Documents by Type   - Group documents by format
4. 🎬 Videos by Size       - Group videos by file size
5. 📁 All Files Alphabetical - Sort everything A-Z

🔧 CUSTOM ORGANIZATION:
6. Create custom organization plan
```

#### **📁 Choose Your Source:**
```bash
📁 Enter the folder path you want to organize:
Path: D:\Profile\Downloads\test
✅ Selected: D:\Profile\Downloads\test
```

#### **🎯 Watch It Work:**
```bash
🚀 EXECUTING ORGANIZATION
==================================================
📁 Making folders of 3 all files
🔄 Sorted alphabetically
📁 Source: D:\Profile\Downloads\test
📊 Metadata: Enabled

📊 RESULTS
==================================================
✅ SUCCESS!
📁 Files moved: 35
📂 Folders created: 12
📈 Success rate: 100.0%
```

### **Advanced Usage Examples:**

#### **Custom Organization:**
```bash
# Run with custom settings
uv run python main.py
# Choose option 6 for custom organization
# Follow step-by-step prompts for:
# - Organization method (numbered folders or by date)
# - File type filtering
# - Sorting strategy
# - Metadata extraction
```

#### **Command Line Interface:**
The Sorter provides an intuitive menu-driven interface with:
- **Quick presets** for common organization scenarios
- **Custom organization** with full control over all options
- **Real-time progress** with detailed file movement information
- **Metadata extraction** for enhanced file information

### Command Line Interface

```bash
# Run the main script
uv run python main.py

# Follow the prompts:
# 1. Enter source folder path (e.g., D:\Videos\Movies)
# 2. Choose organization type:
#    - 1: Number per folder (e.g., "Folder 1 (10 Files)")
#    - 2: By date (Year/Month/Day structure)
# 3. If number-based: Enter number of files per folder (e.g., 10)
# 4. Choose file type category (1-6)
# 5. If number-based: Choose sorting mode (alphabetical or by date)
```

### Example Workflows

#### Numbered Folder Organization
1. **Input Source Directory**: `D:\Media\UnsortedVideos`
2. **Organization Type**: `1` (Number per folder)
3. **Files Per Folder**: `5`
4. **File Type**: `2` (Video Files Only)
5. **Sorting Mode**: `2` (By date)
6. **Result**: Creates folders like:
   - `1 (5 Files)` - Contains the 5 oldest files
   - `2 (5 Files)` - Contains the next 5 oldest files
   - `3 (5 Files)` - Contains the next 5 oldest files
   - ...and distributes video files chronologically

#### Date-Based Organization
1. **Input Source Directory**: `D:\Media\UnsortedVideos`
2. **Organization Type**: `2` (By date)
3. **File Type**: `2` (Video Files Only)
4. **Result**: Creates folder structure like:
   ```
   2024/
   ├── 01-January/
   │   ├── 15/
   │   │   ├── video1.mp4
   │   │   └── video2.mkv
   │   └── 16/
   │       └── video3.mp4
   └── 02-February/
       └── 01/
           └── video4.mkv
   ```

### Advanced Usage

Use the sorter package for integration into larger applications:

```python
from sorter.core.organizer import MediaFileOrganizer
from sorter.strategies.factory import StrategyFactory
from sorter.utils.metadata import MetadataExtractorFactory
from sorter.utils.constants import SORT_ALPHABETICAL

# Create organizer with strategy pattern and metadata extraction
organizer = MediaFileOrganizer(
    source_path=Path("/path/to/media"),
    files_per_folder=10,
    sort_mode=SORT_ALPHABETICAL,
    file_type_category='2',  # Video files only
    enable_metadata=True      # Enable metadata extraction
)

# Use traditional method
result = organizer.organize_files_into_folders()

# Or use new strategy-based method
result = organizer.organize_files_with_strategy()

# Create custom strategies
size_strategy = StrategyFactory.create_strategy('size')
date_strategy = StrategyFactory.create_strategy('date')
file_type_strategy = StrategyFactory.create_strategy('file_type')

# Get available strategies
strategies = StrategyFactory.get_available_strategies()
for name, info in strategies.items():
    print(f"{name}: {info['description']}")

# Extract metadata directly
metadata_factory = MetadataExtractorFactory()
extractor = metadata_factory.get_extractor(Path("/path/to/image.jpg"))
metadata = extractor.extract_metadata(Path("/path/to/image.jpg"))
print(f"Image resolution: {metadata.get('width')}x{metadata.get('height')}")
```

## Project Structure 📂

```
sort-into-folders-of-x/
├── scripts/
│   ├── sorter/
│   │   ├── __init__.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── organizer.py          # Main MediaFileOrganizer class
│   │   │   └── models.py            # OrganizationResult class
│   │   ├── strategies/              # Sorting strategies (extensible)
│   │   │   ├── __init__.py
│   │   │   ├── base.py              # Abstract base strategy class
│   │   │   ├── alphabetical.py      # Alphabetical sorting strategy
│   │   │   ├── date_based.py        # Date-based sorting strategy
│   │   │   ├── size_based.py        # Size-based sorting strategy
│   │   │   ├── file_type.py         # File type sorting strategy
│   │   │   └── factory.py           # Strategy factory
│   │   ├── utils/
│   │   │   ├── __init__.py
│   │   │   ├── constants.py         # All configuration constants
│   │   │   └── metadata/            # Metadata extraction modules
│   │   │       ├── __init__.py
│   │   │       ├── base.py          # Abstract base extractor class
│   │   │       ├── image.py         # Image metadata extractor
│   │   │       ├── video.py         # Video metadata extractor
│   │   │       ├── audio.py         # Audio metadata extractor
│   │   │       ├── document.py      # Document metadata extractor
│   │   │       ├── factory.py       # Metadata extractor factory
│   │   │       └── manager.py       # Metadata manager
│   │   └── cli/                     # CLI interface components
│   │       └── __init__.py
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_organizer.py       # Core functionality tests
│   │   ├── test_constants.py       # Configuration tests
│   │   ├── test_models.py          # Data model tests
│   │   ├── test_strategies.py      # Strategy pattern tests
│   │   └── test_metadata.py        # Metadata extraction tests
│   ├── main.py                      # Main CLI application
│   └── run_tests.py                 # Test runner script
├── .gitignore                       # Git ignore patterns
├── VERSION                          # Current version (1.6.0)
├── README.md                        # This documentation
├── CONTRIBUTING.md                  # Contribution guidelines
├── CHANGELOG.md                     # Version history
├── SECURITY.md                      # Security policy
└── LICENSE                          # MIT License
```

## Configuration 🔧

The application uses constants defined in `scripts/sorter/utils/constants.py`:

```python
# Supported file extensions
VIDEO_EXTENSIONS = ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm']
AUDIO_EXTENSIONS = ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a']
IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg']
DOCUMENT_EXTENSIONS = ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx']
ARCHIVE_EXTENSIONS = ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2']

# File type categories
FILE_TYPE_CATEGORIES = {
    '1': {'name': 'All Files', 'extensions': ALL_EXTENSIONS},
    '2': {'name': 'Video Files Only', 'extensions': VIDEO_EXTENSIONS},
    '3': {'name': 'Audio Files Only', 'extensions': AUDIO_EXTENSIONS},
    '4': {'name': 'Image Files Only', 'extensions': IMAGE_EXTENSIONS},
    '5': {'name': 'Document Files Only', 'extensions': DOCUMENT_EXTENSIONS},
    '6': {'name': 'Archive Files Only', 'extensions': ARCHIVE_EXTENSIONS}
}

# Sorting modes
SORT_ALPHABETICAL = 'alphabetical'
SORT_BY_DATE = 'date'
```

## Development / Running Locally 🏗️

```bash
# Ensure you're in the scripts directory
cd scripts

# Run CLI version
uv run python main.py

# Run tests
uv run python run_tests.py

# Run specific test module
uv run python run_tests.py test_organizer
uv run python run_tests.py test_constants
uv run python run_tests.py test_models
```

## Testing 🧪

```bash
# Run all tests
cd scripts
uv run python run_tests.py

# Run specific test
uv run python run_tests.py test_organizer
uv run python run_tests.py test_strategies
uv run python run_tests.py test_metadata
uv run python run_tests.py test_constants
uv run python run_tests.py test_models

# Tests cover:
# - File collection and sorting
# - All organization modes (numbered and date)
# - Strategy pattern implementation
# - Metadata extraction for all file types
# - Error handling scenarios
# - Edge cases and validation
# - Configuration constants
# - Data models
# - Integration testing
# - 84 total automated tests
```

## Building for Production 🏭

No build process required - the application runs directly from Python source files.

For distribution:
1. Package the `scripts` folder
2. Include Python 3.6+ runtime requirement
3. Ensure target system has Python installed

## Deployment 🚀

### Simple Deployment
1. Copy the `scripts` folder to the target machine
2. Ensure Python 3.6+ is installed
3. Run `uv run python main.py`

### Advanced Integration
Use the `sorter` package for integration into larger applications:

```python
from sorter.core.organizer import MediaFileOrganizer
from sorter.strategies.factory import StrategyFactory
from sorter.utils.constants import SORT_BY_DATE

organizer = MediaFileOrganizer(
    source_path=Path("/path/to/media"),
    files_per_folder=10,
    sort_mode=SORT_BY_DATE,
    file_type_category='2'
)

# Use strategy-based organization
result = organizer.organize_files_with_strategy()
print(f"Moved {result.files_moved} files")

# Create custom strategy instances
size_strategy = StrategyFactory.create_strategy('size')
file_type_strategy = StrategyFactory.create_strategy('file_type')

# List available strategies
strategies = StrategyFactory.get_available_strategies()
for name, info in strategies.items():
    print(f"{name}: {info['description']}")
```

## Contributing 🤝

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

For any questions, bug reports, feature requests, or security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues

## License 📄

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Support & Contact 👋

For any questions, bug reports, feature requests, or security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues

No email or direct messaging support is available.

## Acknowledgments 🙏

Built with Python standard libraries to provide a lightweight, cross-platform file organization solution.
