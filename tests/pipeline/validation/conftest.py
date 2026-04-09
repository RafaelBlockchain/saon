import copy
import pytest


@pytest.fixture
def base_case():
    return {
        "document_id": "DOC-001",
        "case_id": "CASE-001",
        "acto": {
            "principal": "compraventa"
        },
        "partes": {
            "vendedores": [{"nombre": "Juan Pérez"}],
            "compradores": [{"nombre": "Ana Gómez"}],
            "otros": []
        },
        "inmueble": {
            "tipo": "apartamento",
            "matricula_tokenizada": "50N-123456",
            "direccion": "Calle 123 #45-67",
            "area": 85
        },
        "negocio": {
            "precio": 350000000,
            "forma_pago": "contado"
        },
        "estructura_juridica": {
            "comparecencia": "personal",
            "objeto": "Transferencia de dominio",
            "precio": "350000000",
            "forma_pago": "contado",
            "firmas": ["firma1"],
            "antecedentes": "Antecedentes válidos"
        },
        "restricciones": {
            "hipoteca": False,
            "patrimonio_familia": False,
            "afectacion_vivienda": False,
            "embargos": False
        }
    }


@pytest.fixture
def incomplete_case():
    return {
        "document_id": "DOC-002",
        "case_id": "CASE-002",
        "acto": {
            "principal": "compraventa"
        },
        "partes": {
            "vendedores": [],
            "compradores": [],
            "otros": []
        },
        "inmueble": {
            "tipo": "",
            "matricula_tokenizada": None
        },
        "negocio": {
            "precio": None,
            "forma_pago": "por_definir"
        },
        "estructura_juridica": {
            "comparecencia": "",
            "objeto": "",
            "precio": "",
            "forma_pago": "",
            "firmas": []
        },
        "restricciones": {
            "hipoteca": False,
            "patrimonio_familia": False,
            "afectacion_vivienda": False,
            "embargos": False
        }
    }


@pytest.fixture
def high_risk_case(base_case):
    case = copy.deepcopy(base_case)
    case["restricciones"] = {
        "hipoteca": True,
        "patrimonio_familia": True,
        "afectacion_vivienda": False,
        "embargos": True
    }
    return case


@pytest.fixture
def donacion_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "donacion"
    case["negocio"] = {"precio": 0}
    return case


@pytest.fixture
def permuta_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "permuta"
    case["negocio"] = {"compensacion": "50000000"}
    return case


@pytest.fixture
def dacion_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "dacion_en_pago"
    case["negocio"] = {"obligacion_previa": "Crédito hipotecario No. 123"}
    return case


@pytest.fixture
def cesion_derechos_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "cesion_derechos"
    case["negocio"] = {
        "derecho_cedido": "Derechos herenciales",
        "titulo_origen": "Sucesión intestada"
    }
    return case


@pytest.fixture
def usufructo_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "usufructo"
    case["negocio"] = {"duracion_usufructo": "Vitalicio"}
    return case


@pytest.fixture
def patrimonio_familia_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "patrimonio_familia"
    case["partes"]["otros"] = [{"nombre": "Hijo beneficiario"}]
    return case


@pytest.fixture
def afectacion_vivienda_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "afectacion_vivienda"
    case["partes"]["otros"] = [{"nombre": "Cónyuge"}]
    return case


@pytest.fixture
def cancelacion_hipoteca_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "cancelacion_hipoteca"
    case["negocio"] = {
        "hipoteca_origen": "Escritura 1234",
        "paz_y_salvo": True
    }
    return case


@pytest.fixture
def subdivision_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "subdivision"
    case["inmueble"]["predios_resultantes"] = [
        {"matricula": "50N-111"},
        {"matricula": "50N-222"}
    ]
    return case


@pytest.fixture
def englobe_case(base_case):
    case = copy.deepcopy(base_case)
    case["acto"]["principal"] = "englobe"
    case["inmueble"] = {
        "predios_origen": [
            {"matricula": "50N-111"},
            {"matricula": "50N-222"}
        ],
        "predio_resultante": {"matricula": "50N-999"},
        "area_resultante": 170
    }
    return case