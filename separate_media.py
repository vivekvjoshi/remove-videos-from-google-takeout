#!/usr/bin/env python3
import os
import shutil
import argparse
from pathlib import Path
import sys

# Supported video extensions
VIDEO_EXTENSIONS = {
    '.mp4', '.mov', '.m4v', '.avi', '.mkv', '.wmv', 
    '.flv', '.webm', '.mts', '.3gp', '.mpg', '.mpeg', '.m2ts'
}

def is_video(filename):
    return Path(filename).suffix.lower() in VIDEO_EXTENSIONS

def move_file(src_path, dest_root, src_root, dry_run=False):
    """
    Moves a file from src_path to a corresponding path under dest_root,
    mirroring the directory structure relative to src_root.
    """
    rel_path = src_path.relative_to(src_root)
    dest_path = dest_root / rel_path
    
    if dry_run:
        print(f"[DRY RUN] Move: {src_path} -> {dest_path}")
    else:
        # Create parent directory if it doesn't exist
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            shutil.move(str(src_path), str(dest_path))
            print(f"Moved: {src_path} -> {dest_path}")
        except Exception as e:
            print(f"Error moving {src_path}: {e}")
            return False
    return True

def main():
    parser = argparse.ArgumentParser(description="Clean up Google Takeout: Separate videos from photos.")
    parser.add_argument("source", help="Path to the Google Takeout folder (containing photos and videos)")
    parser.add_argument("destination", nargs='?', help="Path to the destination folder for videos (optional, defaults to [Source]_Videos)")
    parser.add_argument("--dry-run", action="store_true", help="Simulate the moves without actually moving files")
    
    args = parser.parse_args()
    
    source_dir = Path(args.source).resolve()
    
    if not source_dir.exists():
        print(f"Error: Source directory '{source_dir}' does not exist.")
        sys.exit(1)

    # Determine destination
    if args.destination:
        dest_dir = Path(args.destination).resolve()
    else:
        # Auto-generate destination name: source_Videos
        dest_dir = source_dir.parent / f"{source_dir.name}_Videos"
        print(f"No destination specified. Auto-selecting: {dest_dir}")
        
    print(f"Scanning '{source_dir}' for videos...")
    print(f"Videos will be moved to '{dest_dir}'")
    
    if args.dry_run:
        print("--- DRY RUN MODE: No files will be moved -----")
    else:
        # Create destination directory explicitly
        if not dest_dir.exists():
            try:
                dest_dir.mkdir(parents=True, exist_ok=True)
                print(f"Created destination directory: {dest_dir}")
            except Exception as e:
                print(f"Error creating destination directory '{dest_dir}': {e}")
                sys.exit(1)
    
    # Pre-scan for zip files and extract them
    zip_files = list(source_dir.rglob('*.zip'))
    if zip_files:
        print(f"Found {len(zip_files)} zip files. Extracting...")
        for zip_file in zip_files:
            extract_dir = zip_file.parent / zip_file.stem
            if not args.dry_run:
                try:
                    import zipfile
                    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
                        zip_ref.extractall(extract_dir)
                    print(f"Extracted: {zip_file} -> {extract_dir}")
                except Exception as e:
                    print(f"Error extracting {zip_file}: {e}")
            else:
                 print(f"[DRY RUN] Extract: {zip_file} -> {extract_dir}")

    video_count = 0
    json_count = 0
    
    # Walk through the source directory
    for root, dirs, files in os.walk(source_dir):
        root_path = Path(root)
        
        # Skip the destination directory if it's inside source
        if dest_dir in root_path.parents or root_path == dest_dir:
            continue
            
        for file in files:
            file_path = root_path / file
            
            if is_video(file):
                # Move the video file
                if move_file(file_path, dest_dir, source_dir, args.dry_run):
                    video_count += 1
                
                    # Check for associated JSON sidecar file
                    json_sidecar = file_path.parent / (file_path.name + '.json')
                    if json_sidecar.exists():
                       if move_file(json_sidecar, dest_dir, source_dir, args.dry_run):
                           json_count += 1

    print("-" * 40)
    if args.dry_run:
        print(f"Dry run complete. Found {video_count} videos and {json_count} related JSON files to move.")
    else:
        print(f"Operation complete. Moved {video_count} videos and {json_count} related JSON files.")

if __name__ == "__main__":
    main()
