from pipeline.validation.models import ValidationResult, ValidationIssue
from pipeline.validation.validators.required_fields import validate_required_fields
from pipeline.validation.validators.field_formats import validate_field_formats
from pipeline.validation.validators.consistency import validate_consistency
from pipeline.validation.validators.rules import evaluate_custom_rules
from pipeline.validation.validators.parties import validate_parties
from pipeline.validation.validators.property import validate_property
from pipeline.validation.validators.business import validate_business
from pipeline.validation.validators.restriction import validate_restrictions
from pipeline.validation.validators.scorer import score_issues


SUPPORTED_ACT_VALIDATORS = {
    "donacion": "DonacionValidator",
    "compraventa": "CompraventaValidator",
    "permuta": "PermutaValidator",
    "usufructo": "UsufructoValidator",
    "sucesion": "SucesionValidator",
    "testamento": "TestamentoValidator",
    "fiducia": "FiduciaValidator",
    "englobe": "EnglobeValidator",
    "subdivision": "SubdivisionValidator",
    "constitucion_sociedad": "ConstitucionSociedadValidator",
    "patrimonio_familia": "PatrimonioFamiliaValidator",
    "nuda_propiedad": "NudaPropiedadValidator",
    "promesa_compraventa": "PromesaCompraventaValidator",
    "leasing_inmobiliario": "LeasingInmobiliarioValidator",
    "dacion_en_pago": "DacionEnPagoValidator",
    "cancelacion_hipoteca": "CancelacionHipotecaValidator",
    "cesion_derechos": "CesionDerechosValidator",
    "cesion_cuotas": "CesionCuotasValidator",
    "liquidacion_sociedad_conyugal": "LiquidacionSociedadConyugalValidator",
    "liquidacion_sociedad_patrimonial": "LiquidacionSociedadPatrimonialValidator",
    "opcion_compra": "OpcionCompraValidator",
    "capitulaciones": "CapitulacionesValidator",
    "aclaracion_correccion": "AclaracionCorreccionValidator",
    "afectacion_vivienda": "AfectacionViviendaValidator",
    "reglamento_propiedad_horizontal": "ReglamentoPropiedadHorizontalValidator",
    "reforma_estatutos": "ReformaEstatutosValidator",
    "servidumbre": "ServidumbreValidator",
}


def _safe_get(obj, key, default=None):
    if obj is None:
        return default
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _extract_act(doc) -> str:
    acto = _safe_get(doc, "acto", {})
    if isinstance(acto, dict):
        return str(acto.get("principal", "desconocido")).strip().lower()
    return str(acto).strip().lower() if acto else "desconocido"


def _fallback_document_id(doc) -> str:
    document_id = _safe_get(doc, "document_id")
    return document_id if document_id else "unknown_document"


def _fallback_case_id(doc) -> str:
    case_id = _safe_get(doc, "case_id")
    return case_id if case_id else "unknown_case"


def _build_high_risk_issue() -> ValidationIssue:
    return ValidationIssue(
        code="HIGH_RISK_GENERIC",
        severity="warning",
        message="El caso presenta indicadores de alto riesgo.",
        field="risk",
        weight=15.0,
        requires_human_review=True,
        metadata={"risk_category": "generic"},
    )


def validate_document(doc) -> ValidationResult:
    issues = []
    validators_executed = []

    base_validators = [
        ("RequiredFieldsValidator", validate_required_fields),
        ("FieldFormatsValidator", validate_field_formats),
        ("ConsistencyValidator", validate_consistency),
        ("CustomRulesValidator", evaluate_custom_rules),
        ("PartiesValidator", validate_parties),
        ("PropertyValidator", validate_property),
        ("BusinessRulesValidator", validate_business),
        ("RestrictionValidator", validate_restrictions),
    ]

    for validator_name, validator_fn in base_validators:
        validators_executed.append(validator_name)
        issues.extend(validator_fn(doc))

    acto = _extract_act(doc)

    acto_supported = acto in SUPPORTED_ACT_VALIDATORS

    if acto_supported:
        validators_executed.append(SUPPORTED_ACT_VALIDATORS[acto])
    else:
        issues.append(
            ValidationIssue(
                code="ACT_NOT_SUPPORTED",
                severity="warning",
                message=f"El acto '{acto}' no está soportado explícitamente.",
                field="acto.principal",
                weight=5.0,
                metadata={"acto": acto},
            )
        )

    error_count = len([i for i in issues if i.severity in ("error", "critical")])
    warning_count = len([i for i in issues if i.severity == "warning"])

    risk_score = round(100.0 - score_issues(issues), 2)

    if risk_score >= 30 and not any(i.code.startswith("HIGH_RISK_") for i in issues):
        issues.append(_build_high_risk_issue())
        warning_count += 1

    is_valid = error_count == 0
    completeness_score = max(0.0, 100.0 - (warning_count * 5) - (error_count * 10))
    escalation_required = error_count > 0 or risk_score >= 30

    return ValidationResult(
        document_id=_fallback_document_id(doc),
        case_id=_fallback_case_id(doc),
        is_valid=is_valid,
        completeness_score=completeness_score,
        risk_score=risk_score,
        escalation_required=escalation_required,
        issues=issues,
        metadata={
            "pipeline_stage": "validation_completed",
            "acto": acto,
            "acto_supported": acto_supported,
            "validators_executed": validators_executed,
            "total_issues": len(issues),
            "issue_count": len(issues),
            "error_count": error_count,
            "warning_count": warning_count,
        },
    )


class ValidationEngine:
    """
    Interfaz oficial del motor de validación.
    """

    def process(self, doc) -> ValidationResult:
        return validate_document(doc)

    def validate(self, doc) -> ValidationResult:
        return self.process(doc)