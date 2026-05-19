import os                           #access files
import shutil                       #move/copy files
import filetype                     #detects file type

folder_path = input("Enter the folder path: ")
items = os.listdir(folder_path)

for file in items:
    file_path = os.path.join(folder_path, file)

    if os.path.isdir(file_path):                      #skip internal folders
        continue

    type = filetype.guess(file_path)

    if type is None:
        folder_name = "Others"

    else:
        file_type = type.mime.split("/")[0]

        if file_type == "image":
            folder_name = "Images"

        elif file_type == "video":
            folder_name = "Videos"

        elif file_type == "audio":
            folder_name = "Audio"

        elif file_type == "application":
            folder_name = "Documents"

        else:
            folder_name = "Others"


    target_folder = os.path.join(folder_path, folder_name)
    os.makedirs(target_folder, exist_ok=True)

    shutil.move(file_path, os.path.join(target_folder, file))

    print(f"Moved {file} -> {folder_name}")

print("Done")
