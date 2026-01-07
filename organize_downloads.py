#!/usr/bin/env python3
"""
Downloads Folder Organizer
===========================
A robust, cross-platform script to automatically organize files in your Downloads folder
into categorized subfolders based on file extensions.

Author: Senior Python Automation Engineer
Version: 1.0.0
"""

import os
import shutil
import sys
from pathlib import Path
from collections import defaultdict
import argparse


# ========================= CONFIGURATION =========================

# Define file categories and their associated extensions
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov', '.wmv'],
    'Music': ['.mp3', '.wav', '.aac', '.flac', '.ogg'],
    'Documents': ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt'],
    'Compressed': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Programs': ['.exe', '.msi', '.dmg', '.apk'],
    'Code': ['.py', '.java', '.js', '.html', '.css', '.cpp', '.c', '.sql'],
    'Others': []  # Catch-all for unknown file types
}


# ========================= CORE FUNCTIONS =========================

def get_downloads_folder():
    """
    Automatically detect the current user's Downloads directory.
    
    Returns:
        Path: Path object pointing to the Downloads folder
    
    Raises:
        FileNotFoundError: If Downloads folder cannot be found
    """
    # Try to get the Downloads folder based on the operating system
    home = Path.home()
    
    # Standard Downloads path works for Windows, Mac, and most Linux distributions
    downloads = home / 'Downloads'
    
    if downloads.exists() and downloads.is_dir():
        return downloads
    
    # Fallback for some Linux distributions
    if sys.platform.startswith('linux'):
        alt_downloads = home / 'downloads'
        if alt_downloads.exists() and alt_downloads.is_dir():
            return alt_downloads
    
    raise FileNotFoundError(
        f"Could not locate Downloads folder. Expected path: {downloads}"
    )


def get_category_for_extension(extension):
    """
    Determine which category a file belongs to based on its extension.
    
    Args:
        extension (str): File extension (e.g., '.jpg')
    
    Returns:
        str: Category name (e.g., 'Images') or 'Others' if unknown
    """
    extension = extension.lower()
    
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    
    return 'Others'


def is_hidden_or_system_file(file_path):
    """
    Check if a file is hidden or a system file.
    
    Args:
        file_path (Path): Path to the file
    
    Returns:
        bool: True if file is hidden or system file, False otherwise
    """
    # Check if filename starts with a dot (Unix hidden files)
    if file_path.name.startswith('.'):
        return True
    
    # On Windows, check the hidden attribute
    if sys.platform == 'win32':
        try:
            import ctypes
            attrs = ctypes.windll.kernel32.GetFileAttributesW(str(file_path))
            # FILE_ATTRIBUTE_HIDDEN = 0x2, FILE_ATTRIBUTE_SYSTEM = 0x4
            return attrs != -1 and (attrs & 0x2 or attrs & 0x4)
        except Exception:
            # If we can't check, assume it's not hidden
            return False
    
    return False


def get_unique_filename(destination_folder, filename):
    """
    Generate a unique filename if a file with the same name already exists.
    Appends a number suffix before the extension (e.g., file(1).txt, file(2).txt).
    
    Args:
        destination_folder (Path): Target folder path
        filename (str): Original filename
    
    Returns:
        str: Unique filename that doesn't conflict with existing files
    """
    file_path = destination_folder / filename
    
    # If file doesn't exist, return original filename
    if not file_path.exists():
        return filename
    
    # Split filename into name and extension
    name = file_path.stem
    extension = file_path.suffix
    
    # Try incrementing numbers until we find an available name
    counter = 1
    while True:
        new_filename = f"{name}({counter}){extension}"
        new_path = destination_folder / new_filename
        
        if not new_path.exists():
            return new_filename
        
        counter += 1


def create_category_folders(base_path, dry_run=False):
    """
    Create category folders if they don't already exist.
    
    Args:
        base_path (Path): Base directory where folders should be created
        dry_run (bool): If True, only simulate the action
    
    Returns:
        dict: Dictionary mapping category names to their Path objects
    """
    category_paths = {}
    
    for category in FILE_CATEGORIES.keys():
        folder_path = base_path / category
        category_paths[category] = folder_path
        
        if not folder_path.exists():
            if dry_run:
                print(f"[DRY RUN] Would create folder: {folder_path}")
            else:
                try:
                    folder_path.mkdir(parents=True, exist_ok=True)
                    print(f"✓ Created folder: {category}")
                except Exception as e:
                    print(f"✗ Error creating folder '{category}': {e}")
    
    return category_paths


