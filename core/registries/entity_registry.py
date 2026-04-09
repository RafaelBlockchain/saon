"""
SAON - Entity Registry
----------------------
Registro central de entidades jurídicas y sensibles.

Usado por:
- anonymization
- structuring
- OCR
- validation
"""

# =========================================================
# 1) ENTIDADES PERSONALES
# =========================================================

PERSON_ENTITY = {
    "type": "persona",
    "patterns": [
        r"\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+\s[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+",
        r"\b[A-ZÁÉÍÓÚÑ]+\s[A-ZÁÉÍÓÚÑ]+",
    ],
    "roles": [
        "vendedor", "comprador", "otorgante", "compareciente",
        "heredero", "causante", "testador", "legatario",
        "apoderado", "mandante", "beneficiario",
        "representante legal", "socio", "accionista",
        "liquidador", "administrador"
    ],
    "anonymize": True,
    "token": "PERSONA"
}

# =========================================================
# 2) IDENTIFICACIÓN
# =========================================================

IDENTIFICATION_ENTITIES = {
    "cc": {
        "patterns": [r"\b\d{6,10}\b"],
        "token": "CC"
    },
    "nit": {
        "patterns": [r"\b\d{7,10}-\d\b"],
        "token": "NIT"
    },
    "pasaporte": {
        "patterns": [r"\b[A-Z0-9]{6,12}\b"],
        "token": "PASAPORTE"
    },
    "cedula_extranjeria": {
        "patterns": [r"\bCE\s?\d+\b"],
        "token": "CE"
    }
}

# =========================================================
# 3) BIENES INMUEBLES
# =========================================================

PROPERTY_ENTITIES = {
    "matricula_inmobiliaria": {
        "patterns": [
            r"\b\d{3}-\d{5,10}\b",
            r"\bmatr[ií]cula inmobiliaria\s*\d{3}-\d+\b"
        ],
        "token": "MATRICULA"
    },
    "cedula_catastral": {
        "patterns": [
            r"\b\d{2}-\d{2}-\d{3}-\d{4}-\d{5}\b",
            r"\bc[eé]dula catastral\s*\d+\b"
        ],
        "token": "CEDULA_CATASTRAL"
    },
    "direccion": {
        "patterns": [
            r"\bcalle\s\d+",
            r"\bcarrera\s\d+",
            r"\bavenida\s\d+",
            r"\bdiagonal\s\d+",
            r"\btransversal\s\d+"
        ],
        "token": "DIRECCION"
    }
}

# =========================================================
# 4) VALORES Y ECONÓMICOS
# =========================================================

FINANCIAL_ENTITIES = {
    "valor": {
        "patterns": [
            r"\$\s?\d{1,3}(?:\.\d{3})*(?:,\d+)?",
            r"\b\d+\s?pesos\b"
        ],
        "token": "VALOR"
    },
    "porcentaje": {
        "patterns": [
            r"\b\d{1,3}%\b"
        ],
        "token": "PORCENTAJE"
    }
}

# =========================================================
# 5) FECHAS
# =========================================================

DATE_ENTITIES = {
    "fecha": {
        "patterns": [
            r"\b\d{1,2}\sde\s[a-zA-Z]+\sde\s\d{4}\b",
            r"\b\d{2}/\d{2}/\d{4}\b"
        ],
        "token": "FECHA"
    }
}

# =========================================================
# 6) DOCUMENTOS Y REFERENCIAS
# =========================================================

DOCUMENT_ENTITIES = {
    "escritura": {
        "patterns": [
            r"\bescritura\s+p[uú]blica\s+\d+\b",
            r"\bescritura\s+\d+\b"
        ],
        "token": "ESCRITURA"
    },
    "registro_civil": {
        "patterns": [
            r"\bregistro civil\b"
        ],
        "token": "REGISTRO_CIVIL"
    },
    "sentencia": {
        "patterns": [
            r"\bsentencia\b",
            r"\bfallo\b"
        ],
        "token": "SENTENCIA"
    }
}

# =========================================================
# 7) ENTIDADES SOCIETARIAS
# =========================================================

CORPORATE_ENTITIES = {
    "razon_social": {
        "patterns": [
            r"\b[A-Z\s]+S\.A\.S\b",
            r"\b[A-Z\s]+LTDA\b",
            r"\b[A-Z\s]+S\.A\b"
        ],
        "token": "EMPRESA"
    }
}

# =========================================================
# 8) AGRUPACIÓN GLOBAL
# =========================================================

MASTER_ENTITY_REGISTRY = {
    "persona": PERSON_ENTITY,
    "identificacion": IDENTIFICATION_ENTITIES,
    "propiedad": PROPERTY_ENTITIES,
    "financiero": FINANCIAL_ENTITIES,
    "fecha": DATE_ENTITIES,
    "documentos": DOCUMENT_ENTITIES,
    "corporativo": CORPORATE_ENTITIES
}

# =========================================================
# 9) TOKENS DISPONIBLES
# =========================================================

ENTITY_TOKENS = [
    "PERSONA",
    "CC",
    "NIT",
    "PASAPORTE",
    "CE",
    "MATRICULA",
    "CEDULA_CATASTRAL",
    "DIRECCION",
    "VALOR",
    "PORCENTAJE",
    "FECHA",
    "ESCRITURA",
    "REGISTRO_CIVIL",
    "SENTENCIA",
    "EMPRESA"
]
