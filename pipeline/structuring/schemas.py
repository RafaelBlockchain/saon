from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Optional
raw_segments: Dict[str, str] = field(default_factory=dict)

@dataclass
class Party:
    name: str
    id_number: Optional[str] = None
    role: Optional[str] = None


@dataclass
class PropertyInfo:
    matricula: Optional[str] = None
    direccion: Optional[str] = None
    area: Optional[str] = None
    linderos: Optional[str] = None


@dataclass
class NotaryInfo:
    notaria: Optional[str] = None
    ciudad: Optional[str] = None
    escritura_numero: Optional[str] = None


@dataclass
class FinancialInfo:
    valor: Optional[str] = None
    moneda: Optional[str] = "COP"


@dataclass
class DatesInfo:
    fecha_documento: Optional[str] = None

@dataclass
class StructuredDocument:
    document_id: str
    acto: Optional[str]
    parties: List[Party] = field(default_factory=list)
    property: PropertyInfo = field(default_factory=PropertyInfo)
    notary: NotaryInfo = field(default_factory=NotaryInfo)
    financials: FinancialInfo = field(default_factory=FinancialInfo)
    dates: DatesInfo = field(default_factory=DatesInfo)
    raw_segments: Dict[str, str] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self):
        return asdict(self)
