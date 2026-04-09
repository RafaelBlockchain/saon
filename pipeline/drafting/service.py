from .engine import DraftingEngine

_engine = DraftingEngine()


def process_document_drafting(
    structured_document=None,
    validation_document=None,
    anonymized_document=None,
    draft_type="draft_minuta_base",
    use_anonymized=False,
):
    return _engine.process_document(
        structured_doc=structured_document,
        validation_doc=validation_document,
        anonymized_doc=anonymized_document,
        draft_type=draft_type,
        use_anonymized=use_anonymized,
    )