from core.registries.acts import ACT_REGISTRY
from core.registries.documents import DOCUMENT_REGISTRY
from core.registries.sections import SECTION_REGISTRY
from core.registries.templates import TEMPLATE_BLOCK_REGISTRY, ACT_TEMPLATE_REGISTRY
from core.registries.validations import VALIDATION_REGISTRY


class RegistryIntegrityValidator:
    @staticmethod
    def validate():
        errors = []

        for act_key, act in ACT_REGISTRY.items():
            for doc in act.required_documents:
                if doc not in DOCUMENT_REGISTRY:
                    errors.append(f"{act_key}: documento inválido {doc}")

            for sec in act.required_sections:
                if sec not in SECTION_REGISTRY:
                    errors.append(f"{act_key}: sección inválida {sec}")

            if act.template_key and act.template_key not in ACT_TEMPLATE_REGISTRY:
                errors.append(f"{act_key}: template faltante")

            if act.validation_profile and act.validation_profile not in VALIDATION_REGISTRY:
                errors.append(f"{act_key}: validation profile faltante")

        return errors