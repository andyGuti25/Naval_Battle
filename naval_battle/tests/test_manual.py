import subprocess
import sys
import time
import requests
import os
import signal

BASE_URL = "http://127.0.0.1:8000"


def start_server():
    env = os.environ.copy()
    cmd = [
        sys.executable,
        "-m",
        "uvicorn",
        "naval_battle.main:app",
        "--app-dir",
        "src",
        "--host",
        "127.0.0.1",
        "--port",
        "8000",
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return proc


def wait_for_server(timeout=15):
    start = time.time()
    while time.time() - start < timeout:
        try:
            r = requests.get(f"{BASE_URL}/hello", timeout=1)
            if r.status_code == 200:
                return True
        except Exception:
            pass
        time.sleep(0.5)
    return False


def stop_server(proc):
    if proc.poll() is None:
        if os.name == "nt":
            proc.terminate()
        else:
            proc.send_signal(signal.SIGTERM)
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def main():
    proc = start_server()
    try:
        if not wait_for_server():
            print("Servidor no inició a tiempo")
            return

        tipos = [
            {"name": "Portaavion", "size": 5},
            {"name": "Submarino", "size": 3},
        ]
        r = requests.post(f"{BASE_URL}/battle/admin/tipos-barco", json=tipos, timeout=10)
        print("POST /admin/tipos-barco:", r.status_code, r.text)

        r = requests.post(f"{BASE_URL}/battle/admin/tablero-size", params={"size": 10}, timeout=10)
        print("POST /admin/tablero-size:", r.status_code, r.text)

        cfg = {
            "jugador1_name": "Player1",
            "jugador2_name": "Player2",
            "config_barcos": {"Portaavion": 1, "Submarino": 2},
        }
        r = requests.post(f"{BASE_URL}/battle/juego/start", json=cfg, timeout=20)
        print("POST /juego/start:", r.status_code, r.text)
        if r.status_code != 200:
            return
        data = r.json()
        game_id = data["game_id"]
        turno = data["turno"]

        print("Simulando 5 disparos alternados (x=i, y=0)...")
        for i in range(5):
            payload = {"game_id": game_id, "jugador_id": turno, "x": i, "y": 0}
            r = requests.post(
                f"{BASE_URL}/battle/juego/disparar-xy", json=payload, timeout=10
            )
            if r.status_code == 200:
                res = r.json()
                print(f"Disparo {i+1} (J{turno}):", res)
                if res.get("result") == "miss" and "nuevo_turno" in res:
                    turno = res["nuevo_turno"]
            else:
                try:
                    res = r.json()
                except Exception:
                    res = {"detail": r.text}
                print(f"Disparo {i+1} (J{turno}) ERROR:", res)
                # Si error, mantenemos turno actual (regla del servicio)

        r = requests.get(f"{BASE_URL}/battle/juego/estado/{game_id}", timeout=10)
        print("GET /juego/estado:", r.status_code, r.text)

    finally:
        stop_server(proc)


if __name__ == "__main__":
    main()
