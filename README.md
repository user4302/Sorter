# Sort Into Folders Of X

🗂️ Automatically organize media files into numbered folders with specified capacity

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.6%2B-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)

## Features ✨

- **Automatic File Organization**: Scans directories and distributes files into numbered folders
- **Customizable Capacity**: Specify exactly how many files per folder
- **Media File Support**: Focuses on .mp4 and .mkv video files
- **Alphabetical Sorting**: Files are organized alphabetically for consistency
- **Dual Interface**: Both command-line and GUI versions available
- **Recursive Scanning**: Searches through subdirectories automatically
- **Real-time Feedback**: Shows file movement progress during operation

## Tech Stack / Built With 🛠️

- **Python 3.x** - Core programming language
- **Tkinter** - GUI framework for user interface
- **OS Module** - File system operations and directory management
- **PyParsing** - Input parsing and validation

## Prerequisites

- Python 3.6 or higher
- Windows operating system
- No additional dependencies required (uses Python standard library)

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
python sortIntoFoldersOfX.py

# Follow the prompts:
# 1. Enter source folder path (e.g., D:\Videos\Movies)
# 2. Enter number of files per folder (e.g., 10)
```

### GUI Interface

```bash
# Run the GUI version
python gui.py
```

### Example Workflow

1. **Input Source Directory**: `D:\Media\UnsortedVideos`
2. **Files Per Folder**: `5`
3. **Result**: Creates folders like:
   - `1 (5 Files)`
   - `2 (5 Files)`
   - `3 (5 Files)`
   - ...and distributes video files alphabetically

## Project Structure 📂

```
sort-into-folders-of-x/
├── scripts/
│   ├── sortIntoFoldersOfX.py    # Main CLI application
│   └── gui.py                   # GUI interface
└── README.md                    # This documentation
```

## Configuration 🔧

The application uses interactive prompts for configuration:

- **Source Directory**: Path to folder containing media files
- **Files Per Folder**: Number of files to place in each created folder
- **File Types**: Currently supports .mp4 and .mkv files (hardcoded)

## Development / Running Locally 🏗️

```bash
# Ensure you're in the scripts directory
cd scripts

# Run CLI version
python sortIntoFoldersOfX.py

# Run GUI version
python gui.py
```

## Testing 🧪

Currently no automated tests are included. To test manually:

1. Create a test directory with sample .mp4/.mkv files
2. Run the application with different file counts per folder
3. Verify files are distributed correctly and alphabetically

## Building for Production 🏭

No build process required - the application runs directly from Python source files.

## Deployment 🚀

Simply copy the `scripts` folder to the target machine and ensure Python 3.6+ is installed.

## Contributing 🤝

For any questions, bug reports, feature requests, or security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues

## License 📄

This project is licensed under the MIT License - see the LICENSE file for details.

## Support & Contact 👋

For any questions, bug reports, feature requests, or security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues. No email or direct messaging support is available.

## Acknowledgments 🙏

Built with Python standard libraries to provide a lightweight file organization solution.
