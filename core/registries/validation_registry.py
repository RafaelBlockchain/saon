"""
SAON - Validation Registry
--------------------------
Registro central de validación jurídica y operativa.

Usado por:
- validation
- structuring
- drafting
- segmentation
"""

# =========================================================
# 1) REGLAS BASE GENERALES
# =========================================================

BASE_REQUIRED_FIELDS = [
    "acto.principal",
    "document_id",
    "partes",
    "estructura_juridica",
    "metadata"
]

BASE_REQUIRED_SECTIONS = [
    "comparecencia",
    "objeto",
    "firmas"
]

BASE_HIGH_RISK_FLAGS = [
    "hipoteca",
    "embargo",
    "patrimonio_familia",
    "afectacion_vivienda",
    "menores",
    "conflicto_herederos",
    "capacidad_testador",
    "representacion_incompleta",
    "falta_documento_soporte",
    "inconsistencia_partes",
    "inconsistencia_inmueble",
    "inconsistencia_valor",
    "inconsistencia_fechas"
]

# =========================================================
# 2) CAMPOS OBLIGATORIOS POR PERFIL DE VALIDACIÓN
# =========================================================

REQUIRED_FIELDS_BY_PROFILE = {

    # -----------------------------------------------------
    # INMOBILIARIO
    # -----------------------------------------------------
    "compraventa_inmueble": [
        "partes.vendedores",
        "partes.compradores",
        "inmueble.tipo",
        "inmueble.matricula_tokenizada",
        "negocio.precio",
        "negocio.forma_pago",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.precio",
        "estructura_juridica.forma_pago",
        "estructura_juridica.firmas"
    ],

    "permuta_inmueble": [
        "partes.vendedores",
        "partes.compradores",
        "inmueble.tipo",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    "dacion_pago_inmueble": [
        "partes.vendedores",
        "partes.compradores",
        "inmueble.tipo",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    "donacion_inmueble": [
        "partes.vendedores",
        "partes.compradores",
        "inmueble.tipo",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.aceptacion",
        "estructura_juridica.firmas"
    ],

    "constitucion_hipoteca": [
        "partes.vendedores",
        "partes.compradores",
        "inmueble.tipo",
        "inmueble.matricula_tokenizada",
        "negocio.precio",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.obligacion_garantizada",
        "estructura_juridica.firmas"
    ],

    "cancelacion_hipoteca": [
        "partes.vendedores",
        "inmueble.matricula_tokenizada",
        "estructura_juridica.comparecencia",
        "estructura_juridica.antecedentes",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    "constitucion_usufructo": [
        "partes.vendedores",
        "partes.compradores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    "constitucion_servidumbre": [
        "partes.vendedores",
        "partes.compradores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.inmueble",
        "estructura_juridica.firmas"
    ],

    "constitucion_propiedad_horizontal": [
        "partes.vendedores",
        "inmueble.tipo",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.inmueble",
        "estructura_juridica.anexos",
        "estructura_juridica.firmas"
    ],

    "englobe_inmuebles": [
        "partes.vendedores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.inmueble",
        "estructura_juridica.firmas"
    ],

    "desenglobe_inmuebles": [
        "partes.vendedores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.inmueble",
        "estructura_juridica.firmas"
    ],

    "rectificacion_area": [
        "partes.vendedores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.area",
        "estructura_juridica.firmas"
    ],

    "aclaracion_linderos": [
        "partes.vendedores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.linderos",
        "estructura_juridica.firmas"
    ],

    # -----------------------------------------------------
    # FAMILIA
    # -----------------------------------------------------
    "capitulaciones_matrimoniales": [
        "partes.vendedores",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    "liquidacion_sociedad_conyugal": [
        "partes.vendedores",
        "estructura_juridica.comparecencia",
        "estructura_juridica.inventario",
        "estructura_juridica.adjudicacion",
        "estructura_juridica.firmas"
    ],

    "union_marital_hecho": [
        "partes.vendedores",
        "estructura_juridica.comparecencia",
        "estructura_juridica.declaraciones",
        "estructura_juridica.firmas"
    ],

    "disolucion_union_marital": [
        "partes.vendedores",
        "estructura_juridica.comparecencia",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    "liquidacion_sociedad_patrimonial_companeros": [
        "partes.vendedores",
        "estructura_juridica.inventario",
        "estructura_juridica.adjudicacion",
        "estructura_juridica.firmas"
    ],

    "divorcio_mutuo_acuerdo": [
        "partes.vendedores",
        "estructura_juridica.comparecencia",
        "estructura_juridica.acuerdo",
        "estructura_juridica.firmas"
    ],

    "cesacion_efectos_civiles": [
        "partes.vendedores",
        "estructura_juridica.acuerdo",
        "estructura_juridica.firmas"
    ],

    "separacion_bienes": [
        "partes.vendedores",
        "estructura_juridica.inventario",
        "estructura_juridica.firmas"
    ],

    "constitucion_patrimonio_familia": [
        "partes.vendedores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    "constitucion_afectacion_vivienda": [
        "partes.vendedores",
        "inmueble.tipo",
        "estructura_juridica.objeto",
        "estructura_juridica.firmas"
    ],

    # -----------------------------------------------------
    # SUCESIONES
    # -----------------------------------------------------
    "sucesion_notarial": [
        "partes.otros",
        "estructura_juridica.comparecencia",
        "estructura_juridica.inventario",
        "estructura_juridica.adjudicacion",
        "estructura_juridica.firmas"
    ],
}