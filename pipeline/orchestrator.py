from pipeline.ingestion.run_case import run_ingestion
from pipeline.segmentation.run_case import run_segmentation
from pipeline.structuring.run_case import run_structuring
from pipeline.validation.run_case import run_validation
from pipeline.anonymization.run_case import run_anonymization
from pipeline.drafting.run_case import run_drafting


def run_pipeline(payload: dict):
    state = run_ingestion(payload)
    state = run_segmentation(state)
    state = run_structuring(state)
    state = run_validation(state)
    state = run_anonymization(state)
    state = run_drafting(state)
    return state