from pipeline.structuring.schemas import StructuredDocument
from pipeline.validation.schemas import ValidatedDocument
from pipeline.anonymization.schemas import AnonymizedDocument


def build_drafting_context(
    structured_doc: StructuredDocument = None,
    validation_doc: ValidatedDocument = None,
    anonymized_doc: AnonymizedDocument = None,
    use_anonymized: bool = False,
) -> dict:

    if use_anonymized and anonymized_doc:
        parties_text = "\n".join(
            f"- {p.anonymized_name} ({p.role or 'sin rol'}) / {p.anonymized_id_number or 'sin identificación'}"
            for p in anonymized_doc.anonymized_parties
        )
        document_id = anonymized_doc.document_id
        acto = anonymized_doc.acto
    else:
        parties_text = "\n".join(
            f"- {p.name} ({p.role or 'sin rol'}) / {p.id_number or 'sin identificación'}"
            for p in (structured_doc.parties if structured_doc else [])
        )
        document_id = structured_doc.document_id if structured_doc else "unknown_document"
        acto = structured_doc.acto if structured_doc else None

    issues_text = "Sin incidencias registradas"
    score = None
    is_valid = None
    requires_review = None

    if validation_doc:
        issues_text = "\n".join(
            f"- [{issue.severity.upper()}] {issue.field}: {issue.message}"
            for issue in validation_doc.issues
        ) or "Sin incidencias registradas"

        if validation_doc.summary:
            score = validation_doc.summary.score
            is_valid = validation_doc.summary.is_valid
            requires_review = validation_doc.summary.requires_review

    return {
        "document_id": document_id,
        "acto": acto,
        "parties_text": parties_text or "No detectados",
        "matricula": structured_doc.property.matricula if structured_doc else None,
        "direccion": structured_doc.property.direccion if structured_doc else None,
        "area": structured_doc.property.area if structured_doc else None,
        "notaria": structured_doc.notary.notaria if structured_doc else None,
        "ciudad": structured_doc.notary.ciudad if structured_doc else None,
        "escritura": structured_doc.notary.escritura_numero if structured_doc else None,
        "fecha": structured_doc.dates.fecha_documento if structured_doc else None,
        "valor": structured_doc.financials.valor if structured_doc else None,
        "issues_text": issues_text,
        "score": score,
        "is_valid": is_valid,
        "requires_review": requires_review,
    }