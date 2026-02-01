import os
import shutil

def cleanup_folder(folder_path='.'):
    """
    Scans the specified folder and organizes files into subfolders
    based on their extensions.
    """
    
    # Define categories and their extensions
    categories = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.tiff', '.ico'],
        'Docs': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.xls', '.pptx', '.ppt', '.csv', '.md'],
        'Code': ['.py', '.js', '.html', '.css', '.cpp', '.java', '.c', '.h', '.ts', '.json', '.xml'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        'Video': ['.mp4', '.mkv', '.avi', '.mov', '.wmv'],
        'Audio': ['.mp3', '.wav', '.aac', '.flac']
    }
    
    # 'Others' category for anything not matched above
    
    # Ensure folder_path is absolute
    folder_path = os.path.abspath(folder_path)
    print(f"Cleaning up: {folder_path}")

    # Get all files in the directory
    try:
        files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    except Exception as e:
        print(f"Error accessing folder: {e}")
        return

    moved_count = 0

    for file in files:
        # Skip the script itself if it's in the same directory
        if file == os.path.basename(__file__):
            continue
            
        # Skip hidden/system files
        if file.startswith('.'):
            continue

        file_path = os.path.join(folder_path, file)
        _, ext = os.path.splitext(file)
        ext = ext.lower()
        
        target_category = 'Others'
        
        # Find which category the extension belongs to
        for category, extensions in categories.items():
            if ext in extensions:
                target_category = category
                break
        
        # Create the category directory if it doesn't exist
        target_dir = os.path.join(folder_path, target_category)
        if not os.path.exists(target_dir):
            try:
                os.makedirs(target_dir)
                print(f"Created folder: {target_category}")
            except OSError as e:
                print(f"Error creating directory {target_category}: {e}")
                continue
        
        # Move the file
        new_path = os.path.join(target_dir, file)
        
        # Handle duplicate filenames
        if os.path.exists(new_path):
            base, extension = os.path.splitext(file)
            counter = 1
            while os.path.exists(new_path):
                new_filename = f"{base}_{counter}{extension}"
                new_path = os.path.join(target_dir, new_filename)
                counter += 1
        
        try:
            shutil.move(file_path, new_path)
            print(f"Moved: {file} -> {target_category}/")
            moved_count += 1
        except Exception as e:
            print(f"Error moving {file}: {e}")

    print(f"\nCleanup finished. Moved {moved_count} files.")

import sys

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cleanup_folder(sys.argv[1])
    else:
        cleanup_folder()