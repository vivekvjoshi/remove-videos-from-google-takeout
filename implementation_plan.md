# Implementation Plan - Google Takeout Media Separator

## Goal 
Separate video files from a Google Takeout directory (which contains photos and videos mixed together) into a separate directory tree, preserving the original folder structure. This allows the user to upload only the photos folder to Amazon Photos while archiving the videos separately.

## Proposed Solution
A Python script `separate_media.py` that handles the organization.

### Features
1.  **Recursive Scanning**: traverse the user's Google Takeout directory.
2.  **File Identification**: Identify video files based on common extensions (MP4, MOV, AVI, etc.).
3.  **Structure Preservation**: Move videos to a target folder (e.g., `videos/`) while mirroring the relative path (e.g., `Takeout/Google Photos/2023/` -> `videos/Google Photos/2023/`).
4.  **Metadata Handling**: Attempt to move associated JSON sidecar files (e.g., `video.mp4.json`) along with the video to preserve metadata context.
5.  **Zip Extraction**: Automatically extract `.zip` files found in the source directory before processing.
6.  **Safety**: detailed logging of moves; dry-run mode option (defaulting to safe execution first?). I will implement a `--dry-run` flag.

### File Extensions to Target
- **Videos**: .mp4, .mov, .m4v, .avi, .mkv, .wmv, .flv, .webm, .mts, .3gp, .mpg, .mpeg

## Verification
I will create a dummy directory structure with fake photos (.jpg) and videos (.mp4) and json files to verify the script moves them correctly and preserves structure.
