import os

# Các đuôi file ảnh phổ biến
IMAGE_EXTENSIONS = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.webp')

def rename_images(root_folder):
    for dirpath, dirnames, filenames in os.walk(root_folder):
        for filename in filenames:
            if filename.lower().endswith(IMAGE_EXTENSIONS):
                if '-' in filename:
                    old_path = os.path.join(dirpath, filename)
                    new_filename = filename.replace('-', '_')
                    new_path = os.path.join(dirpath, new_filename)

                    # Tránh overwrite file nếu đã tồn tại
                    if not os.path.exists(new_path):
                        os.rename(old_path, new_path)
                        print(f"Renamed: {old_path} -> {new_path}")
                    else:
                        print(f"Skipped (exists): {new_path}")

if __name__ == "__main__":
    # Lấy folder chứa file .py hiện tại
    current_dir = os.path.dirname(os.path.abspath(__file__))

    print(f"Scanning folder: {current_dir}")
    rename_images(current_dir)