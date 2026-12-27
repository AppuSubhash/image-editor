# Python Image Editor

A command-line image processing application built with Python and Pillow. It supports single-image and batch processing, configurable transformations, and sequential application of multiple operations while keeping original images unchanged.

## Features

- Grayscale conversion
- Brightness adjustment
- Contrast adjustment
- Blur and sharpen filters
- Rotation with clockwise and counterclockwise directions
- Resizing while preserving aspect ratio
- Cropping with image-boundary validation
- Single-image selection or batch processing
- Multiple operations in one session
- Unique output filenames to avoid overwriting earlier results
- Input validation and basic error handling
- Automated tests with pytest

## Tech Stack

- Python
- Pillow
- pytest
- Python standard library: `os`

## Project Structure

```text
image-editor/
├── imgs/                       # Local input images (not committed)
├── editedImg/                  # Generated images (not committed)
├── tests/
│   └── test_image_operations.py
├── imgProcessor.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/AppuSubhash/image-editor.git
cd image-editor
```

### 2. Create and activate a virtual environment

Windows (Git Bash):

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

1. Create an `imgs/` folder in the project root if it does not exist.
2. Add supported images: JPG, JPEG, PNG, BMP, WEBP, or TIFF.
3. Run the application:

```bash
python imgProcessor.py
```

4. Choose single-image or batch processing.
5. Select one or more operations and enter the requested settings.
6. Processed images are written to `editedImg/`.

Operations are applied in the order selected. Each stage is saved as a separate output file. Original input files are not modified.

## Run tests

Run the test suite from the project root:

```bash
python -m pytest -v
```

The tests cover image transformations, resize behaviour, crop boundaries, brightness values, and unsupported operation selection.

## Notes and limitations

- Resize uses Pillow's `thumbnail()`, so it fits the image within the requested maximum dimensions while preserving aspect ratio; it does not force exact dimensions.
- Crop coordinates are shared across the images selected in one run. Coordinates outside an individual image's dimensions cause that image to be skipped with an error message.
- JPEG output is converted to RGB when necessary because JPEG does not support transparency.
- Input images and generated outputs are excluded from Git.

## Author

**Subhash**

GitHub: https://github.com/AppuSubhash
