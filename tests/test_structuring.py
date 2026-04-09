from pipeline.structuring.engine import StructuringEngine


def test_build_case():
    engine = StructuringEngine()

    input_data = {
        "acto_principal": "compraventa",
        "subtipo": "urbano_ph_contado",
        "categoria": "inmobiliario",
        "partes": {
            "vendedores": ["<PERSONA_1>"],
            "compradores": ["<PERSONA_2>"]
        },
        "precio": True,
        "forma_pago": True,
        "firmas": True
    }

    case = engine.build_case(input_data)

    assert case["acto"]["principal"] == "compraventa"
    assert case["estructura_juridica"]["precio"] is True
