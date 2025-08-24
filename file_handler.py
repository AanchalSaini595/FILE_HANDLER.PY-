import os
import shutil

def organize_folder(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist!")
        return

    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
        "Videos": [".mp4", ".avi", ".mov", ".mkv"],
        "Music": [".mp3", ".wav", ".flac"],
        "Archives": [".zip", ".rar", ".tar", ".gz"],
        "Code": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp"]
    }

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):  
            file_ext = os.path.splitext(file_name)[1].lower()
            moved = False
 
            for folder_name, extensions in file_types.items():
                if file_ext in extensions:
                    target_folder = os.path.join(folder_path, folder_name)
                    os.makedirs(target_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(target_folder, file_name))
                    print(f"✅ Moved {file_name} → {folder_name}")
                    moved = True
                    break

            if not moved:
                other_folder = os.path.join(folder_path, "Others")
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, file_name))
                print(f"📦 Moved {file_name} → Others")

def main():
    folder_path = input("Enter the folder path: ").strip()
    organize_folder(folder_path)
    print("\n🎯 File organization complete!")

if __name__ == "__main__":
    main()
