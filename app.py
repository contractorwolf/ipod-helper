import argparse
import os
import shutil
from mutagen.mp3 import EasyMP3 as MP3
from mutagen.easymp4 import EasyMP4 as MP4

def validate_ipod_structure(base_path):
    # Ensure the base path contains 'iPod_Control' and 'Music' folders
    ipod_control = os.path.join(base_path, 'iPod_Control')
    music_folder = os.path.join(ipod_control, 'Music')

    if not os.path.isdir(ipod_control):
        raise FileNotFoundError("'iPod_Control' folder is missing. STOPPING PROCESS.")

    if not os.path.isdir(music_folder):
        raise FileNotFoundError("'Music' folder is missing inside 'iPod_Control'. STOPPING PROCESS.")

    # Ensure 'Music' contains folders like 'F00', 'F01', etc.
    for i in range(100):  # Arbitrary limit to check F00-F99
        folder_name = f"F{i:02}"
        folder_path = os.path.join(music_folder, folder_name)
        if os.path.exists(folder_path):
            continue
        else:
            break  # Stop checking once a missing folder is found

    return music_folder

def process_files(music_folder, output_folder):
    # Walk through all 'FXX' folders in 'Music'
    for root, dirs, files in os.walk(music_folder):
        for file in files:
            extension = file.lower()[-3:]
            if extension in ["mp3", "m4a"]:
                source_path = os.path.join(root, file)  # Get full path of the file
                try:
                    # Extract metadata from the audio file
                    audiotags = None
                    if extension == "mp3":
                        audio = MP3(source_path)
                        audiotags = audio
                    elif extension == "m4a":
                        audio = MP4(source_path)
                        audiotags = audio.tags
                    else:
                        continue
                    if not audiotags:
                        continue
                    artist = audiotags.get('artist', ["Unknown Artist"])[0]
                    album = audiotags.get('album', [""])[0]
                    title = audiotags.get('title', ["Unknown Title"])[0]

                    # Create a new file name based on metadata
                    new_file_name = f"({artist})_{title}.{extension}"

                    # Determine the destination folder path
                    if album:
                        destination_folder = os.path.join(output_folder, artist, album)
                    else:
                        destination_folder = os.path.join(output_folder, artist)

                    # Create the destination folder if it doesn't exist
                    os.makedirs(destination_folder, exist_ok=True)

                    # Destination file path
                    destination_path = os.path.join(destination_folder, new_file_name)

                    # Avoid overwriting by appending a counter if needed
                    counter = 1
                    while os.path.exists(destination_path):
                        base, ext = os.path.splitext(new_file_name)
                        destination_path = os.path.join(destination_folder, f"{base}_{counter}{ext}")
                        counter += 1

                    # Copy the file to the destination
                    shutil.copy2(source_path, destination_path)
                    print(f"Copied: {source_path} to {destination_path}")

                except Exception as e:
                    print(f"Error processing file {file}: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract ipod munged files to music-based file names")
    parser.add_argument("-n", "--noipod", action="store_true", help="Don't check basepath for ipod folder structure.")
    parser.add_argument("-b", "--basepath", type=str, help="Path to the music.")
    parser.add_argument("-o", "--outfolder", type=str, help="Extract to output subfolder of basepath.")
    args = parser.parse_args()

    # Define the base path where the script is run
    base_path = args.basepath or os.getcwd()

    # Define the output folder for extracted files
    output_folder = os.path.join(base_path, args.outfolder or "Extracted_Music")

    try:
        # Validate the iPod folder structure
        music_folder = validate_ipod_structure(base_path) if not args.noipod else base_path

        # Process and extract audio files
        process_files(music_folder, output_folder)

        print("Extraction complete.")

    except Exception as e:
        print(f"An error occurred: {e}")
