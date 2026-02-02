#!/usr/bin/env python3
"""
Media File Organizer - Main Entry Point

This is the main entry point for the Media File Organizer application.
It provides a command-line interface for organizing media files into numbered folders.

Usage:
    python main.py
"""

import sys
import logging
from pathlib import Path

# Import the core organizer class
from media_file_organizer import MediaFileOrganizer, FILE_TYPE_CATEGORIES, FOLDER_NAME_TEMPLATE, MAX_FILES_PER_FOLDER_WARNING

def collect_user_preferences():
    """Collect and validate user input for file organization.
    
    Prompts the user for:
    1. Source directory path
    2. Number of files per folder
    3. File type category
    4. Sorting mode (alphabetical or by date)
    
    Returns:
        tuple: (source_path, files_per_folder, file_type_category, sort_mode)
    """
    # Get source directory
    while True:
        source_input = input("Input the source folder path: ")
        if not source_input.strip():
            print('Path cannot be empty. Please enter a valid path')
            continue
        
        source_path = Path(source_input)
        if not source_path.exists():
            print('Invalid path, Please enter a valid path')
            continue
        elif not source_path.is_dir():
            print('Path must be a directory, not a file')
            continue
        else:
            break
    
    # Get files per folder
    while True:
        try:
            files_per_folder = int(input("Input number of files per folder: "))
            if files_per_folder <= 0:
                print("Number of files per folder must be greater than 0.")
                continue
            if files_per_folder > MAX_FILES_PER_FOLDER_WARNING:
                print("Warning: Large number of files per folder may be unwieldy. Continue? (y/n)")
                confirm = input().lower()
                if confirm != 'y':
                    continue
        except ValueError:
            print("Invalid input, only integers are allowed.")
            continue
        else:
            break
    
    # Get file type category
    while True:
        print("\nChoose file type category:")
        for key, category in FILE_TYPE_CATEGORIES.items():
            print(f"{key}. {category['name']}")
        category_choice = input("Enter choice (1-6): ").strip()
        
        if category_choice in FILE_TYPE_CATEGORIES:
            file_type_category = category_choice
            category_name = FILE_TYPE_CATEGORIES[category_choice]['name']
            print(f"Files will be organized: {category_name}")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            continue
    
    # Get sorting mode
    while True:
        print("\nChoose sorting mode:")
        print("1. Alphabetical (default)")
        print("2. By date (oldest to newest)")
        sort_choice = input("Enter choice (1 or 2): ").strip()
        
        if sort_choice == "2":
            sort_mode = MediaFileOrganizer.SORT_BY_DATE
            print("Files will be sorted by modification date (oldest to newest)")
            break
        elif sort_choice == "1" or sort_choice == "":
            sort_mode = MediaFileOrganizer.SORT_ALPHABETICAL
            print("Files will be sorted alphabetically")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue
    
    return source_path, files_per_folder, file_type_category, sort_mode

def main():
    """Main entry point for the file organization application.
    
    Handles the overall program flow:
    1. Collects user input
    2. Creates MediaFileOrganizer instance
    3. Executes file organization
    4. Displays results
    5. Handles exceptions and cleanup
    """
    try:
        print("=== Media File Organizer ===")
        print("Organize your media files into numbered folders with custom sorting and filtering.")
        print()
        
        source_path, files_per_folder, file_type_category, sort_mode = collect_user_preferences()
        
        # Display operation summary
        category_name = FILE_TYPE_CATEGORIES[file_type_category]['name']
        sort_description = "by date (oldest to newest)" if sort_mode == MediaFileOrganizer.SORT_BY_DATE else "alphabetically"
        print(f'\nMaking folders of {files_per_folder} {category_name.lower()} in {source_path}, sorted {sort_description}\n')
        
        # Create organizer and run organization
        organizer = MediaFileOrganizer(source_path, files_per_folder, sort_mode, file_type_category)
        result = organizer.organize_files_into_folders()
        
        # Display operation results
        if result.success:
            print(f"\n✅ SUCCESS!")
            print(f"Files moved: {result.files_moved}")
            print(f"Folders created: {result.folders_created}")
        else:
            print(f"\n❌ COMPLETED WITH ERRORS:")
            for error in organizer.errors:
                print(f"  - {error}")
        
        # Show warning if any files failed to move
        if result.files_failed > 0:
            print(f"\n⚠️  {result.files_failed} files failed to move")
            
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)
    
    print("\nDONE")
    input("Press any key to end.")

if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    
    main()
