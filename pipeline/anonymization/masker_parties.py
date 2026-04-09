from typing import List
from .schemas import AnonymizedParty


def mask_name(name: str, idx: int) -> str:
    return f"COMPARECIENTE_{idx:02d}"


def mask_id_number(id_number: str) -> str:
    if not id_number:
        return None
    if len(id_number) <= 4:
        return "***"
    return "*" * (len(id_number) - 4) + id_number[-4:]


def anonymize_parties(parties) -> List[AnonymizedParty]:
    result = []

    for idx, party in enumerate(parties, start=1):
        result.append(
            AnonymizedParty(
                original_name=party.name,
                anonymized_name=mask_name(party.name, idx),
                original_id_number=party.id_number,
                anonymized_id_number=mask_id_number(party.id_number),
                role=party.role,
            )
        )

    return result