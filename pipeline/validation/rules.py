# validation/rules.py

REQUIRED_FIELDS_BY_ACTO = {
    "compraventa": [
        "comparecencia",
        "objeto",
        "precio",
        "forma_pago",
        "firmas",
    ],
    "hipoteca": [
        "comparecencia",
        "objeto",
        "firmas",
    ],
    "sucesion": [
        "comparecencia",
        "objeto",
        "firmas",
    ],
    "donacion": [
        "comparecencia",
        "objeto",
        "firmas",
    ],
    "testamento": [
        "comparecencia",
        "objeto",
        "firmas",
    ],
}

SUPPORTED_ACTS = {
    "compraventa",
    "hipoteca",
    "sucesion",
    "donacion",
    "testamento",
    "permuta",
    "dacion_en_pago",
    "cesion_derechos",
    "cesion_cuotas",
    "usufructo",
    "nuda_propiedad",
    "servidumbre",
    "patrimonio_familia",
    "afectacion_vivienda",
    "leasing_inmobiliario",
    "cancelacion_hipoteca",
    "aclaracion_correccion",
    "subdivision",
    "englobe",
    "reglamento_propiedad_horizontal",
    "constitucion_sociedad",
    "reforma_estatutos",
    "poder",
    "capitulaciones",
    "liquidacion_sociedad_conyugal",
    "liquidacion_sociedad_patrimonial",
    "fiducia",
    "opcion_compra",
    "promesa_compraventa",
}

HIGH_RISK_FLAGS = {
    "hipoteca",
    "embargos",
    "patrimonio_familia",
    "afectacion_vivienda",
}

DEFAULT_SEVERITY_WEIGHTS = {
    "info": 1.0,
    "warning": 5.0,
    "error": 10.0,
}