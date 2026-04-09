from core.services.registry_service import RegistryService
from core.services.minutas_service import MinutasService

class LookupService:
    @staticmethod
    def get_required_documents_for_act(act_key: str):
        act = RegistryService.get_act(act_key)
        return act.required_documents if act else []

    @staticmethod
    def get_required_sections_for_act(act_key: str):
        act = RegistryService.get_act(act_key)
        return act.required_sections if act else []

    @staticmethod
    def get_template_for_act(act_key: str):
        return RegistryService.get_template_for_act(act_key)

    @staticmethod
    def get_validation_for_act(act_key: str):
        act = RegistryService.get_act(act_key)
        if not act or not act.validation_profile:
            return None
        return RegistryService.get_validation_profile(act.validation_profile)

    @staticmethod
    def get_document_category(doc_key: str) -> str:
        doc = RegistryService.get_document(doc_key)
        return doc.category if doc else "desconocido"

    @staticmethod
    def document_exists(doc_key: str) -> bool:
        return RegistryService.get_document(doc_key) is not None

    @staticmethod
    def get_all_documents():
        from core.registries.documents import DOCUMENT_REGISTRY
        return DOCUMENT_REGISTRY

    @staticmethod
    def get_all_entities():
        from core.registries.entities import ENTITY_REGISTRY
        return ENTITY_REGISTRY

    @staticmethod
    def get_all_sections():
        from core.registries.sections import SECTION_REGISTRY
        return SECTION_REGISTRY

    @staticmethod
    def get_required_template_variables_for_act(act_key: str):
        """
        Variables mínimas esperadas por el drafting.
        Esto se puede volver más sofisticado luego.
        """
        blocks = LookupService.get_template_for_act(act_key)
        return blocks or []
    
    @staticmethod
    def buscar_minutas(area_derecho_id=None, tipo_documento_id=None, extension=None):
        return MinutasService.buscar_minutas(
            area_derecho_id=area_derecho_id,
            tipo_documento_id=tipo_documento_id,
            extension=extension
        )

    @staticmethod
    def buscar_minutas_por_nombre(texto: str):
        return MinutasService.buscar_por_nombre(texto)