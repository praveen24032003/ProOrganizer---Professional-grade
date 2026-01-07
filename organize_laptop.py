#!/usr/bin/env python3
"""
Laptop-Wide File Organizer
===========================
A robust, cross-platform script to automatically organize files across your laptop
into categorized subfolders while safely excluding system directories.

Author: Senior Python Automation Engineer
Version: 2.0.0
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

# System directories to ALWAYS exclude (for safety)
SYSTEM_EXCLUSIONS = {
    'Windows',
    'Program Files',
    'Program Files (x86)',
    'ProgramData',
    'AppData',
    '$Recycle.Bin',
    '$RECYCLE.BIN',
    'System Volume Information',
    'Recovery',
    'PerfLogs',
    'Boot',
    'msdia80.dll',
    '.git',
    '.vscode',
    'node_modules',
    '__pycache__',
    '.cache',
    'temp',
    'tmp'
}


# ========================= CORE FUNCTIONS =========================

def get_user_directories():
    """
    Get standard user directories (Desktop, Documents, Downloads, etc.).
    
    Returns:
        list: List of Path objects for user directories
    """
    home = Path.home()
    user_dirs = []
    
    # Common user directories
    potential_dirs = ['Desktop', 'Documents', 'Downloads', 'Pictures', 'Videos', 'Music']
    
    for dir_name in potential_dirs:
        dir_path = home / dir_name
        if dir_path.exists() and dir_path.is_dir():
            user_dirs.append(dir_path)
    
    return user_dirs


def is_system_path(path):
    """
    Check if a path is a system directory that should be excluded.
    
    Args:
        path (Path): Path to check
    
    Returns:
        bool: True if path should be excluded, False otherwise
    """
    path_str = str(path).lower()
    
    for exclusion in SYSTEM_EXCLUSIONS:
        if exclusion.lower() in path_str:
            return True
    
    return False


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
                print(f"  [DRY RUN] Would create folder: {folder_path}")
            else:
                try:
                    folder_path.mkdir(parents=True, exist_ok=True)
                    print(f"  ✓ Created folder: {category}")
                except Exception as e:
                    print(f"  ✗ Error creating folder '{category}': {e}")
    
    return category_paths


def organize_directory(dir_path, dry_run=False, stats=None):
    """
    Organize files in a single directory.
    
    Args:
        dir_path (Path): Directory to organize
        dry_run (bool): If True, only preview changes
        stats (dict): Statistics dictionary to update
    
    Returns:
        dict: Updated statistics
    """
    if stats is None:
        stats = defaultdict(int)
    
    errors = []
    
    print(f"\n{'─' * 60}")
    print(f"📁 Organizing: {dir_path}")
    print(f"{'─' * 60}")
    
    # Create category folders
    category_paths = create_category_folders(dir_path, dry_run)
    
    # Get all items in directory (root level only)
    try:
        items = list(dir_path.iterdir())
    except PermissionError as e:
        print(f"  ✗ Permission denied: {e}")
        return stats
    
    # Process only files (not folders)
    file_count = 0
    for item in items:
        # Skip if it's a directory
        if item.is_dir():
            continue
        
        # Skip hidden or system files
        if is_hidden_or_system_file(item):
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
                print(f"  [DRY RUN] Would move: {item.name} → {category}/")
                stats[category] += 1
                file_count += 1
            else:
                shutil.move(str(item), str(destination_path))
                print(f"  ✓ Moved: {item.name} → {category}/")
                stats[category] += 1
                file_count += 1
        
        except Exception as e:
            error_msg = f"Failed to move {item.name}: {e}"
            errors.append(error_msg)
            print(f"  ✗ {error_msg}")
    
    if file_count == 0:
        print(f"  ℹ No files to organize in this directory")
    
    # Print any errors encountered
    if errors:
        print(f"\n  {'─' * 40}")
        print(f"  ERRORS:")
        for error in errors:
            print(f"    • {error}")
    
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
        print("No files were organized.")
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
        description='Organize files across your laptop into categorized subfolders.',
        epilog='Example: python organize_laptop.py --dry-run'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview changes without actually moving files'
    )
    
    parser.add_argument(
        '--user-dirs',
        action='store_true',
        help='Organize standard user directories (Desktop, Documents, Downloads, etc.)'
    )
    
    parser.add_argument(
        '--all-drives',
        action='store_true',
        help='Organize all available drives (excluding system directories)'
    )
    
    args = parser.parse_args()
    
    # Print header
    print("\n" + "=" * 60)
    print("LAPTOP-WIDE FILE ORGANIZER")
    print("=" * 60)
    
    if args.dry_run:
        print("⚠ Running in DRY-RUN mode - no files will be moved")
    
    print("\n🛡️  System directories will be automatically excluded for safety")
    
    try:
        target_dirs = []
        
        if args.user_dirs:
            # Get user directories
            target_dirs = get_user_directories()
            print(f"\n📂 Target: User directories ({len(target_dirs)} found)")
        
        elif args.all_drives:
            # Get all available drives
            if sys.platform == 'win32':
                # Windows - check common drive letters
                for letter in 'CDEFGHIJKLMNOPQRSTUVWXYZ':
                    drive = Path(f"{letter}:\\")
                    if drive.exists():
                        target_dirs.append(drive)
                print(f"\n💾 Target: All drives ({len(target_dirs)} found)")
            else:
                # Unix-like - use root
                target_dirs = [Path('/')]
                print(f"\n💾 Target: Root filesystem")
        
        else:
            # Default to user directories
            target_dirs = get_user_directories()
            print(f"\n📂 Target: User directories (default) ({len(target_dirs)} found)")
        
        if not target_dirs:
            print("\n✗ No directories found to organize.")
            sys.exit(1)
        
        # Display directories to be organized
        print("\nDirectories to organize:")
        for dir_path in target_dirs:
            print(f"  • {dir_path}")
        
        # Organize each directory
        print("\n" + "=" * 60)
        print("ORGANIZING FILES")
        print("=" * 60)
        
        global_stats = defaultdict(int)
        
        for dir_path in target_dirs:
            # Skip system directories
            if is_system_path(dir_path):
                print(f"\n⊘ Skipping system directory: {dir_path}")
                continue
            
            # Organize this directory
            global_stats = organize_directory(dir_path, dry_run=args.dry_run, stats=global_stats)
        
        # Print summary report
        print_summary_report(global_stats, dry_run=args.dry_run)
        
        # Success message
        if not args.dry_run and sum(global_stats.values()) > 0:
            print("\n✓ Organization complete! Your laptop is now tidy.")
        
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
