from dataclasses import dataclass, field
from typing import List, Set

from .tipo_barco import TipoBarco


@dataclass
class BarcoPosicionado:
    id: int
    tipo_barco: TipoBarco
    coordenadas: List[int]
    hundido: bool = False
    _coordenadas_tocadas: Set[int] = field(default_factory=set, init=False, repr=False)

    def marcar_golpe(self, coordenada_id: int) -> None:
        if coordenada_id in self.coordenadas:
            self._coordenadas_tocadas.add(coordenada_id)
            if len(self._coordenadas_tocadas) >= len(self.coordenadas):
                self.hundido = True

    def esta_hundido(self) -> bool:
        return len(self._coordenadas_tocadas) >= len(self.coordenadas)
