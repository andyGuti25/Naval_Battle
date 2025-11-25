from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import PlainTextResponse
from ..service.battle_service import BattleService
from ..schemas.game_schemas import (
    TipoBarcoSchema,
    ConfigJuegoSchema,
    DisparoXYSchema,
)
from ..model.tipo_barco import TipoBarco

router = APIRouter()
service = BattleService()

@router.post("/admin/tipos-barco")
def configurar_tipos_barco(tipos: list[TipoBarcoSchema]):
    try:
        tipos_model = [TipoBarco(id=i + 1, name=t.name, size=t.size) for i, t in enumerate(tipos)]
        return service.configurar_tipos_barco(tipos_model)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/admin/tablero-size")
def configurar_tablero_size(size: int = Query(...)):
    result = service.set_board_size(size)
    if result.get("status") == "error":
        raise HTTPException(status_code=400, detail=result.get("message", "invalid"))
    return result


@router.post("/juego/start")
def juego_start(cfg: ConfigJuegoSchema):
    try:
        return service.start_game(cfg.jugador1_name, cfg.jugador2_name, cfg.config_barcos)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/juego/disparar-xy")
def juego_disparar_xy(req: DisparoXYSchema):
    res = service.fire_xy(req.game_id, req.jugador_id, req.x, req.y)
    if res.get("status") == "error":
        message = res.get("message", "error")
        if "game not found" in message:
            raise HTTPException(status_code=404, detail=message)
        raise HTTPException(status_code=400, detail=message)
    return res


@router.get("/juego/estado/{game_id}")
def juego_estado(game_id: int):
    res = service.get_game_state(game_id)
    if res.get("status") == "error":
        message = res.get("message", "error")
        if "game not found" in message:
            raise HTTPException(status_code=404, detail=message)
        raise HTTPException(status_code=400, detail=message)
    return res


@router.get("/juego/board/{game_id}")
def juego_board(game_id: int, viewer_id: int = Query(...)):
    res = service.render_board_ascii(game_id, viewer_id)
    if isinstance(res, dict) and res.get("status") == "error":
        message = res.get("message", "error")
        if "game not found" in message:
            raise HTTPException(status_code=404, detail=message)
        raise HTTPException(status_code=400, detail=message)
    return PlainTextResponse(res)
