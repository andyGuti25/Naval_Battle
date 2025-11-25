from dataclasses import dataclass


@dataclass
class TipoBarco:
    id: int
    name: str
    size: int

    def validar_tamano(self, size_tablero: int) -> bool:
        """
        Devuelve True si el tamaño del barco no supera el 70% de las casillas del tablero.
        size_tablero representa el número total de casillas (e.g., 10x10 => 100).
        """
        max_permitido = int(size_tablero * 0.7)
        return self.size <= max_permitido
