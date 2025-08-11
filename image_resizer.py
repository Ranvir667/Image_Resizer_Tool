import os
from PIL import Image

def resize_and_convert_images(source_folder, destination_folder, size=(800, 600), format='PNG'):
   
    if not os.path.exists(destination_folder):
        print(f"Creating destination folder: {destination_folder}")
        os.makedirs(destination_folder)

    
    valid_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff')
    processed_count = 0
    failed_count = 0

    print(f"Starting image processing from '{source_folder}'...")

    for filename in os.listdir(source_folder):
        
        source_path = os.path.join(source_folder, filename)

        
        if os.path.isfile(source_path) and filename.lower().endswith(valid_extensions):
            try:
                
                with Image.open(source_path) as img:
                   
                    img.thumbnail(size, Image.LANCZOS)

             
                    base, _ = os.path.splitext(filename)
                    new_filename = f"{base}_resized.{format.lower()}"
                    destination_path = os.path.join(destination_folder, new_filename)

                   
                    img.save(destination_path, format)
                    print(f"Successfully processed '{filename}' and saved as '{new_filename}'.")
                    processed_count += 1
            except Exception as e:
                print(f"Error processing '{filename}': {e}")
                failed_count += 1
        elif os.path.isfile(source_path):
            print(f"Skipping '{filename}' as it is not a valid image file.")

    print("\n--- Summary ---")
    print(f"Total images processed: {processed_count}")
    print(f"Total images skipped/failed: {failed_count}")
    print(f"All processed images are saved in '{destination_folder}'.")


if __name__ == "__main__":
   
    source_folder = "source_images"  
    destination_folder = "output_images"  
    new_size = (1024, 768) 
    output_format = "PNG"   
    resize_and_convert_images(source_folder, destination_folder, size=new_size, format=output_format)