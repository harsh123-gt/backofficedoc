import os
import shutil

def save_to_folder(file_path, label):
    # Base data directory
    base_dir = "data"
    
    # Make sure target folder exists
    target_dir = os.path.join(base_dir, label.replace(" ", "_"))  # "purchase order" → "purchase_order"
    os.makedirs(target_dir, exist_ok=True)

    # Get filename from uploaded file path
    file_name = os.path.basename(file_path)

    # Destination path
    dest_path = os.path.join(target_dir, file_name)

    # Move file
    shutil.move(file_path, dest_path)
    return dest_path
