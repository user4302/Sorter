# Sort Into Folders Of X



🗂️ Automatically organize media files into numbered folders with specified capacity



![License](https://img.shields.io/badge/license-MIT-blue.svg)

![Python](https://img.shields.io/badge/python-3.6%2B-blue.svg)

![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

![Version](https://img.shields.io/badge/version-1.6.0-green.svg)



## Features ✨



- **Dual Organization Modes**: Choose between numbered folders or date-based organization (Year/Month/Day)

- **Automatic File Organization**: Scans directories and distributes files into numbered folders

- **Dual Sorting Modes**: Choose between alphabetical sorting or date-based sorting (oldest to newest)

- **Customizable Capacity**: Specify exactly how many files per folder (for numbered mode)

- **Date-Based Structure**: Organize files into Year/Month/Day hierarchy based on modification dates

- **Media File Support**: Supports video, audio, image, document, and archive files (easily configurable)

- **Cross-Platform Compatibility**: Works on Windows, Linux, and macOS using pathlib

- **Comprehensive Error Handling**: Gracefully handles file operation failures with detailed logging

- **Real-time Progress**: Shows file movement progress during operation

- **Interactive CLI**: User-friendly command-line interface with input validation

- **Class-Based Architecture**: Clean, maintainable code structure with proper separation of concerns

- **Full Test Coverage**: Comprehensive unit tests ensuring reliability

- **Menu Loop**: Returns to main menu after each operation for continuous use



## Tech Stack / Built With 🛠️



- **Python 3.6+** - Core programming language

- **pathlib** - Cross-platform path handling

- **logging** - Comprehensive operation logging

- **shutil** - File system operations

- **datetime** - Date-based sorting functionality

- **unittest** - Testing framework



## Prerequisites



- Python 3.6 or higher

- No additional dependencies required (uses Python standard library only)

- For development: uv (recommended) or pip for package management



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



### Command Line Interface



```bash

# Run the main script

python main.py



# Or using uv (recommended)

uv run main.py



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



The project includes two FileOrganizer implementations:



1. **sortIntoFoldersOfX.py** - Main application with CLI interface and date sorting

2. **file_organizer.py** - Advanced modular version for integration into larger applications



## Project Structure 📂



```

sort-into-folders-of-x/

├── scripts/

│   ├── sortIntoFoldersOfX.py    # Main CLI application

│   ├── file_organizer.py        # Advanced modular FileOrganizer class

│   ├── test_file_organizer.py   # Comprehensive test suite

│   └── gui.py                   # GUI interface (in development)

├── .gitignore                   # Git ignore patterns

├── VERSION                      # Current version (1.2.0)

├── README.md                    # This documentation

├── CONTRIBUTING.md              # Contribution guidelines

├── CHANGELOG.md                 # Version history

├── SECURITY.md                  # Security policy

└── LICENSE                      # MIT License

```



## Configuration 🔧



The application uses constants for configuration (in `sortIntoFoldersOfX.py`):



```python

# Supported file extensions

SUPPORTED_EXTENSIONS = ['.mp4', '.mkv']



# Folder naming template

FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"



# Warning threshold for large folder capacity

MAX_FILES_PER_FOLDER_WARNING = 1000

```



To customize:

1. Edit the constants in the script

2. Or use the advanced `file_organizer.py` with custom parameters



## Development / Running Locally 🏗️



```bash

# Ensure you're in the scripts directory

cd scripts



# Run CLI version

python sortIntoFoldersOfX.py



# Run with uv (recommended)

uv run sortIntoFoldersOfX.py



# Run tests

python test_file_organizer.py



# Or with uv

uv run test_file_organizer.py

```



## Testing 🧪



```bash

# Run all tests

cd scripts

python test_file_organizer.py



# Or using uv

uv run test_file_organizer.py



# Tests cover:

# - File collection and sorting

# - Both sorting modes (alphabetical and date)

# - Error handling scenarios

# - Edge cases and validation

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

3. Run `python sortIntoFoldersOfX.py`



### Advanced Integration

Use the `file_organizer.py` module for integration into larger applications:



```python

from file_organizer import FileOrganizer



organizer = FileOrganizer(

    source_path=Path("/path/to/media"),

    files_per_folder=10,

    extensions=['.mp4', '.mkv', '.avi']

)



result = organizer.organize_files()

print(f"Moved {result.files_moved} files")

```



## Contributing 🤝



We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.



For any questions, bug reports, feature requests, or security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues



No email or direct messaging support is available.



## License 📄



This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.



![License](https://img.shields.io/badge/license-MIT-blue.svg)



## Support & Contact 👋



For any questions, bug reports, feature requests, or security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues



No email or direct messaging support is available.



## Acknowledgments 🙏



Built with Python standard libraries to provide a lightweight, cross-platform file organization solution.

