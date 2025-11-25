from dataclasses import dataclass, field
from typing import List, Optional

from .barco_posicionado import BarcoPosicionado


@dataclass
class EnaryNode:
    coordenada_id: int
    tocado: bool = False
    children: List["EnaryNode"] = field(default_factory=list)


class EnaryTree:
    def __init__(self, barco: BarcoPosicionado):
        self.barco = barco
        self.root: Optional[EnaryNode] = None

    def construir_arbol(self, coordenadas: List[int]) -> None:
        if not coordenadas:
            self.root = None
            return
        self.root = EnaryNode(coordenadas[0])
        for coord_id in coordenadas[1:]:
            self.root.children.append(EnaryNode(coord_id))

    def marcar_golpe(self, coordenada_id: int) -> bool:
        if self.root is None:
            return False
        if self.root.coordenada_id == coordenada_id:
            self.root.tocado = True
            return True
        for child in self.root.children:
            if child.coordenada_id == coordenada_id:
                child.tocado = True
                return True
        return False

    def esta_hundido(self) -> bool:
        if self.root is None:
            return False
        if not self.root.tocado:
            return False
        for child in self.root.children:
            if not child.tocado:
                return False
        return True
