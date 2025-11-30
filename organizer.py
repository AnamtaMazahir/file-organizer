import os
import shutil

user_home = os.path.expanduser("~")
path = os.path.join(user_home, "Downloads")


for filename in os.listdir(path):
    if filename.lower().endswith(".png"):
        src = os.path.join(path, filename)
        dst_folder = os.path.join(path, "Images")
        os.makedirs(dst_folder, exist_ok=True)
        shutil.move(src, dst_folder)
    elif filename.lower().endswith((".pdf", ".txt")):
        src_new = os.path.join(path, filename)
        dst_folder_new = os.path.join(path, "Docs")
        os.makedirs(dst_folder_new, exist_ok=True)
        shutil.move(src_new, dst_folder_new)
