# Google Takeout Media Separator

## Overview
A Python utility to help organize your Google Takeout exports. It automatically:
1.  **Extracts Zip Files**: Finds and unzips any `.zip` archives in your Takeout folder.
2.  **Separates Videos**: Identifies video files (MP4, MOV, etc.) mixed in with your photos.
3.  **Preserves Structure**: Moves videos to a separate folder while keeping the original folder hierarchy (e.g., `Year/Month/Event`).
4.  **Preserves Metadata**: Moves associated JSON metadata files along with the videos.

This tool is designed to help you upload your clean photo library to services like Amazon Photos (which might not filter out videos automatically) while keeping your videos safe in a separate archive.

## Usage

### 1. Prerequisities
- Python 3 installed on your system.

### 2. Run the Script
Open your terminal and run the script:

```bash
python3 separate_media.py /path/to/takeout_source 
``` 

Or specify a custom destination:

```bash
python3 separate_media.py /path/to/takeout_source /path/to/video_destination
```

**Arguments:**
- `source`: The folder containing your Google Takeout data.
- `destination` (Optional): The folder where you want your videos to be moved. If omitted, a `[Source]_Videos` folder will be created automatically next to the source.

### 3. Dry Run (Recommended)
Use the `--dry-run` flag to see what will happen without actually moving or extracting files:

```bash
python3 separate_media.py /path/to/takeout_source /path/to/video_destination --dry-run
```

## How it Works
1.  **Unzipping**: The script first looks for `.zip` files in the source directory. If found, it extracts them into a folder with the same name as the zip file.
2.  **Scanning**: It recursively scans the source directory for video files.
3.  **Moving**: It moves identified video files to the destination directory, creating subdirectories as needed to match the source structure.
4.  **Metadata**: It checks for `.json` files matching the video filename and moves them too.

## Supported Formats
- .mp4, .mov, .m4v, .avi, .mkv, .wmv, .flv, .webm, .mts, .3gp, .mpg, .mpeg, .m2ts
