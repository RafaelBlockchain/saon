from typing import List

from .schemas import DraftSection
from .asset_loader import load_partial, load_clause


def render_draft(draft_type: str, context: dict) -> tuple[str, List[DraftSection], str]:
    if draft_type == "legal_summary":
        return _render_legal_summary(context)

    if draft_type == "validation_report":
        return _render_validation_report(context)

    if draft_type == "review_memo":
        return _render_review_memo(context)

    return _render_minuta_base(context)


def _render_legal_summary(context: dict):
    title = "Resumen Jurídico"

    sections = [
        DraftSection(
            name="resumen",
            content=f"""
RESUMEN JURÍDICO DEL DOCUMENTO

Acto jurídico: {context.get("acto", "No detectado")}
Documento ID: {context.get("document_id")}
""".strip(),
        ),
        DraftSection(
            name="parties",
            content=f"COMPARECIENTES:\n{context.get('parties_text', 'No detectados')}",
        ),
        DraftSection(
            name="property",
            content=f"""
INMUEBLE:
- Matrícula: {context.get("matricula", "No detectada")}
- Dirección: {context.get("direccion", "No detectada")}
- Área: {context.get("area", "No detectada")}
""".strip(),
        ),
    ]

    content = "\n\n".join(section.content for section in sections)
    return title, sections, content


def _render_validation_report(context: dict):
    title = "Reporte de Validación"

    sections = [
        DraftSection(
            name="validation",
            content=f"""
REPORTE DE VALIDACIÓN DOCUMENTAL

Documento ID: {context.get("document_id")}
Acto jurídico: {context.get("acto", "No detectado")}

RESULTADO:
- Válido: {context.get("is_valid")}
- Requiere revisión: {context.get("requires_review")}
- Score: {context.get("score")}
""".strip(),
        ),
        DraftSection(
            name="issues",
            content=f"INCIDENCIAS:\n{context.get('issues_text', 'Sin incidencias registradas')}",
        ),
    ]

    content = "\n\n".join(section.content for section in sections)
    return title, sections, content


def _render_review_memo(context: dict):
    title = "Memorando de Revisión"

    sections = [
        DraftSection(
            name="memo",
            content=f"""
MEMORANDO DE REVISIÓN

Documento ID: {context.get("document_id")}
Acto jurídico: {context.get("acto", "No detectado")}
Validación general: {context.get("is_valid")}
Requiere revisión humana: {context.get("requires_review")}
""".strip(),
        ),
        DraftSection(
            name="issues",
            content=f"OBSERVACIONES:\n{context.get('issues_text', 'Sin observaciones registradas')}",
        ),
    ]

    content = "\n\n".join(section.content for section in sections)
    return title, sections, content


def _render_minuta_base(context: dict):
    title = "Borrador Base de Minuta"

    sections = []

    encabezado = load_partial("encabezado", "encabezado_escritura_general.txt")
    comparecencia = load_partial("comparecencia", "comparecencia_persona_natural.txt")
    cierre = load_partial("cierre", "lectura_otorgamiento.txt")

    clausulas = [
        load_clause("comunes", "clausula_aceptacion_general.txt"),
        load_clause("comunes", "clausula_reserva_revision_humana.txt"),
    ]

    if encabezado:
        sections.append(DraftSection(name="encabezado", content=encabezado))

    sections.append(
        DraftSection(
            name="contexto",
            content=f"""
ACTO: {context.get("acto", "No detectado")}

COMPARECIENTES:
{context.get("parties_text", "No detectados")}

INMUEBLE:
Matrícula Inmobiliaria: {context.get("matricula", "No detectada")}
Dirección: {context.get("direccion", "No detectada")}
Área: {context.get("area", "No detectada")}

INFORMACIÓN NOTARIAL:
Escritura No.: {context.get("escritura", "No detectada")}
Notaría: {context.get("notaria", "No detectada")}
Ciudad: {context.get("ciudad", "No detectada")}
Fecha: {context.get("fecha", "No detectada")}

VALOR:
{context.get("valor", "No detectado")}
""".strip(),
        )
    )

    if comparecencia:
        sections.append(DraftSection(name="comparecencia", content=comparecencia))

    for idx, clausula in enumerate([c for c in clausulas if c], start=1):
        sections.append(DraftSection(name=f"clausula_{idx}", content=clausula))

    if cierre:
        sections.append(DraftSection(name="cierre", content=cierre))

    content = "\n\n".join(section.content for section in sections)
    return title, sections, content