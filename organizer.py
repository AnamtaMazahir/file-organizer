import os
import shutil

print("File Ogranizer 3000")
target_folder = input(
    "Enter the folder path to clean(or press Enter for Downloads): ")

if not target_folder:
    target_folder = os.path.join(os.path.expanduser("~"), "Downloads")
if not os.path.exists(target_folder):
    print("Error: That folder does not exist!")
    exit()

print(f"Cleaning: {target_folder}...")


for filename in os.listdir(target_folder):
    if filename.lower().endswith(".png"):
        src = os.path.join(target_folder, filename)
        dst_folder = os.path.join(target_folder, "Images")
        os.makedirs(dst_folder, exist_ok=True)
        shutil.move(src, dst_folder)
        print(f"Moved Image: {filename}")

    elif filename.lower().endswith((".pdf", ".txt")):
        src_new = os.path.join(target_folder, filename)
        dst_folder_new = os.path.join(target_folder, "Docs")
        os.makedirs(dst_folder_new, exist_ok=True)
        shutil.move(src_new, dst_folder_new)
        print(f"Moved Doc: {filename}")

    elif filename.lower().endswith((".zip", ".tar", ".gz", ".deb")):
        src = os.path.join(target_folder, filename)
        dst_folder = os.path.join(target_folder, "Archives")
        os.makedirs(dst_folder, exist_ok=True)
        shutil.move(src, dst_folder)
        print(f"Moved Archive: {filename}")
