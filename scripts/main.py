#!/usr/bin/env python3
"""
Sorter - Clean Main Entry Point with Intuitive Flow

Simple 3-step process:
1. Choose folder
2. Choose preset OR customize
3. Execute
"""

import sys
import logging
from pathlib import Path

from sorter.core.organizer import MediaFileOrganizer
from sorter.utils.constants import FILE_TYPE_CATEGORIES, SORT_ALPHABETICAL, SORT_BY_DATE

def show_main_menu():
    """Show the main menu with clear options."""
    print("=" * 60)
    print("🗂️  SORTER - SMART FILE ORGANIZER")
    print("=" * 60)
    print()
    print("Choose how you want to organize your files:")
    print()
    
    print("🚀 QUICK PRESETS (Recommended for most users):")
    print("1. 📸 Photos by Date      - Organize images by date with EXIF data")
    print("2. 🎵 Music by Type       - Group audio files by format")
    print("3. 📄 Documents by Type   - Group documents by format")
    print("4. 🎬 Videos by Size       - Group videos by file size")
    print("5. 📁 All Files Alphabetical - Sort everything A-Z")
    print()
    
    print("🔧 CUSTOM ORGANIZATION:")
    print("6. Create custom organization plan")
    print()
    
    print("0. Exit")
    print("=" * 60)

def show_custom_menu():
    """Show custom organization options."""
    print("\n" + "=" * 50)
    print("🔧 CUSTOM ORGANIZATION")
    print("=" * 50)
    print()
    
    print("Step 1: Choose organization method:")
    print("A. Number per folder (e.g., 10 files per folder)")
    print("B. By date (Year/Month/Day structure)")
    print()
    
    print("Step 2: Choose file types:")
    print("1. All files")
    print("2. Videos only")
    print("3. Audio only") 
    print("4. Images only")
    print("5. Documents only")
    print("6. Archives only")
    print()
    
    print("Step 3: Choose sorting:")
    print("1. Alphabetical (A-Z)")
    print("2. By date (oldest to newest)")
    print("3. By size (smallest to largest)")
    print("4. By file type")
    print()
    
    print("Step 4: Options:")
    print("Y. Enable metadata extraction")
    print("N. Disable metadata extraction")
    print()
    
    print("0. Back to main menu")
    print("=" * 50)

def get_source_folder():
    """Get source folder from user."""
    while True:
        print("\n📁 Enter the folder path you want to organize:")
        source_input = input("Path: ").strip().strip('"\'')
        
        if not source_input:
            print("❌ Path cannot be empty")
            continue
        
        source_path = Path(source_input)
        if not source_path.exists():
            print(f"❌ Path does not exist: {source_path}")
            continue
        elif not source_path.is_dir():
            print("❌ Path must be a directory, not a file")
            continue
        
        print(f"✅ Selected: {source_path}")
        return source_path

def run_preset_organizer(source_path, preset_choice):
    """Run preset organization."""
    presets = {
        '1': {  # Photos by Date
            'name': 'Photos by Date',
            'files': None,
            'category': '4',  # Images
            'sort': SORT_BY_DATE,
            'type': 'date',
            'metadata': True,
            'description': 'Organizing images by date with EXIF data'
        },
        '2': {  # Music by Type
            'name': 'Music by Type',
            'files': 50,
            'category': '3',  # Audio
            'sort': 'file_type',
            'type': 'number',
            'metadata': True,
            'description': 'Grouping audio files by format with metadata'
        },
        '3': {  # Documents by Type
            'name': 'Documents by Type',
            'files': 20,
            'category': '5',  # Documents
            'sort': 'file_type',
            'type': 'number',
            'metadata': True,
            'description': 'Grouping documents by format with content analysis'
        },
        '4': {  # Videos by Size
            'name': 'Videos by Size',
            'files': 10,
            'category': '2',  # Videos
            'sort': 'size',
            'type': 'number',
            'metadata': True,
            'description': 'Grouping videos by size with metadata'
        },
        '5': {  # All Files Alphabetical
            'name': 'All Files Alphabetical',
            'files': 25,
            'category': '1',  # All
            'sort': SORT_ALPHABETICAL,
            'type': 'number',
            'metadata': False,
            'description': 'Sorting all files alphabetically'
        }
    }
    
    preset = presets.get(preset_choice)
    if not preset:
        return None
    
    print(f"\n🚀 Running preset: {preset['name']}")
    print(f"📋 {preset['description']}")
    
    return (source_path, preset['files'], preset['category'], 
            preset['sort'], preset['type'], preset['metadata'])

