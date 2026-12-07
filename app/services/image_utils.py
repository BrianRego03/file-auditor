
import hashlib
import mimetypes

from pathlib import Path

from PIL import Image, UnidentifiedImageError


SUPPORTED_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".bmp",
    ".gif",
    ".tiff",
    ".tif"
}


def is_supported_image(file_path: Path) -> bool:
    return file_path.suffix.lower() in SUPPORTED_EXTENSIONS


def calculate_sha256(file_path: Path) -> str:
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def extract_image_metadata(file_path: Path) -> dict:
    try:
        with Image.open(file_path) as image:
            image.verify()

        # Reopen after verify(), because verify() invalidates
        # the image object for normal processing.
        with Image.open(file_path) as image:
            width, height = image.size

            return {
                "width": width,
                "height": height,
                "mime_type": Image.MIME.get(
                    image.format,
                    mimetypes.guess_type(file_path.name)[0]
                )
            }

    except (UnidentifiedImageError, OSError, ValueError):
        return None
