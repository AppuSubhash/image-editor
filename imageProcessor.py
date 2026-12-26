
from PIL import Image, ImageEnhance, ImageFilter
import os

path = './imgs'
pathOut = './editedImg'

# Get all files from input folder
files = os.listdir(path)


# Function for saving images with customized names
def save_image(img, file, operation):

    name, ext = os.path.splitext(file)

    output_name = f"{name}_{operation}{ext}"

    output_path = os.path.join(pathOut, output_name)

    img.save(output_path)

    print(f"SAVED: {output_name}")


# Process each image
for file in files:

    image_path = os.path.join(path, file)

    img = Image.open(image_path)

    # Convert image into grayscale
    edited_img = img.convert('L')

    # Create contrast enhancer
    enhancer = ImageEnhance.Contrast(img)

    # Increase contrast
    contrast_img = enhancer.enhance(1.5)

    # Sharpen Image
    sharp_img = img.filter(ImageFilter.SHARPEN)
   
    # Blur image
    blur_img = img.filter(ImageFilter.BLUR)

    # Rotating images
    rotate_img = img.rotate(90, expand = True)

    # Resize Image
    resize_img = img.resize((800, 600), Image.Resampling.LANCZOS)

    # Save edited images
    save_image(edited_img, file, "Greyscale")
    save_image(contrast_img, file, "Contrast")
    save_image(sharp_img, file, "Sharpen")
    save_image(blur_img, file, "Blured")
    save_image(rotate_img, file, "Rotated")
    save_image(resize_img, file, "Resized")

    print(f"Processed file = {file}")
1