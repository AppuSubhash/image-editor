# Python Image Editor

A simple batch image processing application built with **Python** and **Pillow**. It applies multiple image editing operations to images in a folder and saves the processed results separately, keeping the original images untouched.

## Features

The application currently supports the following image processing operations:

- **Grayscale Conversion** – Converts color images into grayscale.
- **Contrast Enhancement** – Adjusts image contrast.
- **Blur** – Applies a blur effect.
- **Sharpen** – Enhances image sharpness.
- **Rotation** – Rotates images by 90 degrees.
- **Resizing** – Resizes images to 800 × 600 pixels using high-quality resampling.

## Tech Stack

- **Language:** Python
- **Image Processing:** Pillow
- **File Handling:** Python `os` module

## Project Structure

```text
image-editor/
│
├── imgs/                 # Input images (local only)
├── editedImg/            # Processed images (local only)
├── imgProcessor.py       # Main application
├── requirements.txt      # Project dependencies
├── .gitignore            # Files excluded from Git
└── README.md             # Project documentation
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/AppuSubhash/image-editor.git
cd image-editor
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows (Git Bash):**

```bash
source .venv/Scripts/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

1. Place your images inside the `imgs/` folder.
2. Run the application:

```bash
python imgProcessor.py
```

3. The application processes the images using the available operations.
4. Find the processed images inside the `editedImg/` folder.

Each processed image is saved with an operation-specific suffix to distinguish it from the original.

## Important Notes

- Original images are kept separate from processed images.
- The `imgs/`, `editedImg/`, and `.venv/` directories are excluded from Git.
- Image processing settings are currently predefined in the application.

## Future Improvements

- Interactive operation selection.
- User-defined rotation angles and directions.
- Custom image dimensions with aspect ratio preservation.
- Image cropping.
- Input validation and error handling.
- Support for additional image formats and processing options.

## Author

**Subhash**

GitHub: [AppuSubhash](https://github.com/AppuSubhash)