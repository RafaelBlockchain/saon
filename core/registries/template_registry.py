"""
SAON - Template Registry
------------------------
Registro central de plantillas jurídicas notariales.

Usado por:
- drafting
- validation
- structuring
"""

# =========================================================
# 1) BLOQUES BASE REUTILIZABLES
# =========================================================

TEMPLATE_BLOCKS = {
    "encabezado_escritura": {
        "description": "Bloque inicial de identificación del instrumento",
        "required": True
    },
    "comparecencia": {
        "description": "Identificación de comparecientes y calidad jurídica",
        "required": True
    },
    "antecedentes": {
        "description": "Contexto jurídico previo o título antecedente",
        "required": False
    },
    "declaraciones": {
        "description": "Declaraciones expresas de los otorgantes",
        "required": False
    },
    "manifestaciones": {
        "description": "Manifestaciones adicionales o constancias",
        "required": False
    },
    "objeto": {
        "description": "Contenido principal del acto jurídico",
        "required": True
    },
    "inmueble": {
        "description": "Descripción e identificación del bien inmueble",
        "required": False
    },
    "linderos": {
        "description": "Descripción de linderos del inmueble",
        "required": False
    },
    "area": {
        "description": "Área o cabida del inmueble",
        "required": False
    },
    "precio": {
        "description": "Precio o cuantía del negocio",
        "required": False
    },
    "forma_pago": {
        "description": "Forma de pago pactada",
        "required": False
    },
    "tradicion": {
        "description": "Tradición y entrega del bien",
        "required": False
    },
    "saneamiento": {
        "description": "Cláusulas de saneamiento",
        "required": False
    },
    "gastos": {
        "description": "Distribución de gastos e impuestos",
        "required": False
    },
    "obligacion_garantizada": {
        "description": "Detalle de obligación garantizada",
        "required": False
    },
    "inventario": {
        "description": "Inventario de bienes o derechos",
        "required": False
    },
    "avaluos": {
        "description": "Avalúos y valores asignados",
        "required": False
    },
    "adjudicacion": {
        "description": "Asignación o distribución de bienes/derechos",
        "required": False
    },
    "hijuelas": {
        "description": "Distribución específica por hijuelas",
        "required": False
    },
    "herederos": {
        "description": "Identificación de herederos o asignatarios",
        "required": False
    },
    "disposiciones": {
        "description": "Disposiciones testamentarias",
        "required": False
    },
    "legados": {
        "description": "Legados especiales",
        "required": False
    },
    "estatutos": {
        "description": "Texto estatutario o cláusulas societarias",
        "required": False
    },
    "capital": {
        "description": "Capital social o aportes",
        "required": False
    },
    "administracion": {
        "description": "Gobierno, administración y representación",
        "required": False
    },
    "reforma_estatutaria": {
        "description": "Modificación puntual de estatutos",
        "required": False
    },
    "disolucion": {
        "description": "Declaración de disolución",
        "required": False
    },
    "liquidacion": {
        "description": "Etapa liquidatoria o balance final",
        "required": False
    },
    "facultades": {
        "description": "Facultades conferidas en poder",
        "required": False
    },
    "protocolizacion": {
        "description": "Incorporación al protocolo notarial",
        "required": False
    },
    "documentos_protocolizados": {
        "description": "Lista de documentos protocolizados",
        "required": False
    },
    "cumplimiento_judicial": {
        "description": "Cumplimiento de providencia o acuerdo",
        "required": False
    },
    "correcciones": {
        "description": "Aclaraciones, correcciones o subsanaciones",
        "required": False
    },
    "cancelaciones": {
        "description": "Cancelaciones o levantamientos",
        "required": False
    },
    "anexos": {
        "description": "Documentos incorporados o protocolizados",
        "required": False
    },
    "aceptacion": {
        "description": "Aceptación expresa del acto",
        "required": False
    },
    "lectura_otorgamiento": {
        "description": "Lectura, aprobación y otorgamiento",
        "required": True
    },
    "firmas": {
        "description": "Firmas y autorización notarial",
        "required": True
    }
}

