from fastapi import FastAPI
from .controller.battle_controller import router as battle_router

app = FastAPI(
    title="Naval Battle API",
    description="Juego de Batalla Naval usando ABB y Árbol Enario",
    version="1.0.0",
)

app.include_router(battle_router, prefix="/battle", tags=["battle"])

@app.get("/hello")
def hello_world():
    return {"message": "Hello world"}
