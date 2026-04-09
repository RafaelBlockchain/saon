import re
from typing import Dict, List
from .schemas import AnonymizedParty


def mask_email(text: str) -> str:
    return re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[EMAIL_REDACTED]", text)


def mask_phone(text: str) -> str:
    return re.sub(r"\b(?:\+57\s?)?(3\d{9}|\d{7,10})\b", "[PHONE_REDACTED]", text)


def replace_parties_in_text(text: str, anonymized_parties: List[AnonymizedParty]) -> str:
    output = text

    for party in anonymized_parties:
        if party.original_name and party.anonymized_name:
            output = re.sub(
                re.escape(party.original_name),
                party.anonymized_name,
                output,
                flags=re.IGNORECASE,
            )

        if party.original_id_number and party.anonymized_id_number:
            output = re.sub(
                re.escape(party.original_id_number),
                party.anonymized_id_number,
                output,
            )

    return output


def anonymize_segments(segments: Dict[str, str], anonymized_parties: List[AnonymizedParty]) -> Dict[str, str]:
    result = {}

    for key, text in segments.items():
        masked = replace_parties_in_text(text, anonymized_parties)
        masked = mask_email(masked)
        masked = mask_phone(masked)
        result[key] = masked

    return result