# =========================================================
# 2) VARIABLES BASE DE REDACCIÓN
# =========================================================

TEMPLATE_VARIABLES = {
    "header": [
        "numero_escritura",
        "fecha_otorgamiento",
        "ciudad",
        "notaria_nombre",
        "notario_nombre"
    ],
    "partes": [
        "comparecientes",
        "vendedores",
        "compradores",
        "otorgantes",
        "herederos",
        "testador",
        "socios",
        "apoderado",
        "mandante",
        "representante_legal"
    ],
    "identificacion": [
        "nombres_completos",
        "tipo_documento",
        "numero_documento",
        "estado_civil",
        "domicilio",
        "calidad_juridica"
    ],
    "inmueble": [
        "tipo_inmueble",
        "direccion_inmueble",
        "matricula_inmobiliaria",
        "cedula_catastral",
        "linderos",
        "area",
        "coeficiente"
    ],
    "negocio": [
        "precio",
        "forma_pago",
        "obligacion_garantizada",
        "porcentaje_derechos",
        "cuantia"
    ],
    "societario": [
        "razon_social",
        "tipo_sociedad",
        "objeto_social",
        "domicilio_social",
        "duracion",
        "capital_autorizado",
        "capital_suscrito",
        "capital_pagado",
        "representacion_legal"
    ],
    "familia": [
        "conyuges",
        "companeros_permanentes",
        "hijos_menores",
        "custodia",
        "alimentos",
        "visitas"
    ],
    "sucesion": [
        "causante",
        "fecha_defuncion",
        "herederos",
        "inventario_bienes",
        "avaluos",
        "hijuelas"
    ],
    "poderes": [
        "poderdante",
        "apoderado",
        "facultades",
        "vigencia"
    ],
    "documental": [
        "escritura_referida",
        "acto_referido",
        "documentos_anexos",
        "soportes"
    ]
}

# =========================================================
# 3) ORDEN DE BLOQUES POR ACTO
# =========================================================

