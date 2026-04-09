"""
SAON - Master Section Registry
--------------------------------
Registro central de secciones notariales y jurídicas
utilizado por:
- segmentation
- OCR boosting
- structuring
- validation
- drafting
"""

# =========================================================
# 1) PATRONES MAESTROS DE SECCIONES
# =========================================================

SECTION_PATTERNS = {
    # -----------------------------------------------------
    # Secciones nucleares generales
    # -----------------------------------------------------
    "comparecencia": [
        r"\bcomparecen\b",
        r"\bcompareció\b",
        r"\bcomparecencia\b",
        r"\bse hicieron presentes\b",
        r"\bidentificados como aparece(n)? al pie\b",
        r"\bmayores de edad\b",
        r"\bvecinos de\b",
        r"\bdomiciliados en\b",
        r"\bactuando en nombre propio\b",
        r"\bobrando en nombre propio\b",
        r"\bactuando en calidad de\b",
        r"\bintervienen\b",
        r"\botorgan\b"
    ],

    "antecedentes": [
        r"\bantecedentes\b",
        r"\bt[ií]tulo antecedente\b",
        r"\bseg[uú]n escritura\b",
        r"\badquiri[oó]\b",
        r"\bpor compra hecha a\b",
        r"\bpor adjudicaci[oó]n\b",
        r"\bpor sucesi[oó]n\b",
        r"\bpor donaci[oó]n\b",
        r"\bseg[uú]n consta\b",
        r"\bde conformidad con la escritura\b",
        r"\ben virtud de\b",
        r"\bseg[uú]n el instrumento\b",
        r"\bacto anterior\b"
    ],

    "objeto": [
        r"\bobjeto\b",
        r"\bvende\b",
        r"\btransfiere\b",
        r"\bda en venta\b",
        r"\bcompraventa\b",
        r"\bpermuta\b",
        r"\bdona\b",
        r"\bcede\b",
        r"\bconstituye\b",
        r"\bmodifica\b",
        r"\bliquida\b",
        r"\bdeclara\b",
        r"\brevoca\b",
        r"\bdisuelve\b",
        r"\badjudica\b",
        r"\bformaliza\b",
        r"\bprotocoliza\b",
        r"\botorga\b"
    ],

    "declaraciones": [
        r"\bdeclara\b",
        r"\bdeclaran\b",
        r"\bmanifiesta\b",
        r"\bmanifiestan\b",
        r"\bexpresa\b",
        r"\bexpresan\b",
        r"\bbajo la gravedad del juramento\b",
        r"\bbajo juramento\b",
        r"\bhacen constar\b",
        r"\bdejan constancia\b"
    ],

    "manifestaciones": [
        r"\bmanifiesta\b",
        r"\bmanifiestan\b",
        r"\bse deja constancia\b",
        r"\bconsta que\b",
        r"\bdeclaran expresamente\b"
    ],

    "aceptacion": [
        r"\bacepta\b",
        r"\baceptan\b",
        r"\baceptaci[oó]n\b",
        r"\brecibe a satisfacci[oó]n\b",
        r"\bdeclara aceptar\b",
        r"\bacepta en todas sus partes\b",
        r"\baceptan el presente acto\b"
    ],

    "firmas": [
        r"\bfirman\b",
        r"\bfirma\b",
        r"\ble[ií]da la presente\b",
        r"\ble[ií]do este instrumento\b",
        r"\bse firma\b",
        r"\ben constancia firman\b",
        r"\bnotario\b",
        r"\bnotaria\b",
        r"\bdoy fe\b",
        r"\bautorizo\b"
    ],

    "anexos": [
        r"\banexos\b",
        r"\bse protocolizan\b",
        r"\bdocumentos adjuntos\b",
        r"\bse incorporan\b",
        r"\bse agregan\b",
        r"\bse acompa[ñn]an\b",
        r"\bquedan protocolizados\b",
        r"\bse protocoliza\b"
    ],

    # -----------------------------------------------------
    # Inmobiliario
    # -----------------------------------------------------
    "inmueble": [
        r"\binmueble\b",
        r"\bapartamento\b",
        r"\bcasa\b",
        r"\blote\b",
        r"\bfinca\b",
        r"\bpredio\b",
        r"\bmatr[ií]cula inmobiliaria\b",
        r"\bc[eé]dula catastral\b",
        r"\bdirecci[oó]n del inmueble\b",
        r"\bidentificado con la matr[ií]cula\b",
        r"\bubicado en\b",
        r"\bpropiedad horizontal\b"
    ],

    "linderos": [
        r"\blinderos\b",
        r"\blinda con\b",
        r"\bpor el norte\b",
        r"\bpor el sur\b",
        r"\bpor el oriente\b",
        r"\bpor el occidente\b",
        r"\bcolinda\b",
        r"\bseg[uú]n plano\b"
    ],

    "area": [
        r"\b[aá]rea\b",
        r"\bcabida\b",
        r"\bmetros cuadrados\b",
        r"\bm2\b",
        r"\bhect[aá]reas\b",
        r"\bextensi[oó]n superficial\b"
    ],

    "precio": [
        r"\bprecio\b",
        r"\bvalor de\b",
        r"\bpor la suma de\b",
        r"\bmonto de\b",
        r"\bprecio de venta\b",
        r"\bcuant[ií]a\b",
        r"\bvalor total\b"
    ],

    "forma_pago": [
        r"\bforma de pago\b",
        r"\bpagadero\b",
        r"\bcontado\b",
        r"\bcr[eé]dito\b",
        r"\btransferencia\b",
        r"\bcheque\b",
        r"\bconsignaci[oó]n\b",
        r"\bcuotas\b",
        r"\bfinanciaci[oó]n\b",
        r"\bmediante desembolso\b"
    ],

    "tradicion": [
        r"\btradici[oó]n\b",
        r"\blibre de grav[aá]menes\b",
        r"\bposesi[oó]n\b",
        r"\bdominio y posesi[oó]n\b",
        r"\bse hace tradici[oó]n\b",
        r"\bentrega real y material\b",
        r"\bse transfiere la propiedad\b"
    ],

    "saneamiento": [
        r"\bsaneamiento\b",
        r"\bevici[oó]n\b",
        r"\bvicios redhibitorios\b",
        r"\bresponde por saneamiento\b",
        r"\bgarantiza la posesi[oó]n pac[ií]fica\b"
    ],

    "gastos": [
        r"\bgastos\b",
        r"\bimpuestos\b",
        r"\bderechos notariales\b",
        r"\bretenci[oó]n\b",
        r"\bregistro\b",
        r"\bbeneficencia\b",
        r"\btesorer[ií]a\b",
        r"\bimpuesto de registro\b",
        r"\bgastos de escrituraci[oó]n\b"
    ],

    "obligacion_garantizada": [
        r"\bobligaci[oó]n garantizada\b",
        r"\bgarantiza\b",
        r"\bcr[eé]dito\b",
        r"\bmutuo\b",
        r"\bpagar[eé]\b",
        r"\bdeuda\b",
        r"\bcapital adeudado\b"
    ],

    # -----------------------------------------------------
    # Familia
    # -----------------------------------------------------
    "acuerdo": [
        r"\bacuerdo\b",
        r"\bmutuo acuerdo\b",
        r"\bconvienen\b",
        r"\bpactan\b",
        r"\bhan decidido\b",
        r"\bde com[uú]n acuerdo\b"
    ],

    "alimentos": [
        r"\balimentos\b",
        r"\bcuota alimentaria\b",
        r"\bsostenimiento\b",
        r"\bmanutenci[oó]n\b"
    ],

    "custodia": [
        r"\bcustodia\b",
        r"\bcuidado personal\b",
        r"\btenencia\b",
        r"\bpatria potestad\b"
    ],

    "visitas": [
        r"\br[eé]gimen de visitas\b",
        r"\bvisitas\b",
        r"\bcompartir[aá] tiempo con\b"
    ],
}