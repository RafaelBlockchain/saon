from pipeline.segmentation.schemas import SegmentationResult

from .schemas import StructuredDocument
from .extractor_parties import extract_parties
from .extractor_property import extract_property
from .extractor_notary import extract_notary
from .extractor_financial import extract_financial
from .extractor_dates import extract_dates
from .persistence import save_structured_document


class StructuringEngine:

    def __init__(self, persist: bool = True):
        self.persist = persist

    def process(self, segmentation: SegmentationResult) -> StructuredDocument:

        segments = segmentation.segments
        acto = segmentation.acto_detectado

        parties = extract_parties(segments)
        property_info = extract_property(segments)
        notary = extract_notary(segments)
        financial = extract_financial(segments)
        dates = extract_dates(segments)

        result = StructuredDocument(
            document_id=segmentation.document_id,
            acto=acto,
            parties=parties,
            property=property_info,
            notary=notary,
            financials=financial,
            dates=dates,
            raw_segments=segments,
            metadata={
                "pipeline_stage": "structured_extraction",
                "source_segments": len(segments),
            },
        )

        result = StructuredDocument(
            document_id=segmentation.document_id,
            acto=acto,
            parties=parties,
            property=property_info,
            notary=notary,
            financials=financial,
            dates=dates,
            metadata={
                "pipeline_stage": "structured_extraction",
                "source_segments": len(segments),
            },
        )

        if self.persist:
            save_structured_document(result)

        return result