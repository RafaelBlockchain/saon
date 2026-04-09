import re


class OCRTextCleaner:
    COMMON_REPAIRS = {
        "N0 ": "No ",
        "ESCRI TURA": "ESCRITURA",
        "IDENTIFI CADO": "IDENTIFICADO",
        "MATRICU LA": "MATRICULA",
        "NOTARI A": "NOTARIA",
    }

    @classmethod
    def clean_text(cls, text: str) -> str:
        if not text:
            return ""

        text = text.replace("\x0c", " ")
        text = text.replace("\r", "\n")

        for bad, good in cls.COMMON_REPAIRS.items():
            text = text.replace(bad, good)

        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = re.sub(r"[^\S\r\n]+$", "", text, flags=re.MULTILINE)
        text = re.sub(r"[ ]+\n", "\n", text)

        return text.strip()