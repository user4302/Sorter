import os.path
from os import path
import shutil
import sys
from pathlib import Path
# import tkinter as tk
# import gui

# Configuration constants
SUPPORTED_EXTENSIONS = ['.mp4', '.mkv']
FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"
MAX_FILES_PER_FOLDER_WARNING = 1000

isAnInvalidDirectory = True
fileCounter = 0
folderNumber = 1
fileAndFolderList = []
directoryExists = False

# get and validate the user input for the source directory
while isAnInvalidDirectory:
    source_input = input("Input the source folder path: ")
    if not source_input.strip():
        print('Path cannot be empty. Please enter a valid path')
        continue
    
    sourceOfFiles = Path(source_input)
    if (not sourceOfFiles.exists()):
        print('Invalid path, Please enter a valid path')
        isAnInvalidDirectory = True
    elif (not sourceOfFiles.is_dir()):
        print('Path must be a directory, not a file')
        isAnInvalidDirectory = True
    else:
        isAnInvalidDirectory = False

# get and validate the user input for the number of files per folder
while True:
    try:
        numberOfFilesPerFolder = int(input("Input number of files per folder: "))
        if numberOfFilesPerFolder <= 0:
            print("Number of files per folder must be greater than 0.")
            continue
        if numberOfFilesPerFolder > MAX_FILES_PER_FOLDER_WARNING:
            print("Warning: Large number of files per folder may be unwieldy. Continue? (y/n)")
            confirm = input().lower()
            if confirm != 'y':
                continue
    except ValueError:
        print("Invalid input, only integers are allowed.")
        continue
    else:
        break

print(f'\nMaking folders of {numberOfFilesPerFolder} files in {sourceOfFiles}\n')

# get all files in directory and sub directories and add into an array of objects
for path, subdirs, files in os.walk(sourceOfFiles):
    files.sort()
    for file in files:
        if any(file.endswith(ext) for ext in SUPPORTED_EXTENSIONS):
            fileAndFolderList.append({'path': Path(path), 'file': file})

# sort objects in array according to file name
def customSort(k): return k['file']
fileAndFolderList.sort(key=customSort)

# iterate array of objects
for object in fileAndFolderList:
    # create new directory if not existing
    newDirectory = sourceOfFiles / FOLDER_NAME_TEMPLATE.format(index=folderNumber, count=numberOfFilesPerFolder)
    if(not newDirectory.exists()):
        directoryExists = False
        newDirectory.mkdir()
    else:
        directoryExists = True

    # update folder number based on count of files moved up to not
    fileCounter += 1
    if (fileCounter == numberOfFilesPerFolder):
        folderNumber += 1
        fileCounter = 0

    # carry out file move with error handling
    source_file = object['path'] / object['file']
    dest_file = newDirectory / object['file']
    
    try:
        shutil.move(str(source_file), str(dest_file))
        print(f"MOVING:\t\t{source_file}\t=>\t{dest_file}")
    except OSError as e:
        print(f"ERROR: Failed to move {source_file} to {dest_file}: {e}")
        print(f"Continuing with next file...")
        continue
print("\nDONE")
input("Press any key to end.")