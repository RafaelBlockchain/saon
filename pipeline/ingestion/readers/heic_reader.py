from pathlib import Path
from typing import Tuple

from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()


class HEICReader:
    @staticmethod
    def convert_to_png(
        file_path: str | Path,
        output_path: str | Path,
    ) -> Tuple[str, int, int]:
        file_path = Path(file_path)
        output_path = Path(output_path)

        with Image.open(file_path) as img:
            img = ImageOps.exif_transpose(img).convert("RGB")
            width, height = img.width, img.height
            img.save(output_path, format="PNG")

        return str(output_path), width, height