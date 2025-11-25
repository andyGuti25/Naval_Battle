# naval_battle

Proyecto base con FastAPI + Pydantic.

## Requisitos
- Python 3.12+

## Configuración rápida (Windows PowerShell)
1. py -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. pip install -r requirements.txt

## Ejecución
- uvicorn naval_battle.main:app --reload --app-dir "src"

## Endpoints
- GET /hello → {"message": "Hello world"}
