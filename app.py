"""SIGEC - Sistema de Gestion de Casos (caso academico hipotetico).

App web minima para la Situacion Problematica 2 (CSE6011, BIU).
Usa Azure SQL Database cuando hay variables de conexion; si no, SQLite local
(util para desarrollar en GitHub Codespaces sin depender de la nube).
"""
import os
import socket
import time

from flask import Flask, jsonify, redirect, render_template, request, url_for

import db

app = Flask(__name__)
START = time.time()


@app.route("/")
def index():
    casos = db.listar_casos()
    return render_template("index.html", casos=casos, motor=db.MOTOR,
                           host=socket.gethostname())


@app.route("/casos/nuevo", methods=["GET", "POST"])
def nuevo():
    error = None
    if request.method == "POST":
        radicado = request.form.get("radicado", "").strip()
        titulo = request.form.get("titulo", "").strip()
        estado = request.form.get("estado", "Abierto")
        fiscal = request.form.get("fiscal", "").strip()
        if not radicado or not titulo:
            error = "El radicado y el titulo son obligatorios."
        else:
            db.crear_caso(radicado, titulo, estado, fiscal)
            return redirect(url_for("index"))
    return render_template("nuevo.html", error=error)


@app.route("/api/casos")
def api_casos():
    return jsonify(db.listar_casos())


@app.route("/health")
def health():
    ok = db.ping()
    return jsonify({
        "status": "ok" if ok else "db_error",
        "db": db.MOTOR,
        "host": socket.gethostname(),
        "uptime_s": round(time.time() - START, 1),
    }), (200 if ok else 503)


if __name__ == "__main__":
    db.inicializar()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
