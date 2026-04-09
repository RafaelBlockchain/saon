from .orchestrator import DocumentIngestionOrchestrator
from .schemas import NormalizedDocument


def ingest_document(file_path: str) -> NormalizedDocument:
    orchestrator = DocumentIngestionOrchestrator()
    return orchestrator.ingest(file_path)