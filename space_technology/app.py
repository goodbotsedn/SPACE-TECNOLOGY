import hmac
import os
import time
from collections import defaultdict
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Clave de acceso web (puedes sobrescribirla en Render con la variable DOWNLOAD_PASSWORD)
CLAVE_DESCARGA = os.environ.get("DOWNLOAD_PASSWORD", "MODULO318953")

# Enlace directo de descarga desde Google Drive (Goodbotsend_Setup_v2.5.exe)
URL_DESCARGA_DRIVE = (
    "https://drive.usercontent.google.com/download"
    "?id=1CHsnMBO7BsHG7QPqCu7QRxJwPZi8vlJy&export=download&confirm=t"
)

# Control básico de intentos por IP (máximo 5 intentos cada 60 segundos)
MAX_INTENTOS = 5
VENTANA_SEGUNDOS = 60
intentos_por_ip = defaultdict(list)


def obtener_ip_cliente() -> str:
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.remote_addr or "desconocida"


def esta_bloqueado(ip: str) -> bool:
    ahora = time.time()
    intentos_recientes = [
        t for t in intentos_por_ip[ip] if ahora - t < VENTANA_SEGUNDOS
    ]
    intentos_por_ip[ip] = intentos_recientes
    return len(intentos_recientes) >= MAX_INTENTOS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/descargar-goodbotsend", methods=["POST"])
def descargar_goodbotsend():
    ip = obtener_ip_cliente()

    if esta_bloqueado(ip):
        return (
            jsonify(
                {
                    "ok": False,
                    "mensaje": "Demasiados intentos fallidos. Espera 1 minuto e intenta de nuevo.",
                }
            ),
            429,
        )

    datos = request.get_json(silent=True) or {}
    clave_ingresada = str(datos.get("password", "")).strip()

    if not hmac.compare_digest(clave_ingresada, CLAVE_DESCARGA):
        intentos_por_ip[ip].append(time.time())
        return (
            jsonify(
                {
                    "ok": False,
                    "mensaje": "Clave de autorización incorrecta.",
                }
            ),
            401,
        )

    # Limpia intentos fallidos si acierta
    intentos_por_ip.pop(ip, None)

    return jsonify(
        {
            "ok": True,
            "download_url": URL_DESCARGA_DRIVE,
            "filename": "Goodbotsend_Setup_v2.5.exe",
        }
    )


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
