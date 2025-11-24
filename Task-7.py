import os
from PIL import Image

# Input folder that contains images
input_folder = "images"
# Output folder where resized images will be saved
output_folder = "resized_images"

# Create output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Resize size (Width, Height)
new_size = (300, 300)

def resize_images():
    for file_name in os.listdir(input_folder):
        # Full path of file
        file_path = os.path.join(input_folder, file_name)

        # Skip non-image files
        if not (file_name.endswith(".jpg") or file_name.endswith(".png") or file_name.endswith(".jpeg")):
            continue

        # Open image
        img = Image.open(file_path)

        # Resize image
        resized_img = img.resize(new_size)

        # Save to output folder
        save_path = os.path.join(output_folder, file_name)
        resized_img.save(save_path)

        print(f"Resized: {file_name}")

if _name_ == "_main_":
    resize_images()
    print("All images resized successfully!")
