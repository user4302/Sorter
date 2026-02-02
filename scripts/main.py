#!/usr/bin/env python3
"""
Sorter - Main Entry Point

This is the main entry point for the Sorter application.
It provides a command-line interface for organizing files with multiple sorting strategies.

Usage:
    python main.py
"""

import sys
import logging
from pathlib import Path

# Import the core organizer class and constants
from sorter.core.organizer import MediaFileOrganizer
from sorter.utils.constants import FILE_TYPE_CATEGORIES, FOLDER_NAME_TEMPLATE, MAX_FILES_PER_FOLDER_WARNING, SORT_ALPHABETICAL, SORT_BY_DATE

def collect_user_preferences():
    """Collect and validate user input for file organization.
    
    Prompts the user for:
    1. Source directory path
    2. Organization type (number per folder or by date)
    3. Number of files per folder (if applicable)
    4. File type category
    5. Sorting mode (alphabetical, by date, by size, or by file type)
    6. Metadata extraction preference
    
    Returns:
        tuple: (source_path, files_per_folder, file_type_category, sort_mode, organization_type, enable_metadata)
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
    
    # Get organization type
    while True:
        print("\nChoose organization type:")
        print("1. Number per folder (e.g., 'Folder 1 (10 Files)')")
        print("2. By date (Year/Month/Day structure)")
        org_choice = input("Enter choice (1 or 2): ").strip()
        
        if org_choice == "2":
            organization_type = "date"
            files_per_folder = None  # Not applicable for date organization
            print("Files will be organized by date: Year/Month/Day")
            break
        elif org_choice == "1":
            organization_type = "number"
            # Get files per folder for number-based organization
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
            print(f"Files will be organized in groups of {files_per_folder}")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue
    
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
    
    # Get sorting mode (only for number-based organization)
    sort_mode = SORT_ALPHABETICAL  # Default
    if organization_type == "number":
        while True:
            print("\nChoose sorting mode:")
            print("1. Alphabetical (default)")
            print("2. By date (oldest to newest)")
            print("3. By size (smallest to largest)")
            print("4. By file type")
            sort_choice = input("Enter choice (1-4): ").strip()
            
            if sort_choice == "2":
                sort_mode = SORT_BY_DATE
                print("Files will be sorted by modification date (oldest to newest)")
                break
            elif sort_choice == "3":
                sort_mode = "size"
                print("Files will be sorted by size (smallest to largest)")
                break
            elif sort_choice == "4":
                sort_mode = "file_type"
                print("Files will be sorted by file type")
                break
            elif sort_choice == "1" or sort_choice == "":
                sort_mode = SORT_ALPHABETICAL
                print("Files will be sorted alphabetically")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 4.")
                continue
    else:
        # For date organization, always sort by date
        sort_mode = SORT_BY_DATE
        print("Files will be sorted by modification date (oldest to newest)")
    
    # Get metadata extraction preference
    while True:
        print("\nEnable metadata extraction? (Enhanced file information)")
        print("1. Yes (recommended)")
        print("2. No")
        metadata_choice = input("Enter choice (1 or 2): ").strip()
        
        if metadata_choice == "1" or metadata_choice == "":
            enable_metadata = True
            print("Metadata extraction enabled")
            break
        elif metadata_choice == "2":
            enable_metadata = False
            print("Metadata extraction disabled")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue
    
    return source_path, files_per_folder, file_type_category, sort_mode, organization_type, enable_metadata

def run_organization():
    """Execute a single file organization operation."""
    try:
        print("=== Media File Organizer ===")
        print("Organize your media files into numbered folders with custom sorting and filtering.")
        print()
        
        source_path, files_per_folder, file_type_category, sort_mode, organization_type, enable_metadata = collect_user_preferences()
        
        # Display operation summary
        category_name = FILE_TYPE_CATEGORIES[file_type_category]['name']
        if organization_type == "date":
            print(f'\nOrganizing {category_name.lower()} in {source_path} by date (Year/Month/Day)\n')
        else:
            sort_descriptions = {
                SORT_ALPHABETICAL: "alphabetically",
                SORT_BY_DATE: "by date (oldest to newest)",
                "size": "by size (smallest to largest)",
                "file_type": "by file type"
            }
            sort_description = sort_descriptions.get(sort_mode, "alphabetically")
            print(f'\nMaking folders of {files_per_folder} {category_name.lower()} in {source_path}, sorted {sort_description}\n')
        
        # Create organizer and run organization
        organizer = MediaFileOrganizer(source_path, files_per_folder, sort_mode, file_type_category, enable_metadata)
        
        if organization_type == "date":
            result = organizer.organize_files_by_date()
        else:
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
            
        return True
            
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return False
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        return False

def main():
    """Main entry point with menu loop."""
    while True:
        try:
            # Clear screen for better UX (optional)
            import os
            os.system('cls' if os.name == 'nt' else 'clear')
            
            success = run_organization()
            
            if success:
                print("\nDONE")
            else:
                print("\nOperation completed with issues or was cancelled.")
            
            # Ask user if they want to continue
            print("\n" + "="*50)
            choice = input("Would you like to organize another folder? (y/n): ").strip().lower()
            
            if choice in ['n', 'no', 'exit', 'quit']:
                print("\nThank you for using Media File Organizer!")
                break
            elif choice in ['y', 'yes', '']:
                continue  # Loop back to main menu
            else:
                print("Invalid choice. Exiting...")
                break
                
        except KeyboardInterrupt:
            print("\n\nExiting Media File Organizer...")
            break
        except Exception as e:
            print(f"\nUnexpected error in main loop: {e}")
            choice = input("Continue anyway? (y/n): ").strip().lower()
            if choice not in ['y', 'yes']:
                break

if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    
    main()
