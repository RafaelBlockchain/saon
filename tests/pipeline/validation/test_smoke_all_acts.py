import pytest

from pipeline.validation.validators.acts import (
    CompraventaValidator,
    HipotecaValidator,
    SucesionValidator,
    DonacionValidator,
    PermutaValidator,
    DacionEnPagoValidator,
    CesionDerechosValidator,
    CesionCuotasValidator,
    UsufructoValidator,
    NudaPropiedadValidator,
    ServidumbreValidator,
    PatrimonioFamiliaValidator,
    AfectacionViviendaValidator,
    LeasingInmobiliarioValidator,
    CancelacionHipotecaValidator,
    AclaracionCorreccionValidator,
    SubdivisionValidator,
    EnglobeValidator,
    ReglamentoPropiedadHorizontalValidator,
    ConstitucionSociedadValidator,
    ReformaEstatutosValidator,
    PoderValidator,
    CapitulacionesValidator,
    LiquidacionSociedadConyugalValidator,
    LiquidacionSociedadPatrimonialValidator,
    FiduciaValidator,
    OpcionCompraValidator,
    PromesaCompraventaValidator,
    TestamentoValidator,
)


ALL_VALIDATORS = [
    CompraventaValidator,
    HipotecaValidator,
    SucesionValidator,
    DonacionValidator,
    PermutaValidator,
    DacionEnPagoValidator,
    CesionDerechosValidator,
    CesionCuotasValidator,
    UsufructoValidator,
    NudaPropiedadValidator,
    ServidumbreValidator,
    PatrimonioFamiliaValidator,
    AfectacionViviendaValidator,
    LeasingInmobiliarioValidator,
    CancelacionHipotecaValidator,
    AclaracionCorreccionValidator,
    SubdivisionValidator,
    EnglobeValidator,
    ReglamentoPropiedadHorizontalValidator,
    ConstitucionSociedadValidator,
    ReformaEstatutosValidator,
    PoderValidator,
    CapitulacionesValidator,
    LiquidacionSociedadConyugalValidator,
    LiquidacionSociedadPatrimonialValidator,
    FiduciaValidator,
    OpcionCompraValidator,
    PromesaCompraventaValidator,
    TestamentoValidator,
]


@pytest.mark.parametrize("validator_cls", ALL_VALIDATORS)
def test_all_act_validators_return_a_list(validator_cls, base_case):
    validator = validator_cls()
    issues = validator.validate(base_case)

    assert isinstance(issues, list)