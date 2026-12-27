
from PIL import Image, ImageEnhance, ImageFilter
import os

# ==========================================================
# 1. FOLDER CONFIGURATION
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_DIR = os.path.join(BASE_DIR, "imgs")
OUTPUT_DIR = os.path.join(BASE_DIR, "editedImg")

os.makedirs(OUTPUT_DIR, exist_ok=True)

SUPPORTED_FORMATS = (
    ".jpg", ".jpeg", ".png",
    ".bmp", ".webp", ".tiff"
)

if not os.path.isdir(INPUT_DIR):
    raise FileNotFoundError(
        f"Input folder not found: {INPUT_DIR}"
    )

files = sorted([
    file for file in os.listdir(INPUT_DIR)
    if file.lower().endswith(SUPPORTED_FORMATS)
])


# ==========================================================
# 2. INPUT VALIDATION FUNCTIONS
# ==========================================================

def get_integer(prompt, minimum=None, maximum=None):

    while True:
        try:
            value = int(input(prompt))

            if minimum is not None and value < minimum:
                print(f"Enter a value greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Enter a value less than or equal to {maximum}.")
                continue

            return value

        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_float(prompt, minimum=None, maximum=None):

    while True:
        try:
            value = float(input(prompt))

            if minimum is not None and value < minimum:
                print(f"Enter a value greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Enter a value less than or equal to {maximum}.")
                continue

            return value

        except ValueError:
            print("Invalid input. Enter a number.")


# ==========================================================
# 3. SAVE IMAGE FUNCTION
# ==========================================================

def save_image(img, file, operation):

    name, ext = os.path.splitext(file)

    output_name = f"{name}_{operation}{ext}"
    output_path = os.path.join(OUTPUT_DIR, output_name)

    counter = 1

    while os.path.exists(output_path):

        output_name = f"{name}_{operation}_{counter}{ext}"
        output_path = os.path.join(OUTPUT_DIR, output_name)

        counter += 1

    # JPEG does not support RGBA or P image modes
    if ext.lower() in (".jpg", ".jpeg") and img.mode not in ("RGB", "L"):
        img = img.convert("RGB")

    img.save(output_path)

    print(f"SAVED: {output_name}")


# ==========================================================
# 4. OPERATION MENU
# ==========================================================

OPERATIONS = {
    1: "Grayscale",
    2: "Brightness",
    3: "Contrast",
    4: "Blur",
    5: "Sharpen",
    6: "Rotate",
    7: "Resize",
    8: "Crop"
}


def display_menu():

    print("\n========== IMAGE EDITOR ==========")

    for number, operation in OPERATIONS.items():
        print(f"{number}. {operation}")

    print("==================================")


# ==========================================================
# 5. COLLECT OPERATION PREFERENCES
# ==========================================================

def get_preferences(choice):

    preferences = {}

    if choice == 2:

        preferences["factor"] = get_float(
            "Enter brightness factor (0-2): ",
            0, 2
        )

    elif choice == 3:

        preferences["factor"] = get_float(
            "Enter contrast factor: ",
            0
        )

    elif choice == 6:

        preferences["angle"] = get_float(
            "Enter rotation angle: "
        )

        print("\n1. Clockwise")
        print("2. Counterclockwise")

        direction = get_integer(
            "Select direction: ", 1, 2
        )

        if direction == 1:
            preferences["angle"] *= -1

    elif choice == 7:

        preferences["width"] = get_integer(
            "Enter maximum width: ", 1
        )

        preferences["height"] = get_integer(
            "Enter maximum height: ", 1
        )

    elif choice == 8:

        print("\nCrop coordinates will be checked against each image.")

        preferences["left"] = get_integer("Left: ", 0)
        preferences["top"] = get_integer("Top: ", 0)
        preferences["right"] = get_integer("Right: ", 1)
        preferences["bottom"] = get_integer("Bottom: ", 1)

    return preferences


# ==========================================================
# 6. SELECT IMAGES
# ==========================================================

