from collections import defaultdict
from typing import Dict, Any, List

import pytesseract
from PIL import Image
from pytesseract import Output


def extract_page_ocr(image_path: str, page_number: int, language: str = "spa") -> Dict[str, Any]:
    image = Image.open(image_path)

    raw_text = pytesseract.image_to_string(image, lang=language)
    data = pytesseract.image_to_data(image, lang=language, output_type=Output.DICT)

    words: List[Dict[str, Any]] = []
    valid_confidences: List[float] = []
    line_groups = defaultdict(list)

    n = len(data["text"])

    for i in range(n):
        text = str(data["text"][i]).strip()
        conf_raw = data["conf"][i]

        try:
            conf = float(conf_raw)
        except (TypeError, ValueError):
            conf = -1.0

        if not text or conf < 0:
            continue

        left = int(data["left"][i])
        top = int(data["top"][i])
        width = int(data["width"][i])
        height = int(data["height"][i])

        word = {
            "text": text,
            "confidence": conf,
            "bbox": [left, top, width, height],
        }

        words.append(word)
        valid_confidences.append(conf)

        line_key = (
            int(data["page_num"][i]),
            int(data["block_num"][i]),
            int(data["par_num"][i]),
            int(data["line_num"][i]),
        )
        line_groups[line_key].append(word)

    lines: List[Dict[str, Any]] = []

    for _, line_words in sorted(line_groups.items(), key=lambda x: x[0]):
        if not line_words:
            continue

        line_text = " ".join(w["text"] for w in line_words).strip()
        if not line_text:
            continue

        avg_line_conf = sum(w["confidence"] for w in line_words) / len(line_words)

        xs = [w["bbox"][0] for w in line_words]
        ys = [w["bbox"][1] for w in line_words]
        ws = [w["bbox"][2] for w in line_words]
        hs = [w["bbox"][3] for w in line_words]

        left = min(xs)
        top = min(ys)
        right = max(x + w for x, w in zip(xs, ws))
        bottom = max(y + h for y, h in zip(ys, hs))

        lines.append(
            {
                "text": line_text,
                "confidence": avg_line_conf,
                "bbox": [left, top, right - left, bottom - top],
            }
        )

    avg_confidence = (
        sum(valid_confidences) / len(valid_confidences)
        if valid_confidences
        else 0.0
    )

    return {
        "page_number": page_number,
        "text": raw_text,
        "confidence": avg_confidence,
        "words": words,
        "lines": lines,
    }