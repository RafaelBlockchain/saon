from pipeline.structuring.schemas import StructuredDocument
from pipeline.validation.schemas import ValidatedDocument

from .schemas import AnonymizedDocument
from .masker_parties import anonymize_parties
from .masker_text import anonymize_segments
from .persistence import save_anonymized_document


class AnonymizationEngine:
    def __init__(self, persist: bool = True):
        self.persist = persist

    def process_document(
        self,
        structured_doc: StructuredDocument,
        validation_doc: ValidatedDocument = None,
        segments: dict = None,
    ) -> AnonymizedDocument:

        anonymized_parties = anonymize_parties(structured_doc.parties)

        source_segments = segments or {}

        anonymized_segments = anonymize_segments(
            source_segments,
            anonymized_parties,
        )

        result = AnonymizedDocument(
            document_id=structured_doc.document_id,
            acto=structured_doc.acto,
            anonymized_parties=anonymized_parties,
            anonymized_segments=anonymized_segments,
            metadata={
                "pipeline_stage": "anonymization_completed",
                "validation_requires_review": (
                    validation_doc.requires_review if validation_doc else None
                ),
                "source_segments": len(source_segments),
                "next_recommended_stage": "drafting",
            },
        )

        if self.persist:
            save_anonymized_document(result)

        return result