def run_custom_organizer(source_path):
    """Run custom organization with step-by-step choices."""
    show_custom_menu()
    
    while True:
        choice = input("\nEnter your choice (A/B, 1-6, Y/N, or 0): ").strip().upper()
        
        if choice == '0':
            return None
        
        # Step 1: Organization method
        if choice in ['A', 'B']:
            org_method = choice
            break
        else:
            print("❌ Please choose A or B for organization method")
            continue
    
    # Step 2: File type
    while True:
        file_choice = input("Choose file type (1-6): ").strip()
        if file_choice in ['1', '2', '3', '4', '5', '6']:
            break
        else:
            print("❌ Please choose 1-6")
    
    # Step 3: Sorting
    while True:
        sort_choice = input("Choose sorting (1-4): ").strip()
        if sort_choice in ['1', '2', '3', '4']:
            break
        else:
            print("❌ Please choose 1-4")
    
    # Step 4: Metadata
    while True:
        meta_choice = input("Enable metadata? (Y/N): ").strip().upper()
        if meta_choice in ['Y', 'N']:
            break
        else:
            print("❌ Please choose Y or N")
    
    # Convert choices to parameters
    if org_method == 'A':
        # Number per folder
        while True:
            try:
                files_per_folder = int(input("Files per folder: "))
                if files_per_folder > 0:
                    break
                else:
                    print("❌ Must be greater than 0")
            except ValueError:
                print("❌ Please enter a number")
        
        organization_type = "number"
    else:
        # By date
        files_per_folder = None
        organization_type = "date"
    
    # Convert sorting choice
    sort_map = {'1': SORT_ALPHABETICAL, '2': SORT_BY_DATE, '3': 'size', '4': 'file_type'}
    sort_mode = sort_map[sort_choice]
    
    # Convert metadata choice
    enable_metadata = meta_choice == 'Y'
    
    return (source_path, files_per_folder, file_choice, sort_mode, organization_type, enable_metadata)

def execute_organization(params):
    """Execute the organization with given parameters."""
    if not params:
        return False
    
    source_path, files_per_folder, file_type_category, sort_mode, organization_type, enable_metadata = params
    
    # Show what we're about to do
    category_name = FILE_TYPE_CATEGORIES[file_type_category]['name']
    
    print("\n" + "=" * 50)
    print("🚀 EXECUTING ORGANIZATION")
    print("=" * 50)
    
    if organization_type == "date":
        print(f"📅 Organizing {category_name.lower()} by date (Year/Month/Day)")
        print(f"📁 Source: {source_path}")
    else:
        sort_descriptions = {
            SORT_ALPHABETICAL: "alphabetically",
            SORT_BY_DATE: "by date",
            "size": "by size",
            "file_type": "by file type"
        }
        sort_desc = sort_descriptions.get(sort_mode, "alphabetically")
        print(f"📁 Making folders of {files_per_folder} {category_name.lower()}")
        print(f"🔄 Sorted {sort_desc}")
        print(f"📁 Source: {source_path}")
    
    print(f"📊 Metadata: {'Enabled' if enable_metadata else 'Disabled'}")
    print()
    
    # Create organizer and run
    try:
        organizer = MediaFileOrganizer(source_path, files_per_folder, sort_mode, file_type_category, enable_metadata)
        
        if organization_type == "date":
            result = organizer.organize_files_by_date()
        else:
            result = organizer.organize_files_into_folders()
        
        # Show results
        print("\n" + "=" * 50)
        print("📊 RESULTS")
        print("=" * 50)
        
        if result.success:
            print(f"✅ SUCCESS!")
            print(f"📁 Files moved: {result.files_moved}")
            print(f"📂 Folders created: {result.folders_created}")
            print(f"📈 Success rate: {result.success_rate:.1f}%")
        else:
            print(f"❌ COMPLETED WITH ERRORS:")
            for error in organizer.errors:
                print(f"  - {error}")
        
        if result.files_failed > 0:
            print(f"⚠️  {result.files_failed} files failed to move")
        
        return result.success
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

def main():
    """Main application loop."""
    while True:
        try:
            # Clear screen
            import os
            os.system('cls' if os.name == 'nt' else 'clear')
            
            show_main_menu()
            
            choice = input("\nEnter your choice (0-6): ").strip()
            
            if choice == '0':
                print("\n👋 Thanks for using Sorter!")
                break
            
            if choice not in ['1', '2', '3', '4', '5', '6']:
                print("❌ Invalid choice. Please try again.")
                input("Press Enter to continue...")
                continue
            
            # Get source folder
            source_path = get_source_folder()
            
            # Get organization parameters
            if choice in ['1', '2', '3', '4', '5']:
                # Quick presets
                params = run_preset_organizer(source_path, choice)
            else:
                # Custom organization
                params = run_custom_organizer(source_path)
            
            if params is None:
                continue  # User went back
            
            # Execute organization
            success = execute_organization(params)
            
            # Ask to continue
            print("\n" + "=" * 50)
            if success:
                print("✅ Organization completed!")
            else:
                print("⚠️  Organization completed with issues.")
            
            continue_choice = input("\nOrganize another folder? (y/n): ").strip().lower()
            if continue_choice not in ['y', 'yes', '']:
                break
                
        except KeyboardInterrupt:
            print("\n\n👋 Exiting Sorter...")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
            input("Press Enter to continue...")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    main()