TEMPLATE_FLOW_BY_ACT = {
    # -----------------------------------------------------
    # INMOBILIARIO
    # -----------------------------------------------------
    "compraventa_inmueble": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "inmueble",
        "linderos",
        "area",
        "precio",
        "forma_pago",
        "tradicion",
        "saneamiento",
        "gastos",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "permuta_inmueble": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "inmueble",
        "tradicion",
        "gastos",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "dacion_pago_inmueble": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "inmueble",
        "tradicion",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "donacion_inmueble": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "objeto",
        "inmueble",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "constitucion_hipoteca": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "inmueble",
        "obligacion_garantizada",
        "gastos",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "cancelacion_hipoteca": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "cancelaciones",
        "lectura_otorgamiento",
        "firmas"
    ],
    "constitucion_usufructo": [
        "encabezado_escritura",
        "comparecencia",
        "objeto",
        "inmueble",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "constitucion_servidumbre": [
        "encabezado_escritura",
        "comparecencia",
        "objeto",
        "inmueble",
        "linderos",
        "lectura_otorgamiento",
        "firmas"
    ],
    "constitucion_propiedad_horizontal": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "inmueble",
        "linderos",
        "area",
        "anexos",
        "lectura_otorgamiento",
        "firmas"
    ],
    "reforma_reglamento_ph": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "anexos",
        "lectura_otorgamiento",
        "firmas"
    ],
    "englobe_inmuebles": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "inmueble",
        "linderos",
        "area",
        "lectura_otorgamiento",
        "firmas"
    ],
    "desenglobe_inmuebles": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "inmueble",
        "linderos",
        "area",
        "lectura_otorgamiento",
        "firmas"
    ],
    "rectificacion_area": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "area",
        "lectura_otorgamiento",
        "firmas"
    ],
    "aclaracion_linderos": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "linderos",
        "lectura_otorgamiento",
        "firmas"
    ],

    # -----------------------------------------------------
    # FAMILIA
    # -----------------------------------------------------
    "capitulaciones_matrimoniales": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "objeto",
        "inventario",
        "lectura_otorgamiento",
        "firmas"
    ],
    "liquidacion_sociedad_conyugal": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "inventario",
        "avaluos",
        "adjudicacion",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "union_marital_hecho": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "manifestaciones",
        "lectura_otorgamiento",
        "firmas"
    ],
    "disolucion_union_marital": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "lectura_otorgamiento",
        "firmas"
    ],
    "liquidacion_sociedad_patrimonial_companeros": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "inventario",
        "avaluos",
        "adjudicacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "divorcio_mutuo_acuerdo": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "acuerdo",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "cesacion_efectos_civiles": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "acuerdo",
        "lectura_otorgamiento",
        "firmas"
    ],
    "separacion_bienes": [
        "encabezado_escritura",
        "comparecencia",
        "inventario",
        "adjudicacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "constitucion_patrimonio_familia": [
        "encabezado_escritura",
        "comparecencia",
        "objeto",
        "inmueble",
        "lectura_otorgamiento",
        "firmas"
    ],
    "constitucion_afectacion_vivienda": [
        "encabezado_escritura",
        "comparecencia",
        "objeto",
        "inmueble",
        "lectura_otorgamiento",
        "firmas"
    ],

    # -----------------------------------------------------
    # SUCESIONES
    # -----------------------------------------------------
    "sucesion_notarial": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "herederos",
        "inventario",
        "avaluos",
        "adjudicacion",
        "hijuelas",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "liquidacion_herencia": [
        "encabezado_escritura",
        "comparecencia",
        "inventario",
        "avaluos",
        "adjudicacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "particion_adjudicacion_bienes": [
        "encabezado_escritura",
        "comparecencia",
        "inventario",
        "adjudicacion",
        "hijuelas",
        "lectura_otorgamiento",
        "firmas"
    ],
    "cesion_derechos_herenciales": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "testamento_abierto": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "disposiciones",
        "legados",
        "lectura_otorgamiento",
        "firmas"
    ],
    "testamento_cerrado": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "lectura_otorgamiento",
        "firmas"
    ],
    "revocacion_testamento": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "lectura_otorgamiento",
        "firmas"
    ],

    # -----------------------------------------------------
    # SOCIETARIO
    # -----------------------------------------------------
    "constitucion_sociedad_anonima": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "estatutos",
        "capital",
        "administracion",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "constitucion_sociedad_limitada": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "estatutos",
        "capital",
        "administracion",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "reforma_estatutos": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "reforma_estatutaria",
        "lectura_otorgamiento",
        "firmas"
    ],
    "cambio_razon_social": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "reforma_estatutaria",
        "lectura_otorgamiento",
        "firmas"
    ],
    "aumento_capital": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "capital",
        "lectura_otorgamiento",
        "firmas"
    ],
    "disminucion_capital": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "capital",
        "lectura_otorgamiento",
        "firmas"
    ],
    "cesion_cuotas_sociales": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "precio",
        "aceptacion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "fusion_societaria": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "anexos",
        "lectura_otorgamiento",
        "firmas"
    ],
    "escision_societaria": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "anexos",
        "lectura_otorgamiento",
        "firmas"
    ],
    "disolucion_sociedad": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "disolucion",
        "lectura_otorgamiento",
        "firmas"
    ],
    "liquidacion_privada_sociedad": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "inventario",
        "liquidacion",
        "lectura_otorgamiento",
        "firmas"
    ],

    # -----------------------------------------------------
    # PODERES
    # -----------------------------------------------------
    "poder_general": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "facultades",
        "lectura_otorgamiento",
        "firmas"
    ],
    "poder_especial": [
        "encabezado_escritura",
        "comparecencia",
        "declaraciones",
        "facultades",
        "lectura_otorgamiento",
        "firmas"
    ],
    "revocatoria_poder": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "objeto",
        "lectura_otorgamiento",
        "firmas"
    ],

    # -----------------------------------------------------
    # PROTOCOLIZACIÓN / JUDICIAL
    # -----------------------------------------------------
    "protocolizacion_documento_privado": [
        "encabezado_escritura",
        "comparecencia",
        "protocolizacion",
        "documentos_protocolizados",
        "lectura_otorgamiento",
        "firmas"
    ],
    "protocolizacion_acta_asamblea": [
        "encabezado_escritura",
        "comparecencia",
        "protocolizacion",
        "documentos_protocolizados",
        "lectura_otorgamiento",
        "firmas"
    ],
    "cumplimiento_sentencia_conciliacion": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "cumplimiento_judicial",
        "objeto",
        "lectura_otorgamiento",
        "firmas"
    ],

    # -----------------------------------------------------
    # CORRECCIONES
    # -----------------------------------------------------
    "correccion_escritura_anterior": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "correcciones",
        "lectura_otorgamiento",
        "firmas"
    ],
    "escritura_aclaratoria": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "correcciones",
        "lectura_otorgamiento",
        "firmas"
    ],
    "escritura_correccion": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "correcciones",
        "lectura_otorgamiento",
        "firmas"
    ],
    "escritura_subsanacion": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "correcciones",
        "lectura_otorgamiento",
        "firmas"
    ],
    "cancelacion_gravamenes": [
        "encabezado_escritura",
        "comparecencia",
        "antecedentes",
        "cancelaciones",
        "lectura_otorgamiento",
        "firmas"
    ]
}

