"""
SAON - Document Registry
------------------------
Registro central de documentos soporte notariales.

Usado por:
- ingestion
- validation
- structuring
- drafting
- segmentation
"""

# =========================================================
# 1) CATÁLOGO MAESTRO DE DOCUMENTOS
# =========================================================

MASTER_DOCUMENT_CATALOG = {
    # -----------------------------------------------------
    # IDENTIDAD / ESTADO CIVIL / PERSONA
    # -----------------------------------------------------
    "cedula_ciudadania": {
        "label": "Cédula de ciudadanía",
        "category": "identidad",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "cedula_extranjeria": {
        "label": "Cédula de extranjería",
        "category": "identidad",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "pasaporte": {
        "label": "Pasaporte",
        "category": "identidad",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "registro_civil_nacimiento": {
        "label": "Registro civil de nacimiento",
        "category": "estado_civil",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "registro_civil_matrimonio": {
        "label": "Registro civil de matrimonio",
        "category": "estado_civil",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "registro_civil_defuncion": {
        "label": "Registro civil de defunción",
        "category": "estado_civil",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "registro_civil_herederos": {
        "label": "Registros civiles de los herederos",
        "category": "estado_civil",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "declaracion_extrajuicio": {
        "label": "Declaración extrajuicio",
        "category": "declarativo",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # INMUEBLES / REGISTRALES / TRIBUTARIOS
    # -----------------------------------------------------
    "certificado_libertad": {
        "label": "Certificado de tradición y libertad",
        "category": "inmueble",
        "critical": True,
        "expiry_days": 30,
        "channels": ["presencial", "digital"]
    },
    "escritura_antecedente": {
        "label": "Escritura antecedente",
        "category": "inmueble",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "predial": {
        "label": "Impuesto predial",
        "category": "tributario",
        "critical": False,
        "expiry_days": 365,
        "channels": ["presencial", "digital"]
    },
    "valorizacion": {
        "label": "Paz y salvo de valorización",
        "category": "tributario",
        "critical": False,
        "expiry_days": 180,
        "channels": ["presencial", "digital"]
    },
    "paz_salvo_administracion": {
        "label": "Paz y salvo de administración",
        "category": "propiedad_horizontal",
        "critical": False,
        "expiry_days": 60,
        "channels": ["presencial", "digital"]
    },
    "plano_predial": {
        "label": "Plano predial o plano técnico",
        "category": "inmueble",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "certificado_catastral": {
        "label": "Certificado catastral",
        "category": "inmueble",
        "critical": False,
        "expiry_days": 180,
        "channels": ["presencial", "digital"]
    },
    "recibo_impuesto_registro": {
        "label": "Recibo de impuesto de registro",
        "category": "tributario",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # FINANCIEROS / GARANTÍAS
    # -----------------------------------------------------
    "soporte_credito": {
        "label": "Soporte del crédito o mutuo",
        "category": "financiero",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "paz_salvo_credito": {
        "label": "Paz y salvo del crédito",
        "category": "financiero",
        "critical": True,
        "expiry_days": 60,
        "channels": ["presencial", "digital"]
    },
    "certificacion_bancaria": {
        "label": "Certificación bancaria",
        "category": "financiero",
        "critical": False,
        "expiry_days": 90,
        "channels": ["presencial", "digital"]
    },
    "promesa_compraventa": {
        "label": "Promesa de compraventa",
        "category": "financiero",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # FAMILIA
    # -----------------------------------------------------
    "registro_civil_hijos": {
        "label": "Registros civiles de hijos",
        "category": "familia",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "acuerdo_privado": {
        "label": "Acuerdo privado entre partes",
        "category": "familia",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "inventario_bienes": {
        "label": "Inventario de bienes",
        "category": "familia_sucesion",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "avaluo_bienes": {
        "label": "Avalúo de bienes",
        "category": "familia_sucesion",
        "critical": False,
        "expiry_days": 180,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # SUCESIONES / TESTAMENTOS
    # -----------------------------------------------------
    "testamento_previo": {
        "label": "Testamento previo",
        "category": "sucesion",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "declaracion_herederos": {
        "label": "Declaración de herederos",
        "category": "sucesion",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # SOCIETARIO / COMERCIAL
    # -----------------------------------------------------
    "rut": {
        "label": "RUT",
        "category": "societario",
        "critical": True,
        "expiry_days": 365,
        "channels": ["presencial", "digital"]
    },
    "camara_comercio": {
        "label": "Certificado de Cámara de Comercio",
        "category": "societario",
        "critical": True,
        "expiry_days": 30,
        "channels": ["presencial", "digital"]
    },
    "minuta_constitucion": {
        "label": "Minuta de constitución",
        "category": "societario",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "estatutos_previos": {
        "label": "Estatutos previos",
        "category": "societario",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "acta_asamblea": {
        "label": "Acta de asamblea o junta",
        "category": "societario",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "identificacion_socios": {
        "label": "Identificación de socios o accionistas",
        "category": "societario",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # PODERES / REPRESENTACIÓN
    # -----------------------------------------------------
    "identificacion_otorgante": {
        "label": "Identificación del otorgante",
        "category": "poderes",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "identificacion_apoderado": {
        "label": "Identificación del apoderado",
        "category": "poderes",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "poder_previo": {
        "label": "Poder previo",
        "category": "poderes",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # JUDICIAL / CONCILIACIÓN / PROTOCOLIZACIÓN
    # -----------------------------------------------------
    "sentencia_judicial": {
        "label": "Sentencia judicial",
        "category": "judicial",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "acta_conciliacion": {
        "label": "Acta de conciliación",
        "category": "judicial",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "laudo_arbitral": {
        "label": "Laudo arbitral",
        "category": "judicial",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "documento_privado": {
        "label": "Documento privado",
        "category": "protocolizacion",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },

    # -----------------------------------------------------
    # CORRECCIONES / SUBSANACIONES
    # -----------------------------------------------------
    "escritura_referida": {
        "label": "Escritura pública referida",
        "category": "correccion",
        "critical": True,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    },
    "soporte_error": {
        "label": "Soporte del error o inconsistencia",
        "category": "correccion",
        "critical": False,
        "expiry_days": None,
        "channels": ["presencial", "digital"]
    }
}

# =========================================================
# 2) EQUIVALENCIAS DOCUMENTALES
# =========================================================

DOCUMENT_EQUIVALENCES = {
    "cedula_ciudadania": ["pasaporte", "cedula_extranjeria"],
    "sentencia_judicial": ["acta_conciliacion", "laudo_arbitral"],
    "inventario_bienes": ["avaluo_bienes"],
    "camara_comercio": ["rut"],  # útil como fallback parcial, no sustitución total
}

# =========================================================
# 3) DOCUMENTOS REQUERIDOS POR ACTO
# =========================================================

DOCUMENTS_BY_ACT = {
    # -----------------------------------------------------
    # INMOBILIARIO
    # -----------------------------------------------------
    "compraventa_inmueble": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [
            "predial",
            "valorizacion",
            "paz_salvo_administracion",
            "promesa_compraventa",
            "certificado_catastral"
        ],
        "conditional": [
            "plano_predial"
        ]
    },

    "permuta_inmueble": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [
            "predial",
            "valorizacion"
        ],
        "conditional": []
    },

    "dacion_pago_inmueble": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [
            "soporte_credito"
        ],
        "conditional": []
    },

    "donacion_inmueble": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [
            "predial",
            "valorizacion"
        ],
        "conditional": []
    },

    "constitucion_hipoteca": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente",
            "soporte_credito"
        ],
        "optional": [
            "certificacion_bancaria"
        ],
        "conditional": []
    },

    "cancelacion_hipoteca": {
        "required": [
            "cedula_ciudadania",
            "paz_salvo_credito",
            "escritura_antecedente"
        ],
        "optional": [],
        "conditional": []
    },

    "constitucion_usufructo": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [],
        "conditional": []
    },

    "constitucion_servidumbre": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [
            "plano_predial"
        ],
        "conditional": []
    },

    "constitucion_propiedad_horizontal": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente",
            "plano_predial"
        ],
        "optional": [
            "certificado_catastral"
        ],
        "conditional": []
    },

    "reforma_reglamento_ph": {
        "required": [
            "acta_asamblea",
            "escritura_antecedente"
        ],
        "optional": [],
        "conditional": []
    },

    "englobe_inmuebles": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "plano_predial"
        ],
        "optional": [
            "certificado_catastral"
        ],
        "conditional": []
    },

    "desenglobe_inmuebles": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "plano_predial"
        ],
        "optional": [
            "certificado_catastral"
        ],
        "conditional": []
    },

    "rectificacion_area": {
        "required": [
            "cedula_ciudadania",
            "plano_predial",
            "certificado_catastral"
        ],
        "optional": [],
        "conditional": []
    },

    "aclaracion_linderos": {
        "required": [
            "cedula_ciudadania",
            "plano_predial",
            "escritura_antecedente"
        ],
        "optional": [],
        "conditional": []
    },

    # -----------------------------------------------------
    # FAMILIA
    # -----------------------------------------------------
    "capitulaciones_matrimoniales": {
        "required": [
            "cedula_ciudadania"
        ],
        "optional": [
            "inventario_bienes"
        ],
        "conditional": []
    },

    "liquidacion_sociedad_conyugal": {
        "required": [
            "cedula_ciudadania",
            "registro_civil_matrimonio",
            "inventario_bienes"
        ],
        "optional": [
            "avaluo_bienes"
        ],
        "conditional": []
    },

    "union_marital_hecho": {
        "required": [
            "cedula_ciudadania"
        ],
        "optional": [
            "declaracion_extrajuicio"
        ],
        "conditional": []
    },

    "disolucion_union_marital": {
        "required": [
            "cedula_ciudadania"
        ],
        "optional": [
            "acuerdo_privado"
        ],
        "conditional": []
    },

    "liquidacion_sociedad_patrimonial_companeros": {
        "required": [
            "cedula_ciudadania",
            "inventario_bienes"
        ],
        "optional": [
            "avaluo_bienes"
        ],
        "conditional": []
    },

    "divorcio_mutuo_acuerdo": {
        "required": [
            "cedula_ciudadania",
            "registro_civil_matrimonio"
        ],
        "optional": [
            "registro_civil_hijos",
            "acuerdo_privado"
        ],
        "conditional": []
    },

    "cesacion_efectos_civiles": {
        "required": [
            "cedula_ciudadania",
            "registro_civil_matrimonio"
        ],
        "optional": [],
        "conditional": []
    },

    "separacion_bienes": {
        "required": [
            "cedula_ciudadania",
            "inventario_bienes"
        ],
        "optional": [
            "avaluo_bienes"
        ],
        "conditional": []
    },

    "constitucion_patrimonio_familia": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [
            "registro_civil_hijos"
        ],
        "conditional": []
    },

    "constitucion_afectacion_vivienda": {
        "required": [
            "cedula_ciudadania",
            "certificado_libertad",
            "escritura_antecedente"
        ],
        "optional": [],
        "conditional": []
    },

    # -----------------------------------------------------
    # SUCESIONES
    # -----------------------------------------------------
    "sucesion_notarial": {
        "required": [
            "registro_civil_defuncion",
            "registro_civil_herederos",
            "inventario_bienes"
        ],
        "optional": [
            "avaluo_bienes",
            "testamento_previo",
            "declaracion_herederos"
        ],
        "conditional": []
    },

    "liquidacion_herencia": {
        "required": [
            "registro_civil_defuncion",
            "registro_civil_herederos",
            "inventario_bienes"
        ],
        "optional": [
            "avaluo_bienes"
        ],
        "conditional": []
    },

    "particion_adjudicacion_bienes": {
        "required": [
            "inventario_bienes"
        ],
        "optional": [
            "avaluo_bienes"
        ],
        "conditional": []
    },

    "cesion_derechos_herenciales": {
        "required": [
            "registro_civil_defuncion",
            "registro_civil_herederos"
        ],
        "optional": [],
        "conditional": []
    },

    "testamento_abierto": {
        "required": [
            "cedula_ciudadania"
        ],
        "optional": [
            "testamento_previo"
        ],
        "conditional": []
    },

    "testamento_cerrado": {
        "required": [
            "cedula_ciudadania"
        ],
        "optional": [],
        "conditional": []
    },

    "revocacion_testamento": {
        "required": [
            "cedula_ciudadania"
        ],
        "optional": [
            "testamento_previo"
        ],
        "conditional": []
    },

    # -----------------------------------------------------
    # SOCIETARIO
    # -----------------------------------------------------
    "constitucion_sociedad_anonima": {
        "required": [
            "cedula_ciudadania",
            "rut",
            "minuta_constitucion",
            "identificacion_socios"
        ],
        "optional": [
            "camara_comercio"
        ],
        "conditional": []
    },

    "constitucion_sociedad_limitada": {
        "required": [
            "cedula_ciudadania",
            "rut",
            "minuta_constitucion",
            "identificacion_socios"
        ],
        "optional": [
            "camara_comercio"
        ],
        "conditional": []
    },

    "reforma_estatutos": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [
            "estatutos_previos"
        ],
        "conditional": []
    },

    "cambio_razon_social": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [],
        "conditional": []
    },

    "aumento_capital": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [],
        "conditional": []
    },

    "disminucion_capital": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [],
        "conditional": []
    },

    "cesion_cuotas_sociales": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [],
        "conditional": []
    },

    "fusion_societaria": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [
            "estatutos_previos"
        ],
        "conditional": []
    },

    "escision_societaria": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [
            "estatutos_previos"
        ],
        "conditional": []
    },

    "disolucion_sociedad": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [],
        "conditional": []
    },

    "liquidacion_privada_sociedad": {
        "required": [
            "acta_asamblea",
            "camara_comercio"
        ],
        "optional": [],
        "conditional": []
    },

    # -----------------------------------------------------
    # PODERES
    # -----------------------------------------------------
    "poder_general": {
        "required": [
            "identificacion_otorgante"
        ],
        "optional": [
            "identificacion_apoderado"
        ],
        "conditional": []
    },

    "poder_especial": {
        "required": [
            "identificacion_otorgante"
        ],
        "optional": [
            "identificacion_apoderado"
        ],
        "conditional": []
    },

    "revocatoria_poder": {
        "required": [
            "identificacion_otorgante"
        ],
        "optional": [
            "poder_previo"
        ],
        "conditional": []
    },

    # -----------------------------------------------------
    # PROTOCOLIZACIÓN / JUDICIAL
    # -----------------------------------------------------
    "protocolizacion_documento_privado": {
        "required": [
            "documento_privado"
        ],
        "optional": [],
        "conditional": []
    },

    "protocolizacion_acta_asamblea": {
        "required": [
            "acta_asamblea"
        ],
        "optional": [],
        "conditional": []
    },

    "cumplimiento_sentencia_conciliacion": {
        "required": [
            "sentencia_judicial"
        ],
        "optional": [
            "acta_conciliacion",
            "laudo_arbitral"
        ],
        "conditional": []
    },

    # -----------------------------------------------------
    # CORRECCIONES
    # -----------------------------------------------------
    "correccion_escritura_anterior": {
        "required": [
            "escritura_referida"
        ],
        "optional": [
            "soporte_error"
        ],
        "conditional": []
    },

    "escritura_aclaratoria": {
        "required": [
            "escritura_referida"
        ],
        "optional": [
            "soporte_error"
        ],
        "conditional": []
    },

    "escritura_correccion": {
        "required": [
            "escritura_referida"
        ],
        "optional": [
            "soporte_error"
        ],
        "conditional": []
    },

    "escritura_subsanacion": {
        "required": [
            "escritura_referida"
        ],
        "optional": [
            "soporte_error"
        ],
        "conditional": []
    },

    "cancelacion_gravamenes": {
        "required": [
            "escritura_referida"
        ],
        "optional": [
            "soporte_error"
        ],
        "conditional": []
    }
}

# =========================================================
# 4) DOCUMENTOS POR ETAPA DEL TRÁMITE
# =========================================================

DOCUMENT_STAGE_RULES = {
    "pre_radication": [
        "cedula_ciudadania",
        "certificado_libertad",
        "registro_civil_matrimonio",
        "registro_civil_defuncion",
        "camara_comercio"
    ],
    "drafting": [
        "escritura_antecedente",
        "inventario_bienes",
        "minuta_constitucion",
        "acta_asamblea",
        "soporte_credito"
    ],
    "validation": [
        "predial",
        "valorizacion",
        "paz_salvo_credito",
        "certificado_catastral",
        "identificacion_socios"
    ],
    "closing": [
        "recibo_impuesto_registro"
    ]
}

# =========================================================
# 5) REGLAS DE ESCALAMIENTO DOCUMENTAL
# =========================================================

DOCUMENT_ESCALATION_RULES = {
    "missing_critical_document": {
        "severity": "error",
        "human_review_required": True
    },
    "expired_document": {
        "severity": "warning",
        "human_review_required": True
    },
    "illegible_document": {
        "severity": "warning",
        "human_review_required": True
    },
    "inconsistent_document_data": {
        "severity": "error",
        "human_review_required": True
    },
    "equivalent_document_used": {
        "severity": "info",
        "human_review_required": False
    }
}

# =========================================================
# 6) REGLAS DE VIGENCIA ESPECIALES
# =========================================================

SPECIAL_EXPIRY_OVERRIDES = {
    "certificado_libertad": {
        "strict_if_acts": [
            "compraventa_inmueble",
            "constitucion_hipoteca",
            "donacion_inmueble"
        ],
        "recommended_max_days": 30
    },
    "camara_comercio": {
        "strict_if_acts": [
            "constitucion_sociedad_anonima",
            "reforma_estatutos",
            "fusion_societaria",
            "escision_societaria"
        ],
        "recommended_max_days": 30
    }
}
