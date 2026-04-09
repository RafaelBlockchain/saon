from pathlib import Path

ROOT = Path(".")
IGNORE_DIRS = {
    ".git", ".venv", "__pycache__", ".pytest_cache", "build", "dist", "node_modules"
}
EXTS = {".py", ".md", ".txt", ".json", ".yaml", ".yml", ".sql"}

KEYWORDS = [
    "health", "medical", "patient", "hospital", "clinic", "doctor", "diagnosis",
    "treatment", "wellness", "fitness", "ehr", "fhir", "pharmacy",
    "ecommerce", "order", "shopping", "shipment", "checkout", "cart",
    "employee", "payroll", "recruiter", "candidate", "onboarding",
    "student", "teacher", "classroom", "grading", "school",
    "hotel", "flight", "booking", "reservation", "tourism",
    "restaurant", "menu", "delivery",
    "inventory", "warehouse", "sku", "retail"
]

def should_skip(path: Path) -> bool:
    return any(part in IGNORE_DIRS for part in path.parts)

matches = []

for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix.lower() in EXTS and not should_skip(path):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        found = [kw for kw in KEYWORDS if kw.lower() in text.lower()]
        if found:
            matches.append((str(path), found))

if not matches:
    print("OK: No se detectó contenido sospechoso fuera del dominio notarial.")
else:
    print("ARCHIVOS SOSPECHOSOS ENCONTRADOS:\n")
    for file, found in matches:
        print(f"{file}")
        print(f"  -> {', '.join(found)}\n")