def select_images():

    print("\n========== PROCESSING MODE ==========")
    print("1. Single image")
    print("2. All images")

    mode = get_integer("Select mode: ", 1, 2)

    if mode == 1:

        print("\nAvailable images:")

        for index, file in enumerate(files, start=1):
            print(f"{index}. {file}")

        selected = get_integer(
            "\nSelect image number: ",
            1,
            len(files)
        )

        return [files[selected - 1]]

    return files


# ==========================================================
# 7. IMAGE TRANSFORMATION ENGINE
# ==========================================================

def transform_image(img, choice, preferences):

    if choice == 1:

        return img.convert("L"), "Grayscale"

    elif choice == 2:

        enhancer = ImageEnhance.Brightness(img)

        return enhancer.enhance(
            preferences["factor"]
        ), "Brightness"

    elif choice == 3:

        enhancer = ImageEnhance.Contrast(img)

        return enhancer.enhance(
            preferences["factor"]
        ), "Contrast"

    elif choice == 4:

        return img.filter(
            ImageFilter.BLUR
        ), "Blurred"

    elif choice == 5:

        return img.filter(
            ImageFilter.SHARPEN
        ), "Sharpen"

    elif choice == 6:

        return img.rotate(
            preferences["angle"],
            expand=True
        ), "Rotated"

    elif choice == 7:

        resized_img = img.copy()

        resized_img.thumbnail(
            (
                preferences["width"],
                preferences["height"]
            ),
            Image.Resampling.LANCZOS
        )

        return resized_img, "Resized"

    elif choice == 8:

        left = preferences["left"]
        top = preferences["top"]
        right = preferences["right"]
        bottom = preferences["bottom"]

        img_width, img_height = img.size

        if (
            left < 0 or
            top < 0 or
            right > img_width or
            bottom > img_height or
            right <= left or
            bottom <= top
        ):

            raise ValueError(
                f"Invalid crop coordinates. "
                f"Image dimensions: {img_width}x{img_height}"
            )

        return img.crop(
            (left, top, right, bottom)
        ), "Cropped"


# ==========================================================
# 8. PROCESS SELECTED IMAGES
# ==========================================================

def process_images(selected_files, operations):

    successful = 0
    failed = 0

    for file in selected_files:

        image_path = os.path.join(INPUT_DIR, file)

        try:

            with Image.open(image_path) as original:

                # Copy the image so transformations do not
                # modify the original input file.
                current_img = original.copy()

                # Apply operations in the order selected
                for choice, preferences in operations:

                    current_img, operation_name = transform_image(
                        current_img,
                        choice,
                        preferences
                    )

                    save_image(
                        current_img,
                        file,
                        operation_name
                    )

                successful += 1

                print(f"PROCESSED: {file}\n")

        except (OSError, ValueError) as error:

            failed += 1

            print(f"FAILED: {file}")
            print(f"Reason: {error}\n")

    return successful, failed


# ==========================================================
# 9. MAIN PROGRAM
# ==========================================================

def main():

    if not files:

        print("No supported images found in imgs folder.")
        return

    print("\n===== PYTHON IMAGE EDITOR =====")

    selected_files = select_images()

    operations = []

    while True:

        display_menu()

        choice = get_integer(
            "Select operation (1-8): ",
            1,
            8
        )

        preferences = get_preferences(choice)

        operations.append((choice, preferences))

        print(f"\nAdded operation: {OPERATIONS[choice]}")

        print("\n1. Add another operation")
        print("2. Start processing")

        next_action = get_integer(
            "Choose action: ",
            1,
            2
        )

        if next_action == 2:
            break

    print("\n===== STARTING IMAGE PROCESSING =====")

    successful, failed = process_images(
        selected_files,
        operations
    )

    print("\n========== PROCESSING SUMMARY ==========")
    print(f"Images selected: {len(selected_files)}")
    print(f"Successfully processed: {successful}")
    print(f"Failed: {failed}")
    print(f"Output folder: {OUTPUT_DIR}")
    print("========================================")


if __name__ == "__main__":
    main()
