# iPod MP3 Extractor

This script extracts MP3 and MP4/M4A files from an iPod Classic, renames them based on metadata (Artist, Album, Title), and organizes them into a structured folder hierarchy.

## Features
- Validates the iPod folder structure before processing.
- Extracts metadata (Artist, Album, Title) from audio files.
- Renames files to a user-friendly format: `({Artist})_{Title}.{Extension}`.
- Organizes files into a folder hierarchy:
  - `{Artist}/{Album}/{new_file_name}`
  - If the Album metadata is missing: `{Artist}/{new_file_name}`.
- Avoids overwriting files by appending a counter to duplicate file names.
- Optionally 
  - Run from any folder using the `--basepath` parameter
  - Output to any subfolder using the `--outfolder` parameter
  - Run on any folder structure using the `--noipod` parameter

---

## Requirements
- Python 3.11 or later.
- `mutagen` library for MP3 and MP4/M4A metadata extraction.
- (Optional) [Miniconda](https://docs.conda.io/en/latest/miniconda.html) for managing Python environments.

---

## Installation

### Option 1: Install Python and Required Libraries Directly
1. Make sure you have Python 3.11 or later installed.
2. Install the required library:
   ```bash
   pip install mutagen
   ```

### Option 2: Use Miniconda (Recommended)
Miniconda helps manage Python environments to avoid dependency conflicts:
1. Download and install Miniconda from the [official page](https://docs.conda.io/en/latest/miniconda.html).
2. Create and activate a Python 3.11 environment:
   ```bash
   conda create -n ipod_extractor python=3.11 -y
   conda activate ipod_extractor
   ```
3. Install the required library:
   ```bash
   pip install mutagen
   ```

---

## Usage

### Folder Structure
Run the script from the **base directory** of the iPod Classic file system. The directory should contain:
```
iPod_Control/
    Music/
        F00/
        F01/
        ...
```

The `--basepath` cli parameter allows the script to be run from any folder.

The `--noipod` cli parameter will process source audio files in any folder structure.

### Running the Script
1. Place the script (`ipod_mp3_extractor.py`) in the same directory as `iPod_Control/`.
2. Run the script with:
   ```bash
   python ipod_mp3_extractor.py
   ```

#### Optional Parameters
* Run the script on ipod folders from anywhere with:
   ```bash
   python {CODE_FOLDER}/ipod_mp3_extractor.py --basepath {IPOD_CONTROL_FOLDER}
   ```
* Run the script on any audio folders from anywhere with:
   ```bash
   python {CODE_FOLDER}/ipod_mp3_extractor.py --noipod --basepath {SOURCE_AUDIO_FOLDER}
   ```
* Put the audio output into any subfolder of the base path with:
   ```bash
   python {CODE_FOLDER}/ipod_mp3_extractor.py --outfolder {SUB_FOLDER}
   ```

### Output
The script will copy and rename MP3 files into a new folder named `Extracted_Music`:
```
Extracted_Music/
    Artist/
        Album/
            (Artist)_{Title}.mp3
```
If the Album metadata is missing, the file will be stored as:
```
Extracted_Music/
    Artist/
        (Artist)_{Title}.mp3
```

The `--outfolder` cli parameter allows the output to go to any subfolder of the basepath.

---

## Troubleshooting
- **Missing Dependencies**: Ensure `mutagen` is installed using `pip install mutagen`.
- **Invalid Folder Structure**: Confirm the iPod directory structure matches the required format.
- **Python Version**: Ensure you're running Python 3.11 or later.

---

## Example
If an MP3 file has the following metadata:
- Artist: `The Beatles`
- Album: `Abbey Road`
- Title: `Come Together`

It will be renamed and copied to:
```
Extracted_Music/The Beatles/Abbey Road/(The Beatles)_Come Together.mp3
```

If the Album is missing:
```
Extracted_Music/The Beatles/(The Beatles)_Come Together.mp3
```

---

## License
This project is open-source under the MIT License.

---

## Author
Created by ContractorWolf. Contributions are welcome!
