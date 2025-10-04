import os
import shutil
import re
import ffmpeg

# Set your input and output directories
input_dir = 'media_input'
output_dir = 'media_output'
os.makedirs(output_dir, exist_ok=True)

# Regex to match filenames like "song (1).m4a", "track (2).m4a", etc.
duplicate_pattern = re.compile(r'\(\d+\)\.m4a$', re.IGNORECASE)

# Supported input formats for conversion
convertible_extensions = ['.mp3', '.wav', '.flac', '.aac', '.mp4', '.webm', '.ogg']

def convert_fast(input_path, output_path):
    try:
        ffmpeg.input(input_path).output(
            output_path,
            format='ipod',
            acodec='aac',
            audio_bitrate='128k',
            preset='ultrafast'
        ).run(overwrite_output=True)
        print(f"⚡ Converted: {input_path} → {output_path}")
    except ffmpeg.Error as e:
        print(f"❌ Conversion failed: {input_path}\n{e.stderr.decode()}")

def copy_m4a(input_path, output_path):
    try:
        shutil.copy2(input_path, output_path)
        print(f"✅ Copied: {input_path}")
    except Exception as e:
        print(f"❌ Copy failed: {input_path}\n{e}")

for root, _, files in os.walk(input_dir):
    for file in files:
        ext = os.path.splitext(file)[1].lower()
        input_path = os.path.join(root, file)
        output_filename = os.path.splitext(file)[0] + '.m4a'
        output_path = os.path.join(output_dir, output_filename)

        # Skip if original or output filename matches duplicate pattern
        if duplicate_pattern.search(file) or duplicate_pattern.search(output_filename):
            print(f"⏭️ Skipped duplicate-style name: {file}")
            continue

        if ext == '.m4a':
            copy_m4a(input_path, output_path)
        elif ext in convertible_extensions:
            convert_fast(input_path, output_path)
        else:
            print(f"⏭️ Unsupported format: {file}")
