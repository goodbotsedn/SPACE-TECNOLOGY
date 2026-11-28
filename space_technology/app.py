import os
import time
import hmac
from collections import defaultdict
from flask import Flask, render_template, request, jsonify, send_from_directory

app = Flask(__name__)

# Clave de descarga web (usa CLAVE_DESCARGA en Render o toma MODULO318953 por defecto)
CLAVE_DESCARGA = os.environ.get("CLAVE_DESCARGA", "MODULO318953")
CARPETA_INSTALADOR = os.path.join(app.root_path, "downloads")
NOMBRE_ARCHIVO = "Goodbotsend_Setup_v2.5.exe"

MAX_INTENTOS = 5
VENTANA_BLOQUEO_SEG = 300  # 5 minutos
intentos_fallidos = defaultdict(list)


def obtener_ip():
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.remote_addr or "desconocida"


def esta_bloqueada(ip):
    ahora = time.time()
    recientes = [t for t in intentos_fallidos[ip] if ahora - t < VENTANA_BLOQUEO_SEG]
    intentos_fallidos[ip] = recientes
    return len(recientes) >= MAX_INTENTOS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return {"status": "ok", "company": "SPACE TECHNOLOGY"}


@app.route("/api/descargar-goodbotsend", methods=["POST"])
def descargar_goodbotsend():
    ip = obtener_ip()

    if esta_bloqueada(ip):
        return jsonify({
            "ok": False,
            "error": "Demasiados intentos fallidos. Espera 5 minutos e inténtalo de nuevo."
        }), 429

    data = request.get_json(silent=True) or request.form
    clave_ingresada = (data.get("clave") or "").strip()

    if not clave_ingresada or not hmac.compare_digest(clave_ingresada, CLAVE_DESCARGA):
        intentos_fallidos[ip].append(time.time())
        return jsonify({"ok": False, "error": "Clave de descarga incorrecta."}), 401

    intentos_fallidos[ip].clear()

    ruta_archivo = os.path.join(CARPETA_INSTALADOR, NOMBRE_ARCHIVO)
    if not os.path.isfile(ruta_archivo):
        return jsonify({"ok": False, "error": "El instalador no está disponible en el servidor."}), 404

    return send_from_directory(
        CARPETA_INSTALADOR,
        NOMBRE_ARCHIVO,
        as_attachment=True,
        download_name=NOMBRE_ARCHIVO
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
