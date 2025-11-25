from ..model.abb import ABB
from ..model.enary_tree import EnaryTree
from ..model.tipo_barco import TipoBarco
from ..model.jugador import Jugador
from ..model.barco_posicionado import BarcoPosicionado
from typing import List
import random


class BattleService:
    def __init__(self):
        self.games = {}
        self.tipos_barco_disponibles: List[TipoBarco] = []
        self.size_tablero: int = 10
        self.game_id_counter: int = 0

    def configurar_tipos_barco(self, tipos: List[TipoBarco]) -> dict:
        total = self.size_tablero * self.size_tablero
        validos = [t for t in tipos if t.validar_tamano(total)]
        self.tipos_barco_disponibles = validos
        return {"status": "ok", "tipos_validos": len(validos)}

    def set_board_size(self, size: int) -> dict:
        if size < 5 or size > 20:
            return {"status": "error", "message": "size must be between 5 and 20"}
        self.size_tablero = size
        return {"status": "ok", "size": size}

    def start_game(self, jugador1_name: str, jugador2_name: str, config_barcos: dict) -> dict:
        j1 = Jugador(id=1, name=jugador1_name)
        j2 = Jugador(id=2, name=jugador2_name)
        j1.tablero = ABB.generar_tablero(self.size_tablero)
        j2.tablero = ABB.generar_tablero(self.size_tablero)
        self.posicionar_barcos_aleatorios(j1, config_barcos)
        self.posicionar_barcos_aleatorios(j2, config_barcos)
        self.game_id_counter += 1
        game_id = self.game_id_counter
        turno = random.choice([1, 2])
        self.games[game_id] = {"jugador1": j1, "jugador2": j2, "turno": turno, "estado": "en_curso"}
        return {"game_id": game_id, "jugador1_id": j1.id, "jugador2_id": j2.id, "turno": turno}

    def fire(self, game_id: int, jugador_id: int, coordenada_id: int) -> dict:
        game = self.games.get(game_id)
        if not game:
            return {"status": "error", "message": "game not found"}
        if game.get("turno") != jugador_id:
            return {"status": "error", "message": "no es tu turno", "turno": game.get("turno")}
        atacante = game["jugador1"] if jugador_id == 1 else game["jugador2"]
        oponente = game["jugador2"] if jugador_id == 1 else game["jugador1"]
        if atacante.ya_disparo_aqui(coordenada_id):
            return {"status": "error", "message": "disparo repetido"}
        coord = oponente.tablero.search(coordenada_id) if oponente.tablero else None
        if coord is None:
            return {"status": "error", "message": "coordenada invalida"}
        coord.tocado = True
        atacante.disparos_realizados.append(coordenada_id)
        if coord.ocupado:
            barco = None
            for b in oponente.barcos:
                if coordenada_id in b.coordenadas:
                    barco = b
                    break
            hundido = False
            if barco is not None:
                tree = getattr(barco, "_tree", None)
                if tree is not None:
                    tree.marcar_golpe(coordenada_id)
                barco.marcar_golpe(coordenada_id)
                hundido = barco.esta_hundido()
            fin = oponente.todas_naves_hundidas()
            if fin:
                game["estado"] = "finalizado"
            return {"result": "hit", "hundido": hundido, "fin_juego": fin}
        else:
            nuevo_turno = 2 if jugador_id == 1 else 1
            game["turno"] = nuevo_turno
            return {"result": "miss", "nuevo_turno": nuevo_turno}

    def fire_xy(self, game_id: int, jugador_id: int, x: int, y: int) -> dict:
        game = self.games.get(game_id)
        if not game:
            return {"status": "error", "message": "game not found"}
        if game.get("turno") != jugador_id:
            return {"status": "error", "message": "no es tu turno", "turno": game.get("turno")}
        oponente = game["jugador2"] if jugador_id == 1 else game["jugador1"]
        if not oponente.tablero:
            return {"status": "error", "message": "tablero no disponible"}
        coord = oponente.tablero.find_by_xy(x, y)
        if coord is None:
            return {"status": "error", "message": "coordenada invalida"}
        return self.fire(game_id, jugador_id, coord.id)
    def get_game_state(self, game_id: int) -> dict:
        game = self.games.get(game_id)
        if not game:
            return {"status": "error", "message": "game not found"}
        j1 = game["jugador1"]
        j2 = game["jugador2"]
        estado = game.get("estado", "en_curso")
        turno = game.get("turno")
        def resumen(j):
            restantes = sum(1 for b in j.barcos if not b.esta_hundido())
            return {"id": j.id, "name": j.name, "barcos_restantes": restantes, "disparos_realizados": len(j.disparos_realizados)}
        resp = {"game_id": game_id, "estado": estado, "turno": turno, "jugador1": resumen(j1), "jugador2": resumen(j2)}
        if estado == "finalizado":
            ganador = None
            if j2.todas_naves_hundidas() and not j1.todas_naves_hundidas():
                ganador = 1
            elif j1.todas_naves_hundidas() and not j2.todas_naves_hundidas():
                ganador = 2
            resp["ganador"] = ganador
        return resp

    def _get_tipo_por_nombre(self, nombre: str) -> TipoBarco:
        for t in self.tipos_barco_disponibles:
            if t.name.lower() == nombre.lower():
                return t
        raise ValueError(f"Tipo de barco no disponible: {nombre}")

    def posicionar_barcos_aleatorios(self, jugador: Jugador, config_barcos: dict) -> None:
        if jugador.tablero is None:
            raise ValueError("Jugador sin tablero")
        size = self.size_tablero
        coords = jugador.tablero.inorder_traversal()
        mapa = {(c.x, c.y): c for c in coords}
        for nombre, cantidad in config_barcos.items():
            tipo = self._get_tipo_por_nombre(nombre)
            if tipo.size > size:
                raise Exception("No cabe barco")
            for _ in range(cantidad):
                colocado = False
                for _intento in range(100):
                    orient = random.choice(["H", "V"])
                    if orient == "H":
                        x0 = random.randint(0, size - tipo.size)
                        y0 = random.randint(0, size - 1)
                        celdas = [(x0 + i, y0) for i in range(tipo.size)]
                    else:
                        x0 = random.randint(0, size - 1)
                        y0 = random.randint(0, size - tipo.size)
                        celdas = [(x0, y0 + i) for i in range(tipo.size)]
                    objetos = []
                    valido = True
                    for xy in celdas:
                        coord = mapa.get(xy)
                        if coord is None or coord.ocupado:
                            valido = False
                            break
                        objetos.append(coord)
                    if not valido:
                        continue
                    ids = [c.id for c in objetos]
                    barco = BarcoPosicionado(id=len(jugador.barcos) + 1, tipo_barco=tipo, coordenadas=ids)
                    for c in objetos:
                        c.ocupado = True
                    arbol = EnaryTree(barco)
                    arbol.construir_arbol(ids)
                    setattr(barco, "_tree", arbol)
                    jugador.agregar_barco(barco)
                    colocado = True
                    break
                if not colocado:
                    raise Exception("No cabe barco")

    def render_board_ascii(self, game_id: int, viewer_id: int) -> object:
        game = self.games.get(game_id)
        if not game:
            return {"status": "error", "message": "game not found"}
        if viewer_id not in (1, 2):
            return {"status": "error", "message": "viewer_id inválido"}
        viewer = game["jugador1"] if viewer_id == 1 else game["jugador2"]
        opponent = game["jugador2"] if viewer_id == 1 else game["jugador1"]
        if not opponent.tablero:
            return {"status": "error", "message": "tablero no disponible"}
        size = self.size_tablero
        coords = opponent.tablero.inorder_traversal()
        by_xy = {(c.x, c.y): c for c in coords}
        shots = set(viewer.disparos_realizados)

        lines = []
        header = "   " + " ".join(str(x) for x in range(size))
        lines.append(header)
        for y in range(size):
            row = [str(y).rjust(2)]
            for x in range(size):
                c = by_xy.get((x, y))
                if c is None:
                    ch = "?"
                else:
                    if c.id in shots:
                        ch = "X" if c.ocupado else "-"
                    else:
                        ch = "□"
                row.append(ch)
            lines.append(" ".join(row))
        return "\n".join(lines)
