from pathlib import Path
from PIL import Image, ImageOps


class ImagePreprocessor:
    def preprocess(self, image_path: str | Path, output_path: str | Path) -> str:
        image_path = Path(image_path)
        output_path = Path(output_path)

        with Image.open(image_path) as img:
            img = ImageOps.exif_transpose(img)
            img = img.convert("L")  # grayscale
            img.save(output_path, format="PNG")

        return str(output_path)