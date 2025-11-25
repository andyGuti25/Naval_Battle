from dataclasses import dataclass, field
from typing import List, Optional

from .abb import ABB
from .barco_posicionado import BarcoPosicionado


@dataclass
class Jugador:
    id: int
    name: str
    tablero: Optional[ABB] = None
    barcos: List[BarcoPosicionado] = field(default_factory=list)
    disparos_realizados: List[int] = field(default_factory=list)

    def agregar_barco(self, barco: BarcoPosicionado) -> None:
        self.barcos.append(barco)

    def ya_disparo_aqui(self, coordenada_id: int) -> bool:
        return coordenada_id in self.disparos_realizados

    def todas_naves_hundidas(self) -> bool:
        return all(barco.esta_hundido() for barco in self.barcos)
