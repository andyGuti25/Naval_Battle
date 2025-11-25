---
description: 
auto_execution_mode: 1
---

WORKFLOW — BATTLESHIP API
description: Scaffold completo para la API de Batalla Naval usando FastAPI + estructuras ABB y Enarias.
auto_execution_mode: 1

1) Solicitar nombre del proyecto
printf "Enter API name (snake_case, start with letter): "
read API_NAME

if [[ ! "$API_NAME" =~ ^[a-z][a-z0-9_]*$ ]]; then
  echo "Invalid name. Must be snake_case starting with letter."
  exit 1
fi

printf "API_NAME=%s\n" "$API_NAME" > .naval_api.env

2) Crear estructura base del proyecto

La estructura quedará así:

${API_NAME}/
  src/
    ${API_NAME}/
      api/
      config/
      controller/
      model/
      schemas/
      service/
      main.py
  tests/
  README.md
  requirements.txt
  pyproject.toml

Crear carpetas:
source .naval_api.env

mkdir -p "${API_NAME}/src/${API_NAME}/api/v1/endpoints"
mkdir -p "${API_NAME}/src/${API_NAME}/config"
mkdir -p "${API_NAME}/src/${API_NAME}/controller"
mkdir -p "${API_NAME}/src/${API_NAME}/model"
mkdir -p "${API_NAME}/src/${API_NAME}/schemas"
mkdir -p "${API_NAME}/src/${API_NAME}/service"
mkdir -p "${API_NAME}/tests"

3) Crear archivos init.py
touch "${API_NAME}/src/${API_NAME}/__init__.py"
touch "${API_NAME}/src/${API_NAME}/api/__init__.py"
touch "${API_NAME}/src/${API_NAME}/api/v1/__init__.py"
touch "${API_NAME}/src/${API_NAME}/api/v1/endpoints/__init__.py"
touch "${API_NAME}/src/${API_NAME}/controller/__init__.py"
touch "${API_NAME}/src/${API_NAME}/model/__init__.py"
touch "${API_NAME}/src/${API_NAME}/schemas/__init__.py"
touch "${API_NAME}/src/${API_NAME}/service/__init__.py"
touch "${API_NAME}/src/${API_NAME}/config/__init__.py"
touch "${API_NAME}/tests/__init__.py"

4) Crear main.py con routers
cat > "${API_NAME}/src/${API_NAME}/main.py" << 'EOF'
from fastapi import FastAPI
from .controller.battle_controller import router as battle_router

app = FastAPI(
    title="Naval Battle API",
    description="Juego de Batalla Naval usando ABB y Árbol Enario",
    version="1.0.0",
)

app.include_router(battle_router, prefix="/battle", tags=["battle"])
EOF

5) Crear controlador principal

Los endpoints van SÍ O SÍ dentro de controller/ como pediste.

cat > "${API_NAME}/src/${API_NAME}/controller/battle_controller.py" << 'EOF'
from fastapi import APIRouter
from ..service.battle_service import BattleService
from ..schemas.game_schemas import (
    CreateGameRequest,
    FireRequest
)

router = APIRouter()
service = BattleService()

@router.post("/start")
def start_game(data: CreateGameRequest):
    return service.start_game(data)

@router.post("/fire")
def fire(data: FireRequest):
    return service.fire(data)

@router.get("/state/{game_id}")
def get_state(game_id: int):
    return service.get_state(game_id)
EOF

6) Crear Schemas según el documento (Pydantic)
cat > "${API_NAME}/src/${API_NAME}/schemas/game_schemas.py" << 'EOF'
from pydantic import BaseModel
from typing import List

class CreateGameRequest(BaseModel):
    size: int
    barcos: dict  # { "portaavion": 2, "submarino": 3 }

class FireRequest(BaseModel):
    game_id: int
    jugador: int
    coordenada_id: int
EOF

7) Crear modelos del juego (ABB y Árbol Enario)

No implementamos TODA la lógica aún, pero dejamos el esqueleto listo:

cat > "${API_NAME}/src/${API_NAME}/model/abb.py" << 'EOF'
class ABBNode:
    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y
        self.ocupado = False
        self.tocado = False
        self.left = None
        self.right = None

class ABB:
    def __init__(self):
        self.root = None

    def insert(self, node):
        # implementación pendiente
        pass

    def search(self, id):
        # implementación pendiente
        pass
EOF


Árbol enario:

cat > "${API_NAME}/src/${API_NAME}/model/enary_tree.py" << 'EOF'
class EnaryNode:
    def __init__(self, id):
        self.id = id
        self.children = []

class EnaryTree:
    def __init__(self, type_id, size):
        self.type_id = type_id
        self.size = size
        self.root = EnaryNode(id=type_id)
EOF

8) Crear Servicio del Juego (Lógica principal)
cat > "${API_NAME}/src/${API_NAME}/service/battle_service.py" << 'EOF'
from ..model.abb import ABB
from ..model.enary_tree import EnaryTree

class BattleService:

    def __init__(self):
        self.games = {}  # mem storage

    def start_game(self, data):
        # crear ABB, barcos, etc.
        return {"status": "game created"}

    def fire(self, data):
        # buscar coord en ABB, validar golpe o fallo
        return {"result": "pending"}

    def get_state(self, game_id):
        return {"game_id": game_id, "state": "running"}
EOF

9) Requirements.py
cat > "${API_NAME}/requirements.txt" << 'EOF'
fastapi
uvicorn
pydantic
EOF

10) README automático
cat > "${API_NAME}/README.md" << EOF
${API_NAME}
Juego de Batalla Naval usando FastAPI, Árbol ABB y Árbol Enario.
EOF

11) Ejecución
cd ${API_NAME}
uvicorn ${API_NAME}.main:app --reload --app-dir "src"