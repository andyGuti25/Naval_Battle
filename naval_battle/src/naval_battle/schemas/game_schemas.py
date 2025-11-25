from pydantic import BaseModel, field_validator
from typing import Dict, Optional, Literal


class CreateGameRequest(BaseModel):
    size: int
    barcos: Dict[str, int]


class FireRequest(BaseModel):
    game_id: int
    jugador: int
    coordenada_id: int


class TipoBarcoSchema(BaseModel):
    name: str
    size: int

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("name no puede estar vacío")
        return v

    @field_validator("size")
    @classmethod
    def size_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("size debe ser > 0")
        return v


class ConfigJuegoSchema(BaseModel):
    jugador1_name: str
    jugador2_name: str
    config_barcos: Dict[str, int]

    @field_validator("jugador1_name", "jugador2_name")
    @classmethod
    def names_not_empty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("el nombre no puede estar vacío")
        return v

    @field_validator("config_barcos")
    @classmethod
    def config_valid(cls, v: Dict[str, int]) -> Dict[str, int]:
        if not v:
            raise ValueError("config_barcos no puede estar vacío")
        for k, val in v.items():
            if not isinstance(k, str) or not k.strip():
                raise ValueError("nombre de barco inválido")
            if not isinstance(val, int) or val <= 0:
                raise ValueError("cantidad de barcos debe ser un entero > 0")
        return v


class DisparoSchema(BaseModel):
    game_id: int
    jugador_id: int
    coordenada_id: int

    @field_validator("game_id")
    @classmethod
    def game_id_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("game_id debe ser > 0")
        return v

    @field_validator("coordenada_id")
    @classmethod
    def coord_id_non_negative(cls, v: int) -> int:
        if v < 0:
            raise ValueError("coordenada_id debe ser >= 0")
        return v

    @field_validator("jugador_id")
    @classmethod
    def jugador_id_valid(cls, v: int) -> int:
        if v not in (1, 2):
            raise ValueError("jugador_id debe ser 1 o 2")
        return v


class ResultadoDisparoResponse(BaseModel):
    result: Literal["hit", "miss"]
    hundido: bool = False
    fin_juego: bool = False
    nuevo_turno: Optional[int] = None

    @field_validator("nuevo_turno")
    @classmethod
    def turno_valid(cls, v: Optional[int]) -> Optional[int]:
        if v is None:
            return v
        if v not in (1, 2):
            raise ValueError("nuevo_turno debe ser 1 o 2")
        return v


class DisparoXYSchema(BaseModel):
    game_id: int
    jugador_id: int
    x: int
    y: int

    @field_validator("game_id")
    @classmethod
    def game_id_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("game_id debe ser > 0")
        return v

    @field_validator("jugador_id")
    @classmethod
    def jugador_in_range(cls, v: int) -> int:
        if v not in (1, 2):
            raise ValueError("jugador_id debe ser 1 o 2")
        return v

    @field_validator("x", "y")
    @classmethod
    def non_negative(cls, v: int) -> int:
        if v < 0:
            raise ValueError("x e y deben ser >= 0")
        return v
