import pytest
from PIL import Image

from imgProcessor import transform_image


@pytest.fixture
def sample_image():
    return Image.new("RGB", (100, 100), color="red")


def test_grayscale(sample_image):
    result, operation = transform_image(sample_image, 1, {})
    assert result.mode == "L"
    assert result.size == (100, 100)
    assert operation == "Grayscale"


@pytest.mark.parametrize("factor", [0, 0.5, 1, 1.5, 2])
def test_brightness(sample_image, factor):
    result, operation = transform_image(
        sample_image, 2, {"factor": factor}
    )
    assert result.size == sample_image.size
    assert operation == "Brightness"


def test_contrast(sample_image):
    result, operation = transform_image(
        sample_image, 3, {"factor": 2}
    )
    assert result.size == sample_image.size
    assert operation == "Contrast"


def test_blur(sample_image):
    result, operation = transform_image(sample_image, 4, {})
    assert result.size == sample_image.size
    assert operation == "Blurred"


def test_sharpen(sample_image):
    result, operation = transform_image(sample_image, 5, {})
    assert result.size == sample_image.size
    assert operation == "Sharpen"


def test_rotation(sample_image):
    result, operation = transform_image(
        sample_image, 6, {"angle": 90}
    )
    assert result.size == (100, 100)
    assert operation == "Rotated"


def test_resize_preserves_aspect_ratio(sample_image):
    result, operation = transform_image(
        sample_image, 7, {"width": 50, "height": 80}
    )
    assert result.size == (50, 50)
    assert operation == "Resized"


def test_crop(sample_image):
    result, operation = transform_image(
        sample_image,
        8,
        {"left": 10, "top": 20, "right": 70, "bottom": 80},
    )
    assert result.size == (60, 60)
    assert operation == "Cropped"


@pytest.mark.parametrize(
    "coordinates",
    [
        {"left": -1, "top": 10, "right": 50, "bottom": 50},
        {"left": 10, "top": -1, "right": 50, "bottom": 50},
        {"left": 10, "top": 10, "right": 101, "bottom": 50},
        {"left": 10, "top": 10, "right": 50, "bottom": 101},
        {"left": 60, "top": 10, "right": 40, "bottom": 50},
        {"left": 10, "top": 60, "right": 50, "bottom": 40},
    ],
)
def test_invalid_crop_raises_value_error(sample_image, coordinates):
    with pytest.raises(ValueError):
        transform_image(sample_image, 8, coordinates)


def test_unsupported_operation_raises_value_error(sample_image):
    with pytest.raises(ValueError):
        transform_image(sample_image, 99, {})
