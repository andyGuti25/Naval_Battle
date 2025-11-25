from typing import Optional, List
from dataclasses import dataclass
from .coordenada import Coordenada, generar_id_aleatorio


@dataclass
class ABBNode:
    coordenada: Coordenada
    left: Optional["ABBNode"] = None
    right: Optional["ABBNode"] = None


class ABB:
    def __init__(self):
        self.root: Optional[ABBNode] = None

    def insert(self, coordenada: Coordenada) -> None:
        def _insert(node: Optional[ABBNode], coord: Coordenada) -> ABBNode:
            if node is None:
                return ABBNode(coord)
            if coord.id < node.coordenada.id:
                node.left = _insert(node.left, coord)
            elif coord.id > node.coordenada.id:
                node.right = _insert(node.right, coord)
            return node

        self.root = _insert(self.root, coordenada)

    def search(self, id: int) -> Optional[Coordenada]:
        def _search(node: Optional[ABBNode], key: int) -> Optional[Coordenada]:
            if node is None:
                return None
            if key == node.coordenada.id:
                return node.coordenada
            if key < node.coordenada.id:
                return _search(node.left, key)
            else:
                return _search(node.right, key)

        return _search(self.root, id)

    def inorder_traversal(self) -> List[Coordenada]:
        result: List[Coordenada] = []

        def _inorder(node: Optional[ABBNode]) -> None:
            if node is None:
                return
            _inorder(node.left)
            result.append(node.coordenada)
            _inorder(node.right)

        _inorder(self.root)
        return result

    @classmethod
    def generar_tablero(cls, size: int) -> "ABB":
        tree = cls()
        for y in range(size):
            for x in range(size):
                coord = Coordenada(id=generar_id_aleatorio(), x=x, y=y)
                tree.insert(coord)
        return tree

    def find_by_xy(self, x: int, y: int) -> Optional[Coordenada]:
        def _find(node: Optional[ABBNode]) -> Optional[Coordenada]:
            if node is None:
                return None
            c = node.coordenada
            if c.x == x and c.y == y:
                return c
            left = _find(node.left)
            if left is not None:
                return left
            return _find(node.right)

        return _find(self.root)
