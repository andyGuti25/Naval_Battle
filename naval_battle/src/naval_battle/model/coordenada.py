from dataclasses import dataclass
import secrets

_used_ids: set[int] = set()


def generar_id_aleatorio() -> int:
    while True:
        nuevo_id = secrets.randbits(63)
        if nuevo_id not in _used_ids:
            _used_ids.add(nuevo_id)
            return nuevo_id


@dataclass
class Coordenada:
    id: int
    x: int
    y: int
    ocupado: bool = False
    tocado: bool = False

    def __repr__(self) -> str:
        return (
            f"Coordenada(id={self.id}, x={self.x}, y={self.y}, "
            f"ocupado={self.ocupado}, tocado={self.tocado})"
        )
