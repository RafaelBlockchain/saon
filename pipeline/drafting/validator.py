from .schemas import DraftValidationResult
from core import LookupService


class DraftValidator:

    def validate_case(self, case: dict) -> DraftValidationResult:
        acto = case.get("acto", {}).get("principal", "")
        missing = []
        warnings = []

        validation_profile = LookupService.get_validation_for_act(acto)
        required_fields = validation_profile.required_fields if validation_profile else []
        required_template_vars = LookupService.get_required_template_variables_for_act(acto)

        for path in required_fields:
            if not self._has_path(case, path):
                missing.append(path)

        flat_case = self._flatten_case(case)

        for key in required_template_vars:
            if key not in flat_case and key not in case.get("estructura_juridica", {}):
                warnings.append(f"Variable de redacción ausente: {key}")

        return DraftValidationResult(
            is_valid=len(missing) == 0,
            missing_fields=missing,
            warnings=warnings
        )

    def _has_path(self, data: dict, path: str) -> bool:
        current = data
        for part in path.split("."):
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return False

        return current not in [None, "", [], {}]

    def _flatten_case(self, case: dict) -> dict:
        flat = {}

        def recurse(prefix, obj):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    recurse(f"{prefix}.{k}" if prefix else k, v)
            else:
                flat[prefix] = obj

        recurse("", case)
        return flat