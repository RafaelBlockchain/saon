from pathlib import Path
from .config import TEMPLATES_DIR
from core import LookupService


class TemplateLoader:

    def load(self, acto: str) -> str:
        file_path = TEMPLATES_DIR / f"{acto}.txt"

        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()

        return self._build_fallback_template(acto)

    def _build_fallback_template(self, acto: str) -> str:
        blocks = LookupService.get_template_for_act(acto)

        if not blocks:
            raise ValueError(f"No existe flujo de plantilla para acto: {acto}")

        template_parts = []
        for block in blocks:
            template_parts.append(f"## {block.upper()}\n{{{block}}}\n")

        return "\n".join(template_parts)