from pipeline.structuring.schemas import StructuredDocument
from pipeline.validation.schemas import ValidatedDocument
from pipeline.anonymization.schemas import AnonymizedDocument

from .schemas import DraftDocument
from .context_builder import build_drafting_context
from .renderer import render_draft
from .persistence import save_draft_document


class DraftingEngine:
    def __init__(self, persist: bool = True):
        self.persist = persist

    def process_document(
        self,
        structured_doc: StructuredDocument = None,
        validation_doc: ValidatedDocument = None,
        anonymized_doc: AnonymizedDocument = None,
        draft_type: str = "draft_minuta_base",
        use_anonymized: bool = False,
    ) -> DraftDocument:

        context = build_drafting_context(
            structured_doc=structured_doc,
            validation_doc=validation_doc,
            anonymized_doc=anonymized_doc,
            use_anonymized=use_anonymized,
        )

        title, sections, content = render_draft(draft_type, context)

        document_id = context.get("document_id", "unknown_document")

        result = DraftDocument(
            document_id=document_id,
            draft_type=draft_type,
            title=title,
            sections=sections,
            content=content,
            is_anonymized=use_anonymized,
            metadata={
                "pipeline_stage": "drafting_completed",
                "source_validation_available": validation_doc is not None,
                "source_anonymized_available": anonymized_doc is not None,
            },
        )

        if self.persist:
            save_draft_document(result)

        return result