def organize_files(downloads_path, dry_run=False):
    """
    Main function to organize files in the Downloads folder.
    
    Args:
        downloads_path (Path): Path to the Downloads folder
        dry_run (bool): If True, only preview changes without moving files
    
    Returns:
        dict: Summary statistics of files moved per category
    """
    # Statistics tracking
    stats = defaultdict(int)
    errors = []
    
    # Create category folders
    print("\n" + "=" * 60)
    print("STEP 1: Creating category folders...")
    print("=" * 60)
    category_paths = create_category_folders(downloads_path, dry_run)
    
    # Get all items in Downloads folder
    print("\n" + "=" * 60)
    print("STEP 2: Scanning and organizing files...")
    print("=" * 60)
    
    try:
        items = list(downloads_path.iterdir())
    except PermissionError as e:
        print(f"✗ Permission denied accessing Downloads folder: {e}")
        return stats
    
    # Process only files (not folders)
    for item in items:
        # Skip if it's a directory
        if item.is_dir():
            continue
        
        # Skip hidden or system files
        if is_hidden_or_system_file(item):
            print(f"⊘ Skipped (hidden/system): {item.name}")
            continue
        
        # Determine the category
        extension = item.suffix
        category = get_category_for_extension(extension)
        
        # Get destination folder
        destination_folder = category_paths[category]
        
        # Handle duplicate filenames
        unique_filename = get_unique_filename(destination_folder, item.name)
        destination_path = destination_folder / unique_filename
        
        # Move the file (or simulate in dry-run mode)
        try:
            if dry_run:
                print(f"[DRY RUN] Would move: {item.name} → {category}/{unique_filename}")
                stats[category] += 1
            else:
                shutil.move(str(item), str(destination_path))
                print(f"✓ Moved: {item.name} → {category}/{unique_filename}")
                stats[category] += 1
        
        except Exception as e:
            error_msg = f"Failed to move {item.name}: {e}"
            errors.append(error_msg)
            print(f"✗ {error_msg}")
    
    # Print any errors encountered
    if errors:
        print("\n" + "=" * 60)
        print("ERRORS ENCOUNTERED:")
        print("=" * 60)
        for error in errors:
            print(f"  • {error}")
    
    return stats


def print_summary_report(stats, dry_run=False):
    """
    Print a clean summary report of the organization process.
    
    Args:
        stats (dict): Dictionary containing file counts per category
        dry_run (bool): Whether this was a dry-run operation
    """
    print("\n" + "=" * 60)
    print("SUMMARY REPORT")
    print("=" * 60)
    
    if dry_run:
        print("⚠ DRY RUN MODE - No files were actually moved\n")
    
    total_files = sum(stats.values())
    
    if total_files == 0:
        print("No files were organized. Downloads folder may be empty or ")
        print("contains only folders and hidden/system files.")
    else:
        print(f"Total files {'to be moved' if dry_run else 'moved'}: {total_files}\n")
        print("Breakdown by category:")
        print("-" * 40)
        
        for category in sorted(FILE_CATEGORIES.keys()):
            count = stats.get(category, 0)
            if count > 0:
                bar = "█" * min(count, 50)  # Visual bar (max 50 chars)
                print(f"  {category:15} : {count:4} files  {bar}")
        
        print("-" * 40)
    
    print("=" * 60)


# ========================= MAIN EXECUTION =========================

def main():
    """
    Main entry point for the script.
    Parses command-line arguments and executes the organization process.
    """
    # Set up command-line argument parser
    parser = argparse.ArgumentParser(
        description='Organize your Downloads folder into categorized subfolders.',
        epilog='Example: python organize_downloads.py --dry-run'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview changes without actually moving files'
    )
    
    parser.add_argument(
        '--path',
        type=str,
        help='Specific directory to organize (overrides default Downloads folder)'
    )
    
    args = parser.parse_args()
    
    # Print header
    print("\n" + "=" * 60)
    print("DOWNLOADS FOLDER ORGANIZER")
    print("=" * 60)
    
    if args.dry_run:
        print("⚠ Running in DRY-RUN mode - no files will be moved")
    
    try:
        # Get target folder path
        if args.path:
            downloads_path = Path(args.path).resolve()
            if not downloads_path.exists() or not downloads_path.is_dir():
                raise FileNotFoundError(f"Path not found or not a directory: {args.path}")
            print(f"📁 Target folder: {downloads_path}")
        else:
            downloads_path = get_downloads_folder()
            print(f"📁 Downloads folder: {downloads_path}")
        
        # Organize the files
        stats = organize_files(downloads_path, dry_run=args.dry_run)
        
        # Print summary report
        print_summary_report(stats, dry_run=args.dry_run)
        
        # Success message
        if not args.dry_run and sum(stats.values()) > 0:
            print("\n✓ Organization complete! Your Downloads folder is now tidy.")
        
    except FileNotFoundError as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\n⚠ Operation cancelled by user.")
        sys.exit(0)
    
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
