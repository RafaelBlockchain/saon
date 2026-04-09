from collections import defaultdict

MASTER_ACTS = [

    # =========================================================
    # 1) ACTOS SOBRE INMUEBLES Y DERECHOS REALES
    # =========================================================

    {
        "id": "compraventa_inmueble",
        "nombre": "Compraventa de inmueble",
        "categoria": "inmobiliario",
        "subcategoria": "transferencia_dominio",
        "aliases": ["venta de inmueble", "compraventa", "venta real y efectiva"],
        "keywords": ["vende", "compraventa", "transfiere", "precio", "inmueble"],
        "required_sections": [
            "comparecencia", "antecedentes", "objeto", "inmueble",
            "precio", "forma_pago", "tradicion", "saneamiento",
            "gastos", "aceptacion", "firmas"
        ],
        "required_documents": [
            "certificado_libertad", "predial", "valorizacion",
            "escritura_antecedente", "paz_salvo_administracion"
        ],
        "sensitive_entities": [
            "persona", "cc", "matricula", "cedula_catastral",
            "direccion", "valor", "fecha"
        ],
        "validation_profile": "compraventa_inmueble",
        "template_key": "compraventa_inmueble",
        "risk_flags": ["hipoteca", "embargo", "patrimonio_familia", "afectacion_vivienda"]
    },

    {
        "id": "permuta_inmueble",
        "nombre": "Permuta de inmueble",
        "categoria": "inmobiliario",
        "subcategoria": "transferencia_dominio",
        "aliases": ["permuta", "intercambio de inmuebles"],
        "keywords": ["permuta", "intercambio", "entrega recíproca"],
        "required_sections": [
            "comparecencia", "objeto", "inmueble", "tradicion",
            "gastos", "aceptacion", "firmas"
        ],
        "required_documents": [
            "certificado_libertad", "predial", "valorizacion", "escritura_antecedente"
        ],
        "sensitive_entities": ["persona", "cc", "matricula", "direccion", "fecha"],
        "validation_profile": "permuta_inmueble",
        "template_key": "permuta_inmueble",
        "risk_flags": ["hipoteca", "embargo"]
    },

    {
        "id": "dacion_pago_inmueble",
        "nombre": "Dación en pago de inmueble",
        "categoria": "inmobiliario",
        "subcategoria": "transferencia_dominio",
        "aliases": ["dación en pago", "pago con inmueble"],
        "keywords": ["dación en pago", "obligación", "acreedor", "deudor"],
        "required_sections": [
            "comparecencia", "objeto", "inmueble", "antecedentes",
            "tradicion", "aceptacion", "firmas"
        ],
        "required_documents": [
            "certificado_libertad", "escritura_antecedente"
        ],
        "sensitive_entities": ["persona", "cc", "matricula", "valor"],
        "validation_profile": "dacion_pago_inmueble",
        "template_key": "dacion_pago_inmueble",
        "risk_flags": ["embargo", "hipoteca"]
    },

    {
        "id": "donacion_inmueble",
        "nombre": "Donación de inmueble",
        "categoria": "inmobiliario",
        "subcategoria": "transferencia_dominio",
        "aliases": ["donación", "transferencia gratuita"],
        "keywords": ["donación", "dona", "gratuitamente"],
        "required_sections": [
            "comparecencia", "objeto", "inmueble", "aceptacion", "firmas"
        ],
        "required_documents": [
            "certificado_libertad", "escritura_antecedente"
        ],
        "sensitive_entities": ["persona", "cc", "matricula", "direccion"],
        "validation_profile": "donacion_inmueble",
        "template_key": "donacion_inmueble",
        "risk_flags": ["reserva_usufructo"]
    },

    {
        "id": "cesion_derechos_dominio",
        "nombre": "Cesión de derechos de dominio",
        "categoria": "inmobiliario",
        "subcategoria": "transferencia_dominio",
        "aliases": ["cesión de dominio"],
        "keywords": ["cede", "cesión", "derechos de dominio"],
        "required_sections": ["comparecencia", "objeto", "aceptacion", "firmas"],
        "required_documents": ["escritura_antecedente"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "cesion_derechos_dominio",
        "template_key": "cesion_derechos_dominio",
        "risk_flags": []
    },

    {
        "id": "cesion_derechos_hereditarios_inmueble",
        "nombre": "Cesión de derechos hereditarios sobre inmueble",
        "categoria": "sucesion",
        "subcategoria": "transferencia_derechos",
        "aliases": ["cesión de derechos hereditarios"],
        "keywords": ["derechos hereditarios", "herencia", "cede"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["registro_civil_defuncion", "soporte_sucesion"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "cesion_derechos_hereditarios",
        "template_key": "cesion_derechos_hereditarios",
        "risk_flags": ["conflicto_herederos"]
    },

    {
        "id": "adjudicacion_inmueble",
        "nombre": "Adjudicación de inmueble",
        "categoria": "inmobiliario",
        "subcategoria": "adjudicacion",
        "aliases": ["adjudicación"],
        "keywords": ["adjudica", "adjudicación"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["acto_base_adjudicacion"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "adjudicacion_inmueble",
        "template_key": "adjudicacion_inmueble",
        "risk_flags": []
    },

    {
        "id": "aporte_inmueble_sociedad",
        "nombre": "Aporte de inmueble a sociedad",
        "categoria": "societario",
        "subcategoria": "aportes",
        "aliases": ["aporte en especie de inmueble"],
        "keywords": ["aporte", "sociedad", "capital", "inmueble"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["certificado_libertad", "documento_societario"],
        "sensitive_entities": ["persona", "cc", "nit", "matricula", "valor"],
        "validation_profile": "aporte_inmueble_sociedad",
        "template_key": "aporte_inmueble_sociedad",
        "risk_flags": []
    },

    {
        "id": "transferencia_fiduciaria_inmueble",
        "nombre": "Transferencia fiduciaria de inmueble",
        "categoria": "mercantil",
        "subcategoria": "fiducia",
        "aliases": ["fiducia inmobiliaria", "transferencia fiduciaria"],
        "keywords": ["fiducia", "fiduciaria", "transferencia fiduciaria"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["contrato_fiducia", "certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "nit", "matricula"],
        "validation_profile": "transferencia_fiduciaria_inmueble",
        "template_key": "transferencia_fiduciaria_inmueble",
        "risk_flags": []
    },

    {
        "id": "retroventa_inmueble",
        "nombre": "Readquisición o retroventa",
        "categoria": "inmobiliario",
        "subcategoria": "transferencia_dominio",
        "aliases": ["retroventa", "readquisición"],
        "keywords": ["retroventa", "readquisición"],
        "required_sections": ["comparecencia", "objeto", "antecedentes", "firmas"],
        "required_documents": ["escritura_antecedente"],
        "sensitive_entities": ["persona", "cc", "matricula", "valor"],
        "validation_profile": "retroventa_inmueble",
        "template_key": "retroventa_inmueble",
        "risk_flags": []
    },

    # ---------------------------------------------------------
    # Promesas y negocios preparatorios
    # ---------------------------------------------------------

    {
        "id": "protocolizacion_promesa",
        "nombre": "Protocolización / elevación de promesa",
        "categoria": "inmobiliario",
        "subcategoria": "preparatorio",
        "aliases": ["elevación de promesa", "protocolización de promesa"],
        "keywords": ["promesa", "protocolización", "elevación"],
        "required_sections": ["comparecencia", "antecedentes", "anexos", "firmas"],
        "required_documents": ["promesa_documento_privado"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "protocolizacion_promesa",
        "template_key": "protocolizacion_promesa",
        "risk_flags": []
    },

    {
        "id": "formalizacion_acuerdo_previos_inmueble",
        "nombre": "Formalización de acuerdos previos sobre inmueble",
        "categoria": "inmobiliario",
        "subcategoria": "preparatorio",
        "aliases": ["aclaración de acuerdos previos"],
        "keywords": ["acuerdo previo", "formalización"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["documento_base"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "formalizacion_acuerdo_previos_inmueble",
        "template_key": "formalizacion_acuerdo_previos_inmueble",
        "risk_flags": []
    },

    # ---------------------------------------------------------
    # Gravámenes y garantías reales
    # ---------------------------------------------------------

    {
        "id": "constitucion_hipoteca",
        "nombre": "Constitución de hipoteca",
        "categoria": "inmobiliario",
        "subcategoria": "gravamen",
        "aliases": ["hipoteca", "garantía hipotecaria"],
        "keywords": ["hipoteca", "garantía hipotecaria", "acreedor", "deudor"],
        "required_sections": [
            "comparecencia", "objeto", "inmueble", "obligacion_garantizada",
            "gastos", "aceptacion", "firmas"
        ],
        "required_documents": [
            "certificado_libertad", "soporte_credito", "escritura_antecedente"
        ],
        "sensitive_entities": ["persona", "cc", "matricula", "valor", "nit"],
        "validation_profile": "constitucion_hipoteca",
        "template_key": "constitucion_hipoteca",
        "risk_flags": ["hipoteca"]
    },

    {
        "id": "ampliacion_hipoteca",
        "nombre": "Ampliación de hipoteca",
        "categoria": "inmobiliario",
        "subcategoria": "gravamen",
        "aliases": ["ampliación hipotecaria"],
        "keywords": ["ampliación de hipoteca", "aumenta garantía"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_hipoteca_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula", "valor"],
        "validation_profile": "ampliacion_hipoteca",
        "template_key": "ampliacion_hipoteca",
        "risk_flags": ["hipoteca"]
    },

    {
        "id": "modificacion_hipoteca",
        "nombre": "Modificación de hipoteca",
        "categoria": "inmobiliario",
        "subcategoria": "gravamen",
        "aliases": ["modificación hipotecaria"],
        "keywords": ["modificación de hipoteca"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_hipoteca_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "modificacion_hipoteca",
        "template_key": "modificacion_hipoteca",
        "risk_flags": ["hipoteca"]
    },

    {
        "id": "cesion_credito_hipotecario",
        "nombre": "Cesión de crédito hipotecario",
        "categoria": "inmobiliario",
        "subcategoria": "gravamen",
        "aliases": ["cesión hipotecaria"],
        "keywords": ["cesión de crédito hipotecario", "cedente", "cesionario"],
        "required_sections": ["comparecencia", "objeto", "antecedentes", "firmas"],
        "required_documents": ["soporte_credito", "escritura_hipoteca_anterior"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "cesion_credito_hipotecario",
        "template_key": "cesion_credito_hipotecario",
        "risk_flags": ["hipoteca"]
    },

    {
        "id": "cancelacion_hipoteca",
        "nombre": "Cancelación de hipoteca",
        "categoria": "inmobiliario",
        "subcategoria": "gravamen",
        "aliases": ["levantamiento de hipoteca"],
        "keywords": ["cancelación de hipoteca", "levanta hipoteca", "cancela hipoteca"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["paz_y_salvo_credito", "escritura_hipoteca_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "cancelacion_hipoteca",
        "template_key": "cancelacion_hipoteca",
        "risk_flags": []
    },

    {
        "id": "constitucion_anticresis",
        "nombre": "Constitución de anticresis",
        "categoria": "inmobiliario",
        "subcategoria": "gravamen",
        "aliases": ["anticresis"],
        "keywords": ["anticresis", "frutos del inmueble"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["escritura_antecedente"],
        "sensitive_entities": ["persona", "cc", "matricula", "valor"],
        "validation_profile": "constitucion_anticresis",
        "template_key": "constitucion_anticresis",
        "risk_flags": []
    },

    {
        "id": "cancelacion_anticresis",
        "nombre": "Cancelación de anticresis",
        "categoria": "inmobiliario",
        "subcategoria": "gravamen",
        "aliases": ["levantamiento de anticresis"],
        "keywords": ["cancelación de anticresis"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_anticresis_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "cancelacion_anticresis",
        "template_key": "cancelacion_anticresis",
        "risk_flags": []
    },

    # ---------------------------------------------------------
    # Limitaciones y desmembraciones del dominio
    # ---------------------------------------------------------

    {
        "id": "constitucion_usufructo",
        "nombre": "Constitución de usufructo",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["usufructo"],
        "keywords": ["usufructo", "usufructuario", "nudo propietario"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "constitucion_usufructo",
        "template_key": "constitucion_usufructo",
        "risk_flags": []
    },

    {
        "id": "cesion_usufructo",
        "nombre": "Cesión de usufructo",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["cesión de usufructo"],
        "keywords": ["cede usufructo"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_usufructo_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "cesion_usufructo",
        "template_key": "cesion_usufructo",
        "risk_flags": []
    },

    {
        "id": "renuncia_usufructo",
        "nombre": "Renuncia de usufructo",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["renuncia al usufructo"],
        "keywords": ["renuncia usufructo"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_usufructo_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "renuncia_usufructo",
        "template_key": "renuncia_usufructo",
        "risk_flags": []
    },

    {
        "id": "cancelacion_usufructo",
        "nombre": "Cancelación / extinción de usufructo",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["extinción de usufructo"],
        "keywords": ["cancelación usufructo", "extinción usufructo"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_usufructo_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "cancelacion_usufructo",
        "template_key": "cancelacion_usufructo",
        "risk_flags": []
    },

    {
        "id": "constitucion_uso",
        "nombre": "Constitución de uso",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["derecho de uso"],
        "keywords": ["uso", "derecho de uso"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["certificado_libertad"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "constitucion_uso",
        "template_key": "constitucion_uso",
        "risk_flags": []
    },

    {
        "id": "constitucion_habitacion",
        "nombre": "Constitución de habitación",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["derecho de habitación"],
        "keywords": ["habitación", "derecho de habitación"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["certificado_libertad"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "constitucion_habitacion",
        "template_key": "constitucion_habitacion",
        "risk_flags": []
    },

    {
        "id": "constitucion_servidumbre",
        "nombre": "Constitución de servidumbre",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["servidumbre"],
        "keywords": ["servidumbre", "predio dominante", "predio sirviente"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["planos", "certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "constitucion_servidumbre",
        "template_key": "constitucion_servidumbre",
        "risk_flags": []
    },

    {
        "id": "modificacion_servidumbre",
        "nombre": "Modificación de servidumbre",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["reforma de servidumbre"],
        "keywords": ["modificación de servidumbre"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_servidumbre_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "modificacion_servidumbre",
        "template_key": "modificacion_servidumbre",
        "risk_flags": []
    },

    {
        "id": "cancelacion_servidumbre",
        "nombre": "Cancelación / extinción de servidumbre",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["extinción de servidumbre"],
        "keywords": ["cancelación de servidumbre", "extinción de servidumbre"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_servidumbre_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "cancelacion_servidumbre",
        "template_key": "cancelacion_servidumbre",
        "risk_flags": []
    },

    {
        "id": "derecho_superficie",
        "nombre": "Constitución de derecho de superficie",
        "categoria": "inmobiliario",
        "subcategoria": "desmembracion_dominio",
        "aliases": ["derecho de superficie"],
        "keywords": ["superficie", "derecho de superficie"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["documento_habilitante"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "derecho_superficie",
        "template_key": "derecho_superficie",
        "risk_flags": []
    },

    {
        "id": "condicion_resolutoria",
        "nombre": "Constitución de condición resolutoria / pacto accesorio registrable",
        "categoria": "inmobiliario",
        "subcategoria": "limitaciones",
        "aliases": ["condición resolutoria"],
        "keywords": ["condición resolutoria", "pacto accesorio"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_principal"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "condicion_resolutoria",
        "template_key": "condicion_resolutoria",
        "risk_flags": []
    },

    {
        "id": "cancelacion_condicion_limitacion",
        "nombre": "Cancelación de condición o limitación registrable",
        "categoria": "inmobiliario",
        "subcategoria": "limitaciones",
        "aliases": ["cancelación de limitación"],
        "keywords": ["cancelación de condición", "cancelación de limitación"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "cancelacion_condicion_limitacion",
        "template_key": "cancelacion_condicion_limitacion",
        "risk_flags": []
    },

    # ---------------------------------------------------------
    # Patrimonios y afectaciones familiares
    # ---------------------------------------------------------

    {
        "id": "constitucion_patrimonio_familia",
        "nombre": "Constitución de patrimonio de familia inembargable",
        "categoria": "familia",
        "subcategoria": "patrimonio_familiar",
        "aliases": ["patrimonio de familia"],
        "keywords": ["patrimonio de familia", "inembargable"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["registro_civil", "certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "constitucion_patrimonio_familia",
        "template_key": "constitucion_patrimonio_familia",
        "risk_flags": ["patrimonio_familia"]
    },

    {
        "id": "modificacion_patrimonio_familia",
        "nombre": "Modificación de patrimonio de familia",
        "categoria": "familia",
        "subcategoria": "patrimonio_familiar",
        "aliases": ["reforma de patrimonio de familia"],
        "keywords": ["modificación patrimonio de familia"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_patrimonio_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "modificacion_patrimonio_familia",
        "template_key": "modificacion_patrimonio_familia",
        "risk_flags": ["patrimonio_familia"]
    },

    {
        "id": "cancelacion_patrimonio_familia",
        "nombre": "Levantamiento / cancelación de patrimonio de familia",
        "categoria": "familia",
        "subcategoria": "patrimonio_familiar",
        "aliases": ["levantamiento de patrimonio de familia"],
        "keywords": ["cancelación patrimonio de familia", "levantamiento"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_patrimonio_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "cancelacion_patrimonio_familia",
        "template_key": "cancelacion_patrimonio_familia",
        "risk_flags": []
    },

    {
        "id": "constitucion_afectacion_vivienda",
        "nombre": "Constitución de afectación a vivienda familiar",
        "categoria": "familia",
        "subcategoria": "patrimonio_familiar",
        "aliases": ["afectación a vivienda familiar"],
        "keywords": ["afectación a vivienda familiar"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["registro_civil", "certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "constitucion_afectacion_vivienda",
        "template_key": "constitucion_afectacion_vivienda",
        "risk_flags": ["afectacion_vivienda"]
    },

    {
        "id": "cancelacion_afectacion_vivienda",
        "nombre": "Cancelación de afectación a vivienda familiar",
        "categoria": "familia",
        "subcategoria": "patrimonio_familiar",
        "aliases": ["levantamiento de afectación a vivienda familiar"],
        "keywords": ["cancelación afectación vivienda"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_afectacion_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "cancelacion_afectacion_vivienda",
        "template_key": "cancelacion_afectacion_vivienda",
        "risk_flags": []
    },

    {
        "id": "sustitucion_inmueble_afectado",
        "nombre": "Sustitución de inmueble afectado",
        "categoria": "familia",
        "subcategoria": "patrimonio_familiar",
        "aliases": ["sustitución de inmueble"],
        "keywords": ["sustitución de inmueble afectado"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["escritura_afectacion_anterior", "certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "sustitucion_inmueble_afectado",
        "template_key": "sustitucion_inmueble_afectado",
        "risk_flags": ["afectacion_vivienda", "patrimonio_familia"]
    },

    {
        "id": "aclaracion_afectacion_patrimonio",
        "nombre": "Aclaración de afectación o patrimonio",
        "categoria": "familia",
        "subcategoria": "patrimonio_familiar",
        "aliases": ["aclaración de afectación", "aclaración de patrimonio"],
        "keywords": ["aclaración afectación", "aclaración patrimonio"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "aclaracion_afectacion_patrimonio",
        "template_key": "aclaracion_afectacion_patrimonio",
        "risk_flags": []
    },

    # ---------------------------------------------------------
    # Propiedad horizontal, parcelación y urbanismo
    # ---------------------------------------------------------

    {
        "id": "constitucion_propiedad_horizontal",
        "nombre": "Constitución de propiedad horizontal",
        "categoria": "inmobiliario",
        "subcategoria": "propiedad_horizontal",
        "aliases": ["PH", "reglamento de propiedad horizontal"],
        "keywords": ["propiedad horizontal", "reglamento", "coeficientes", "copropiedad"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "anexos", "firmas"],
        "required_documents": ["planos", "licencia", "reglamento"],
        "sensitive_entities": ["persona", "cc", "matricula", "direccion"],
        "validation_profile": "constitucion_propiedad_horizontal",
        "template_key": "constitucion_propiedad_horizontal",
        "risk_flags": []
    },

    {
        "id": "reforma_reglamento_ph",
        "nombre": "Reforma del reglamento de propiedad horizontal",
        "categoria": "inmobiliario",
        "subcategoria": "propiedad_horizontal",
        "aliases": ["reforma PH"],
        "keywords": ["reforma reglamento propiedad horizontal"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["reglamento_anterior", "acta_asamblea"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "reforma_reglamento_ph",
        "template_key": "reforma_reglamento_ph",
        "risk_flags": []
    },

    {
        "id": "adicion_reglamento_ph",
        "nombre": "Adición al reglamento de propiedad horizontal",
        "categoria": "inmobiliario",
        "subcategoria": "propiedad_horizontal",
        "aliases": ["adición PH"],
        "keywords": ["adición reglamento propiedad horizontal"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["reglamento_anterior", "acta_asamblea"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "adicion_reglamento_ph",
        "template_key": "adicion_reglamento_ph",
        "risk_flags": []
    },

    {
        "id": "aclaracion_reglamento_ph",
        "nombre": "Aclaración del reglamento de propiedad horizontal",
        "categoria": "inmobiliario",
        "subcategoria": "propiedad_horizontal",
        "aliases": ["aclaración PH"],
        "keywords": ["aclaración reglamento propiedad horizontal"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["reglamento_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "aclaracion_reglamento_ph",
        "template_key": "aclaracion_reglamento_ph",
        "risk_flags": []
    },

    {
        "id": "englobe_inmuebles",
        "nombre": "Englobe de inmuebles",
        "categoria": "inmobiliario",
        "subcategoria": "parcelacion",
        "aliases": ["englobe"],
        "keywords": ["englobe", "unión física y jurídica"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["planos", "certificados_libertad_multiples"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "englobe_inmuebles",
        "template_key": "englobe_inmuebles",
        "risk_flags": []
    },

    {
        "id": "desenglobe_inmuebles",
        "nombre": "Desenglobe de inmuebles",
        "categoria": "inmobiliario",
        "subcategoria": "parcelacion",
        "aliases": ["desenglobe"],
        "keywords": ["desenglobe", "segregación física"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["planos", "certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "desenglobe_inmuebles",
        "template_key": "desenglobe_inmuebles",
        "risk_flags": []
    },

    {
        "id": "subdivision_material",
        "nombre": "Loteo / subdivisión material",
        "categoria": "inmobiliario",
        "subcategoria": "parcelacion",
        "aliases": ["subdivisión", "loteo"],
        "keywords": ["subdivisión material", "loteo"],
        "required_sections": ["comparecencia", "objeto", "inmueble", "firmas"],
        "required_documents": ["planos", "licencia", "certificado_libertad"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "subdivision_material",
        "template_key": "subdivision_material",
        "risk_flags": []
    },

    {
        "id": "reloteo",
        "nombre": "Reloteo",
        "categoria": "inmobiliario",
        "subcategoria": "parcelacion",
        "aliases": ["re-loteo"],
        "keywords": ["reloteo"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["planos", "licencia"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "reloteo",
        "template_key": "reloteo",
        "risk_flags": []
    },

    {
        "id": "unificacion_predial",
        "nombre": "Unificación predial",
        "categoria": "inmobiliario",
        "subcategoria": "parcelacion",
        "aliases": ["unificación de predios"],
        "keywords": ["unificación predial"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["planos", "certificados_libertad_multiples"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "unificacion_predial",
        "template_key": "unificacion_predial",
        "risk_flags": []
    },

    # ---------------------------------------------------------
    # Correcciones y saneamiento inmobiliario
    # ---------------------------------------------------------

    {
        "id": "aclaracion_linderos",
        "nombre": "Aclaración de linderos",
        "categoria": "inmobiliario",
        "subcategoria": "correccion_inmobiliaria",
        "aliases": ["corrección de linderos"],
        "keywords": ["linderos", "aclaración de linderos"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["planos", "escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula", "direccion"],
        "validation_profile": "aclaracion_linderos",
        "template_key": "aclaracion_linderos",
        "risk_flags": []
    },

    {
        "id": "rectificacion_area",
        "nombre": "Rectificación de área",
        "categoria": "inmobiliario",
        "subcategoria": "correccion_inmobiliaria",
        "aliases": ["corrección de área"],
        "keywords": ["rectificación de área", "cabida"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["planos", "escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "rectificacion_area",
        "template_key": "rectificacion_area",
        "risk_flags": []
    },

    {
        "id": "correccion_cabida",
        "nombre": "Corrección de cabida",
        "categoria": "inmobiliario",
        "subcategoria": "correccion_inmobiliaria",
        "aliases": ["cabida"],
        "keywords": ["corrección de cabida"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["planos", "escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "correccion_cabida",
        "template_key": "correccion_cabida",
        "risk_flags": []
    },

    {
        "id": "correccion_nomenclatura_predio",
        "nombre": "Corrección de nomenclatura / identificación del predio",
        "categoria": "inmobiliario",
        "subcategoria": "correccion_inmobiliaria",
        "aliases": ["corrección de nomenclatura"],
        "keywords": ["nomenclatura", "identificación del predio"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["soporte_catastral", "escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "direccion", "matricula"],
        "validation_profile": "correccion_nomenclatura_predio",
        "template_key": "correccion_nomenclatura_predio",
        "risk_flags": []
    },

    {
        "id": "correccion_matricula_individualizacion",
        "nombre": "Corrección de matrícula / datos de individualización",
        "categoria": "inmobiliario",
        "subcategoria": "correccion_inmobiliaria",
        "aliases": ["corrección de matrícula"],
        "keywords": ["corrección de matrícula", "individualización"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["certificado_libertad", "escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "correccion_matricula_individualizacion",
        "template_key": "correccion_matricula_individualizacion",
        "risk_flags": []
    },

    {
        "id": "aclaracion_titularidad_porcentajes",
        "nombre": "Aclaración de titularidad o porcentajes",
        "categoria": "inmobiliario",
        "subcategoria": "correccion_inmobiliaria",
        "aliases": ["aclaración de porcentajes"],
        "keywords": ["titularidad", "porcentajes"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "aclaracion_titularidad_porcentajes",
        "template_key": "aclaracion_titularidad_porcentajes",
        "risk_flags": []
    },

    {
        "id": "correccion_escritura_anterior",
        "nombre": "Corrección de errores de escritura anterior",
        "categoria": "correccion",
        "subcategoria": "instrumento_publico",
        "aliases": ["corrección de escritura"],
        "keywords": ["error de escritura anterior", "corrección"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "fecha", "valor"],
        "validation_profile": "correccion_escritura_anterior",
        "template_key": "correccion_escritura_anterior",
        "risk_flags": []
    },

    {
        "id": "escritura_aclaratoria",
        "nombre": "Escritura aclaratoria",
        "categoria": "correccion",
        "subcategoria": "instrumento_publico",
        "aliases": ["aclaratoria"],
        "keywords": ["escritura aclaratoria", "aclara"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "escritura_aclaratoria",
        "template_key": "escritura_aclaratoria",
        "risk_flags": []
    },

    {
        "id": "escritura_correccion",
        "nombre": "Escritura de corrección",
        "categoria": "correccion",
        "subcategoria": "instrumento_publico",
        "aliases": ["corrección"],
        "keywords": ["escritura de corrección"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "escritura_correccion",
        "template_key": "escritura_correccion",
        "risk_flags": []
    },

    {
        "id": "escritura_complementaria",
        "nombre": "Escritura complementaria",
        "categoria": "correccion",
        "subcategoria": "instrumento_publico",
        "aliases": ["complementaria"],
        "keywords": ["escritura complementaria"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "escritura_complementaria",
        "template_key": "escritura_complementaria",
        "risk_flags": []
    },

    # =========================================================
    # 2) ACTOS DE FAMILIA Y ESTADO CIVIL
    # =========================================================

    {
        "id": "capitulaciones_matrimoniales",
        "nombre": "Capitulaciones matrimoniales",
        "categoria": "familia",
        "subcategoria": "regimen_patrimonial",
        "aliases": ["capitulaciones"],
        "keywords": ["capitulaciones matrimoniales"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["registro_civil", "inventario_bienes"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "capitulaciones_matrimoniales",
        "template_key": "capitulaciones_matrimoniales",
        "risk_flags": []
    },

    {
        "id": "modificacion_capitulaciones",
        "nombre": "Modificación de capitulaciones",
        "categoria": "familia",
        "subcategoria": "regimen_patrimonial",
        "aliases": ["reforma de capitulaciones"],
        "keywords": ["modificación capitulaciones"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["escritura_capitulaciones_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "modificacion_capitulaciones",
        "template_key": "modificacion_capitulaciones",
        "risk_flags": []
    },

    {
        "id": "liquidacion_sociedad_conyugal",
        "nombre": "Liquidación de sociedad conyugal por mutuo acuerdo",
        "categoria": "familia",
        "subcategoria": "regimen_patrimonial",
        "aliases": ["liquidación de sociedad conyugal"],
        "keywords": ["liquidación sociedad conyugal", "gananciales"],
        "required_sections": ["comparecencia", "inventario", "adjudicacion", "firmas"],
        "required_documents": ["registro_civil", "inventario_bienes"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "liquidacion_sociedad_conyugal",
        "template_key": "liquidacion_sociedad_conyugal",
        "risk_flags": []
    },

    {
        "id": "union_marital_hecho",
        "nombre": "Declaración de unión marital de hecho",
        "categoria": "familia",
        "subcategoria": "union_marital",
        "aliases": ["unión marital de hecho"],
        "keywords": ["unión marital de hecho", "compañeros permanentes"],
        "required_sections": ["comparecencia", "declaraciones", "firmas"],
        "required_documents": ["identificacion_partes"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "union_marital_hecho",
        "template_key": "union_marital_hecho",
        "risk_flags": []
    },

    {
        "id": "disolucion_union_marital",
        "nombre": "Disolución de unión marital de hecho",
        "categoria": "familia",
        "subcategoria": "union_marital",
        "aliases": ["disolución unión marital"],
        "keywords": ["disolución unión marital de hecho"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["declaracion_union_marital"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "disolucion_union_marital",
        "template_key": "disolucion_union_marital",
        "risk_flags": []
    },

    {
        "id": "liquidacion_sociedad_patrimonial_companeros",
        "nombre": "Liquidación de sociedad patrimonial entre compañeros permanentes",
        "categoria": "familia",
        "subcategoria": "union_marital",
        "aliases": ["liquidación sociedad patrimonial"],
        "keywords": ["sociedad patrimonial", "compañeros permanentes"],
        "required_sections": ["comparecencia", "inventario", "adjudicacion", "firmas"],
        "required_documents": ["declaracion_union_marital", "inventario_bienes"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "liquidacion_sociedad_patrimonial_companeros",
        "template_key": "liquidacion_sociedad_patrimonial_companeros",
        "risk_flags": []
    },

    {
        "id": "divorcio_mutuo_acuerdo",
        "nombre": "Divorcio de matrimonio civil por mutuo acuerdo",
        "categoria": "familia",
        "subcategoria": "divorcio",
        "aliases": ["divorcio notarial"],
        "keywords": ["divorcio", "mutuo acuerdo"],
        "required_sections": ["comparecencia", "acuerdo", "firmas"],
        "required_documents": ["registro_civil_matrimonio", "registro_civil_hijos"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "divorcio_mutuo_acuerdo",
        "template_key": "divorcio_mutuo_acuerdo",
        "risk_flags": ["menores"]
    },

    {
        "id": "cesacion_efectos_civiles",
        "nombre": "Cesación de efectos civiles de matrimonio religioso",
        "categoria": "familia",
        "subcategoria": "divorcio",
        "aliases": ["cesación de efectos civiles"],
        "keywords": ["cesación de efectos civiles"],
        "required_sections": ["comparecencia", "acuerdo", "firmas"],
        "required_documents": ["registro_civil_matrimonio"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "cesacion_efectos_civiles",
        "template_key": "cesacion_efectos_civiles",
        "risk_flags": []
    },

    {
        "id": "separacion_cuerpos",
        "nombre": "Separación de cuerpos por mutuo acuerdo",
        "categoria": "familia",
        "subcategoria": "divorcio",
        "aliases": ["separación de cuerpos"],
        "keywords": ["separación de cuerpos"],
        "required_sections": ["comparecencia", "acuerdo", "firmas"],
        "required_documents": ["registro_civil_matrimonio"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "separacion_cuerpos",
        "template_key": "separacion_cuerpos",
        "risk_flags": []
    },

    {
        "id": "separacion_bienes",
        "nombre": "Separación de bienes por mutuo acuerdo",
        "categoria": "familia",
        "subcategoria": "divorcio",
        "aliases": ["separación de bienes"],
        "keywords": ["separación de bienes"],
        "required_sections": ["comparecencia", "inventario", "firmas"],
        "required_documents": ["registro_civil_matrimonio", "inventario_bienes"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "separacion_bienes",
        "template_key": "separacion_bienes",
        "risk_flags": []
    },

    # =========================================================
    # 3) SUCESIONES, HERENCIAS Y PARTICIONES
    # =========================================================

    {
        "id": "sucesion_notarial",
        "nombre": "Apertura y trámite de sucesión ante notario",
        "categoria": "sucesion",
        "subcategoria": "tramite_sucesoral",
        "aliases": ["sucesión", "trámite sucesoral"],
        "keywords": ["sucesión", "causante", "herederos"],
        "required_sections": ["comparecencia", "antecedentes", "inventario", "adjudicacion", "firmas"],
        "required_documents": [
            "registro_civil_defuncion", "registro_civil_herederos",
            "inventario_bienes", "poder_si_aplica"
        ],
        "sensitive_entities": ["persona", "cc", "fecha", "valor", "matricula"],
        "validation_profile": "sucesion_notarial",
        "template_key": "sucesion_notarial",
        "risk_flags": ["conflicto_herederos", "menores"]
    },

    {
        "id": "liquidacion_herencia",
        "nombre": "Liquidación de herencia",
        "categoria": "sucesion",
        "subcategoria": "tramite_sucesoral",
        "aliases": ["liquidación de herencia"],
        "keywords": ["liquidación de herencia"],
        "required_sections": ["comparecencia", "inventario", "adjudicacion", "firmas"],
        "required_documents": ["inventario_bienes", "soporte_sucesion"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "liquidacion_herencia",
        "template_key": "liquidacion_herencia",
        "risk_flags": []
    },

    {
        "id": "particion_adjudicacion_bienes",
        "nombre": "Partición y adjudicación de bienes",
        "categoria": "sucesion",
        "subcategoria": "tramite_sucesoral",
        "aliases": ["partición", "adjudicación de bienes"],
        "keywords": ["partición", "adjudicación"],
        "required_sections": ["comparecencia", "inventario", "adjudicacion", "firmas"],
        "required_documents": ["inventario_bienes"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "particion_adjudicacion_bienes",
        "template_key": "particion_adjudicacion_bienes",
        "risk_flags": []
    },

    {
        "id": "cesion_derechos_herenciales",
        "nombre": "Cesión de derechos herenciales",
        "categoria": "sucesion",
        "subcategoria": "tramite_sucesoral",
        "aliases": ["cesión herencial"],
        "keywords": ["derechos herenciales", "cede derechos"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["soporte_sucesion"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "cesion_derechos_herenciales",
        "template_key": "cesion_derechos_herenciales",
        "risk_flags": []
    },

    {
        "id": "cesion_gananciales",
        "nombre": "Cesión de gananciales",
        "categoria": "sucesion",
        "subcategoria": "tramite_sucesoral",
        "aliases": ["gananciales"],
        "keywords": ["cesión de gananciales"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["soporte_sucesion"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "cesion_gananciales",
        "template_key": "cesion_gananciales",
        "risk_flags": []
    },

    # =========================================================
    # 4) TESTAMENTOS Y DISPOSICIONES MORTIS CAUSA
    # =========================================================

    {
        "id": "testamento_abierto",
        "nombre": "Testamento abierto",
        "categoria": "testamento",
        "subcategoria": "mortis_causa",
        "aliases": ["otorgamiento de testamento abierto"],
        "keywords": ["testamento abierto", "testador"],
        "required_sections": ["comparecencia", "declaraciones", "disposiciones", "firmas"],
        "required_documents": ["identificacion_testador"],
        "sensitive_entities": ["persona", "cc", "fecha", "valor"],
        "validation_profile": "testamento_abierto",
        "template_key": "testamento_abierto",
        "risk_flags": ["capacidad_testador"]
    },

    {
        "id": "testamento_cerrado",
        "nombre": "Testamento cerrado",
        "categoria": "testamento",
        "subcategoria": "mortis_causa",
        "aliases": ["otorgamiento de testamento cerrado"],
        "keywords": ["testamento cerrado"],
        "required_sections": ["comparecencia", "declaraciones", "firmas"],
        "required_documents": ["identificacion_testador"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "testamento_cerrado",
        "template_key": "testamento_cerrado",
        "risk_flags": ["capacidad_testador"]
    },

    {
        "id": "revocacion_testamento",
        "nombre": "Revocación de testamento",
        "categoria": "testamento",
        "subcategoria": "mortis_causa",
        "aliases": ["revocatoria de testamento"],
        "keywords": ["revocación de testamento"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["testamento_anterior"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "revocacion_testamento",
        "template_key": "revocacion_testamento",
        "risk_flags": []
    },

    # =========================================================
    # 5) SOCIEDADES, EMPRESAS Y ACTOS MERCANTILES
    # =========================================================

    {
        "id": "constitucion_sociedad_anonima",
        "nombre": "Constitución de sociedad anónima (S.A.)",
        "categoria": "societario",
        "subcategoria": "constitucion",
        "aliases": ["constitución S.A."],
        "keywords": ["sociedad anónima", "S.A.", "estatutos"],
        "required_sections": ["comparecencia", "estatutos", "capital", "administracion", "firmas"],
        "required_documents": ["minuta_constitucion", "rut", "identificacion_socios"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "constitucion_sociedad_anonima",
        "template_key": "constitucion_sociedad_anonima",
        "risk_flags": []
    },

    {
        "id": "constitucion_sociedad_limitada",
        "nombre": "Constitución de sociedad limitada (Ltda.)",
        "categoria": "societario",
        "subcategoria": "constitucion",
        "aliases": ["constitución Ltda."],
        "keywords": ["sociedad limitada", "Ltda.", "estatutos"],
        "required_sections": ["comparecencia", "estatutos", "capital", "firmas"],
        "required_documents": ["minuta_constitucion", "rut", "identificacion_socios"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "constitucion_sociedad_limitada",
        "template_key": "constitucion_sociedad_limitada",
        "risk_flags": []
    },

    {
        "id": "reforma_estatutos",
        "nombre": "Reforma de estatutos",
        "categoria": "societario",
        "subcategoria": "reforma",
        "aliases": ["reforma estatutaria"],
        "keywords": ["reforma de estatutos", "modificación estatutaria"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["acta_asamblea", "estatutos_anteriores"],
        "sensitive_entities": ["persona", "cc", "nit"],
        "validation_profile": "reforma_estatutos",
        "template_key": "reforma_estatutos",
        "risk_flags": []
    },

    {
        "id": "cambio_razon_social",
        "nombre": "Cambio de razón social / denominación",
        "categoria": "societario",
        "subcategoria": "reforma",
        "aliases": ["cambio de denominación"],
        "keywords": ["cambio de razón social", "denominación"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["acta_asamblea"],
        "sensitive_entities": ["persona", "cc", "nit"],
        "validation_profile": "cambio_razon_social",
        "template_key": "cambio_razon_social",
        "risk_flags": []
    },

    {
        "id": "aumento_capital",
        "nombre": "Aumento de capital",
        "categoria": "societario",
        "subcategoria": "reforma",
        "aliases": ["capitalización de aumento"],
        "keywords": ["aumento de capital"],
        "required_sections": ["comparecencia", "capital", "firmas"],
        "required_documents": ["acta_asamblea", "soporte_aportes"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "aumento_capital",
        "template_key": "aumento_capital",
        "risk_flags": []
    },

    {
        "id": "disminucion_capital",
        "nombre": "Disminución de capital",
        "categoria": "societario",
        "subcategoria": "reforma",
        "aliases": ["reducción de capital"],
        "keywords": ["disminución de capital"],
        "required_sections": ["comparecencia", "capital", "firmas"],
        "required_documents": ["acta_asamblea"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "disminucion_capital",
        "template_key": "disminucion_capital",
        "risk_flags": []
    },

    {
        "id": "cesion_cuotas_sociales",
        "nombre": "Cesión de cuotas sociales",
        "categoria": "societario",
        "subcategoria": "reforma",
        "aliases": ["venta de cuotas sociales"],
        "keywords": ["cesión de cuotas sociales"],
        "required_sections": ["comparecencia", "objeto", "precio", "firmas"],
        "required_documents": ["acta_socios", "estatutos"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "cesion_cuotas_sociales",
        "template_key": "cesion_cuotas_sociales",
        "risk_flags": []
    },

    {
        "id": "fusion_societaria",
        "nombre": "Fusión",
        "categoria": "societario",
        "subcategoria": "reorganizacion",
        "aliases": ["fusión societaria"],
        "keywords": ["fusión", "sociedad absorbente", "absorbida"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["actas", "balances", "proyecto_fusion"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "fusion_societaria",
        "template_key": "fusion_societaria",
        "risk_flags": []
    },

    {
        "id": "escision_societaria",
        "nombre": "Escisión",
        "categoria": "societario",
        "subcategoria": "reorganizacion",
        "aliases": ["escisión societaria"],
        "keywords": ["escisión"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["actas", "balances", "proyecto_escision"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "escision_societaria",
        "template_key": "escision_societaria",
        "risk_flags": []
    },

    {
        "id": "disolucion_sociedad",
        "nombre": "Disolución anticipada / por causal",
        "categoria": "societario",
        "subcategoria": "disolucion",
        "aliases": ["disolución de sociedad"],
        "keywords": ["disolución", "causal de disolución"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["acta_asamblea"],
        "sensitive_entities": ["persona", "cc", "nit"],
        "validation_profile": "disolucion_sociedad",
        "template_key": "disolucion_sociedad",
        "risk_flags": []
    },

    {
        "id": "liquidacion_privada_sociedad",
        "nombre": "Liquidación privada",
        "categoria": "societario",
        "subcategoria": "liquidacion",
        "aliases": ["liquidación societaria"],
        "keywords": ["liquidación privada"],
        "required_sections": ["comparecencia", "inventario", "adjudicacion", "firmas"],
        "required_documents": ["acta_asamblea", "balance_final"],
        "sensitive_entities": ["persona", "cc", "nit", "valor"],
        "validation_profile": "liquidacion_privada_sociedad",
        "template_key": "liquidacion_privada_sociedad",
        "risk_flags": []
    },

    # =========================================================
    # 6) PODERES Y MANDATOS
    # =========================================================

    {
        "id": "poder_general",
        "nombre": "Poder general",
        "categoria": "mandato",
        "subcategoria": "poderes",
        "aliases": ["mandato general"],
        "keywords": ["poder general", "apoderado"],
        "required_sections": ["comparecencia", "facultades", "firmas"],
        "required_documents": ["identificacion_otorgante"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "poder_general",
        "template_key": "poder_general",
        "risk_flags": []
    },

    {
        "id": "poder_especial",
        "nombre": "Poder especial por escritura",
        "categoria": "mandato",
        "subcategoria": "poderes",
        "aliases": ["poder especial"],
        "keywords": ["poder especial"],
        "required_sections": ["comparecencia", "facultades", "firmas"],
        "required_documents": ["identificacion_otorgante"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "poder_especial",
        "template_key": "poder_especial",
        "risk_flags": []
    },

    {
        "id": "revocatoria_poder",
        "nombre": "Revocatoria de poder",
        "categoria": "mandato",
        "subcategoria": "poderes",
        "aliases": ["revocación de poder"],
        "keywords": ["revocatoria de poder", "revoca poder"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["poder_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "revocatoria_poder",
        "template_key": "revocatoria_poder",
        "risk_flags": []
    },

    # =========================================================
    # 7) DECLARACIONES, MANIFESTACIONES Y PROTOCOLIZACIONES
    # =========================================================

    {
        "id": "declaracion_extrajuicio_protocolizada",
        "nombre": "Declaraciones extrajuicio protocolizadas",
        "categoria": "declaracion",
        "subcategoria": "protocolizacion",
        "aliases": ["declaración extrajuicio"],
        "keywords": ["declaración extrajuicio", "bajo juramento"],
        "required_sections": ["comparecencia", "declaraciones", "firmas"],
        "required_documents": ["identificacion_declarante"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "declaracion_extrajuicio_protocolizada",
        "template_key": "declaracion_extrajuicio_protocolizada",
        "risk_flags": []
    },

    {
        "id": "protocolizacion_documento_privado",
        "nombre": "Protocolización de documentos privados",
        "categoria": "protocolizacion",
        "subcategoria": "documental",
        "aliases": ["protocolización de documento privado"],
        "keywords": ["protocolización", "documento privado"],
        "required_sections": ["comparecencia", "anexos", "firmas"],
        "required_documents": ["documento_privado"],
        "sensitive_entities": ["persona", "cc", "fecha"],
        "validation_profile": "protocolizacion_documento_privado",
        "template_key": "protocolizacion_documento_privado",
        "risk_flags": []
    },

    {
        "id": "protocolizacion_acta_asamblea",
        "nombre": "Protocolización de actas de asamblea o junta",
        "categoria": "protocolizacion",
        "subcategoria": "documental",
        "aliases": ["protocolización de acta"],
        "keywords": ["acta de asamblea", "junta de socios"],
        "required_sections": ["comparecencia", "anexos", "firmas"],
        "required_documents": ["acta_asamblea"],
        "sensitive_entities": ["persona", "cc", "nit"],
        "validation_profile": "protocolizacion_acta_asamblea",
        "template_key": "protocolizacion_acta_asamblea",
        "risk_flags": []
    },

    # =========================================================
    # 8) CORRECCIONES, ACLARACIONES, ADICIONES Y CANCELACIONES
    # =========================================================

    {
        "id": "escritura_adicion",
        "nombre": "Escritura de adición",
        "categoria": "correccion",
        "subcategoria": "instrumento_publico",
        "aliases": ["adición de escritura"],
        "keywords": ["escritura de adición"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "escritura_adicion",
        "template_key": "escritura_adicion",
        "risk_flags": []
    },

    {
        "id": "escritura_subsanacion",
        "nombre": "Escritura de subsanación",
        "categoria": "correccion",
        "subcategoria": "instrumento_publico",
        "aliases": ["subsanación"],
        "keywords": ["subsanación"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["escritura_anterior", "nota_devolutiva_si_aplica"],
        "sensitive_entities": ["persona", "cc"],
        "validation_profile": "escritura_subsanacion",
        "template_key": "escritura_subsanacion",
        "risk_flags": []
    },

    {
        "id": "cancelacion_gravamenes",
        "nombre": "Cancelación de gravámenes",
        "categoria": "correccion",
        "subcategoria": "cancelacion",
        "aliases": ["cancelación de gravamen"],
        "keywords": ["cancelación de gravámenes"],
        "required_sections": ["comparecencia", "objeto", "firmas"],
        "required_documents": ["soporte_cancelacion", "escritura_anterior"],
        "sensitive_entities": ["persona", "cc", "matricula"],
        "validation_profile": "cancelacion_gravamenes",
        "template_key": "cancelacion_gravamenes",
        "risk_flags": []
    },

    # =========================================================
    # 9) ACTOS ESPECIALES
    # =========================================================

    {
        "id": "fideicomiso_civil",
        "nombre": "Constitución de fideicomisos civiles",
        "categoria": "especial",
        "subcategoria": "patrimonial",
        "aliases": ["fideicomiso civil"],
        "keywords": ["fideicomiso civil"],
        "required_sections": ["comparecencia", "objeto", "bienes", "firmas"],
        "required_documents": ["documento_base", "inventario_bienes"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "fideicomiso_civil",
        "template_key": "fideicomiso_civil",
        "risk_flags": []
    },

    {
        "id": "novacion_garantia_real",
        "nombre": "Novaciones con garantía real",
        "categoria": "especial",
        "subcategoria": "garantias",
        "aliases": ["novación con garantía"],
        "keywords": ["novación", "garantía real"],
        "required_sections": ["comparecencia", "objeto", "obligacion_garantizada", "firmas"],
        "required_documents": ["contrato_base", "garantia_anterior"],
        "sensitive_entities": ["persona", "cc", "valor"],
        "validation_profile": "novacion_garantia_real",
        "template_key": "novacion_garantia_real",
        "risk_flags": []
    },

    {
        "id": "cumplimiento_sentencia_conciliacion",
        "nombre": "Escrituras por cumplimiento de sentencia o conciliación",
        "categoria": "especial",
        "subcategoria": "judicial",
        "aliases": ["cumplimiento de sentencia", "cumplimiento de conciliación"],
        "keywords": ["sentencia", "conciliación", "cumplimiento"],
        "required_sections": ["comparecencia", "antecedentes", "objeto", "firmas"],
        "required_documents": ["sentencia", "acta_conciliacion"],
        "sensitive_entities": ["persona", "cc", "fecha", "valor"],
        "validation_profile": "cumplimiento_sentencia_conciliacion",
        "template_key": "cumplimiento_sentencia_conciliacion",
        "risk_flags": []
    },

]

# =========================================================
# ÍNDICES DERIVADOS
# =========================================================

ACTS_BY_ID = {act["id"]: act for act in MASTER_ACTS}

ACTS_BY_CATEGORY = defaultdict(list)
for act in MASTER_ACTS:
    ACTS_BY_CATEGORY[act["categoria"]].append(act)

ALL_ACT_IDS = [act["id"] for act in MASTER_ACTS]
ALL_TEMPLATE_KEYS = [act["template_key"] for act in MASTER_ACTS]
ALL_VALIDATION_PROFILES = [act["validation_profile"] for act in MASTER_ACTS]
