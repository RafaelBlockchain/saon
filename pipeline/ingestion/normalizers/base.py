from abc import ABC, abstractmethod
from pathlib import Path

from ..schemas import NormalizedDocument


class BaseNormalizer(ABC):
    @abstractmethod
    def normalize(
        self,
        file_path: Path,
        document_id: str,
        dirs: dict,
    ) -> NormalizedDocument:
        raise NotImplementedError