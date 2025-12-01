import os
import shutil

print("File Ogranizer 3000")

EXTENSIONS = {
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".gif": "Images",
    ".webp": "Images",

    ".mp4": "Videos",
    ".mkv": "Videos",

    ".pdf": "Docs",
    ".txt": "Docs",
    ".docs": "Docs",
    ".pptx": "Docs",

    ".zip": "Archives",
    ".tar": "Archives",
    ".gz": "Archives"
}

target_folder = input(
    "Enter the folder path to clean(or press Enter for Downloads): ")

if not target_folder:
    target_folder = os.path.join(os.path.expanduser("~"), "Downloads")
if not os.path.exists(target_folder):
    print("Error: That folder does not exist!")
    exit()

print(f"Cleaning: {target_folder}...")


for filename in os.listdir(target_folder):
    name, ext = os.path.splitext(filename)

    ext = ext.lower()

    if ext in EXTENSIONS:
        folder_name = EXTENSIONS[ext]

        src = os.path.join(target_folder, filename)
        dst_folder = os.path.join(target_folder, folder_name)

        os.makedirs(dst_folder, exist_ok=True)
        shutil.move(src, dst_folder)

        print(f"Moved {filename} to {folder_name}")