# =========================================================
# 4) VARIABLES REQUERIDAS POR ACTO
# =========================================================

REQUIRED_TEMPLATE_VARIABLES_BY_ACT = {
    "compraventa_inmueble": [
        "vendedores",
        "compradores",
        "tipo_inmueble",
        "direccion_inmueble",
        "matricula_inmobiliaria",
        "precio",
        "forma_pago"
    ],
    "constitucion_hipoteca": [
        "otorgantes",
        "tipo_inmueble",
        "matricula_inmobiliaria",
        "obligacion_garantizada"
    ],
    "divorcio_mutuo_acuerdo": [
        "conyuges"
    ],
    "sucesion_notarial": [
        "causante",
        "herederos",
        "inventario_bienes"
    ],
    "testamento_abierto": [
        "testador"
    ],
    "constitucion_sociedad_anonima": [
        "socios",
        "razon_social",
        "tipo_sociedad",
        "capital_autorizado",
        "capital_suscrito",
        "capital_pagado"
    ],
    "poder_general": [
        "poderdante",
        "apoderado",
        "facultades"
    ]
}

# =========================================================
# 5) TIPO DE ESTILO DE REDACCIÓN POR ACTO
# =========================================================

DRAFTING_STYLE_BY_ACT = {
    "compraventa_inmueble": "contractual_notarial",
    "permuta_inmueble": "contractual_notarial",
    "dacion_pago_inmueble": "contractual_notarial",
    "donacion_inmueble": "contractual_notarial",
    "constitucion_hipoteca": "garantia_real_notarial",
    "cancelacion_hipoteca": "levantamiento_notarial",
    "capitulaciones_matrimoniales": "familia_patrimonial",
    "liquidacion_sociedad_conyugal": "familia_liquidacion",
    "union_marital_hecho": "declarativo_familiar",
    "divorcio_mutuo_acuerdo": "familia_acuerdo",
    "sucesion_notarial": "sucesoral_notarial",
    "testamento_abierto": "ultima_voluntad",
    "constitucion_sociedad_anonima": "societario_constitucion",
    "reforma_estatutos": "societario_reforma",
    "poder_general": "mandato_notarial",
    "protocolizacion_documento_privado": "protocolizacion_formal",
    "correccion_escritura_anterior": "subsanacion_notarial"
}

# =========================================================
# 6) BLOQUES OPCIONALES INTELIGENTES
# =========================================================

OPTIONAL_BLOCKS_BY_ACT = {
    "compraventa_inmueble": ["saneamiento", "gastos", "anexos"],
    "constitucion_hipoteca": ["gastos", "anexos"],
    "liquidacion_sociedad_conyugal": ["avaluos"],
    "sucesion_notarial": ["hijuelas", "avaluos"],
    "constitucion_sociedad_anonima": ["aceptacion"],
    "poder_general": ["declaraciones"],
    "correccion_escritura_anterior": ["anexos"]
}
