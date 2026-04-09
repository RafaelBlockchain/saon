from pathlib import Path
from typing import Tuple

from PIL import Image, ImageOps


class ImageReader:
    @staticmethod
    def load_and_normalize(file_path: str | Path) -> Tuple[Image.Image, int, int]:
        file_path = Path(file_path)
        img = Image.open(file_path)
        img = ImageOps.exif_transpose(img)
        return img, img.width, img.height

    @staticmethod
    def save_as_png(
        file_path: str | Path,
        output_path: str | Path,
    ) -> Tuple[str, int, int]:
        output_path = Path(output_path)

        img, width, height = ImageReader.load_and_normalize(file_path)
        img = img.convert("RGB")
        img.save(output_path, format="PNG")

        return str(output_path), width, height