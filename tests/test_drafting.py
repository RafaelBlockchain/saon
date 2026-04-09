from pipeline.drafting.engine import DraftingEngine


def test_draft_generation():
    engine = DraftingEngine()

    mock_case = {
        "document_id": "test123",
        "acto": {"principal": "compraventa"},
        "partes": {
            "vendedores": ["<PERSONA_1>"],
            "compradores": ["<PERSONA_2>"]
        },
        "inmueble": {
            "tipo": "apartamento",
            "matricula_tokenizada": "<MATRICULA_1>"
        },
        "negocio": {
            "precio": "<VALOR_1>",
            "forma_pago": "contado"
        }
    }

    draft = engine.generate(mock_case)

    assert "COMPRAVENTA" in draft
