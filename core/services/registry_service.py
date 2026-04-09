from core.registries.acts import ACT_REGISTRY
from core.registries.documents import DOCUMENT_REGISTRY
from core.registries.entities import ENTITY_REGISTRY
from core.registries.sections import SECTION_REGISTRY
from core.registries.templates import TEMPLATE_BLOCK_REGISTRY, ACT_TEMPLATE_REGISTRY
from core.registries.validations import VALIDATION_REGISTRY


class RegistryService:
    @staticmethod
    def get_act(key: str):
        return ACT_REGISTRY.get(key)

    @staticmethod
    def get_document(key: str):
        return DOCUMENT_REGISTRY.get(key)

    @staticmethod
    def get_entity(key: str):
        return ENTITY_REGISTRY.get(key)

    @staticmethod
    def get_section(key: str):
        return SECTION_REGISTRY.get(key)

    @staticmethod
    def get_template_block(key: str):
        return TEMPLATE_BLOCK_REGISTRY.get(key)

    @staticmethod
    def get_template_for_act(act_key: str):
        return ACT_TEMPLATE_REGISTRY.get(act_key, [])

    @staticmethod
    def get_validation_profile(key: str):
        return VALIDATION_REGISTRY.get(key)

    @staticmethod
    def has_document(key: str) -> bool:
        return key in DOCUMENT_REGISTRY

    @staticmethod
    def has_section(key: str) -> bool:
        return key in SECTION_REGISTRY

    @staticmethod
    def has_entity(key: str) -> bool:
        return key in ENTITY_REGISTRY

    @staticmethod
    def has_template_block(key: str) -> bool:
        return key in TEMPLATE_BLOCK_REGISTRY

    @staticmethod
    def has_validation_profile(key: str) -> bool:
        return key in VALIDATION_REGISTRY