import uuid


def generate_document_id() -> str:
    return str(uuid.uuid4())