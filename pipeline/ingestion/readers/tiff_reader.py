from pathlib import Path
from typing import List, Tuple

from PIL import Image, ImageOps


class TIFFReader:
    @staticmethod
    def extract_frames(
        file_path: str | Path,
        output_dir: str | Path,
    ) -> List[Tuple[int, Path, int, int]]:
        file_path = Path(file_path)
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        results = []

        with Image.open(file_path) as img:
            frame_index = 0

            while True:
                frame = ImageOps.exif_transpose(img.copy()).convert("RGB")
                frame_index += 1

                output_path = output_dir / f"page_{frame_index}.png"
                frame.save(output_path, format="PNG")

                results.append((frame_index, output_path, frame.width, frame.height))

                try:
                    img.seek(img.tell() + 1)
                except EOFError:
                    break

        return results