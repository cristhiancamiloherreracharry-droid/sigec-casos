"""Capa de datos: Azure SQL (pyodbc) o SQLite como respaldo local."""
import os
import sqlite3

SERVER = os.environ.get("AZURE_SQL_SERVER")      # ej: sigec-sql.database.windows.net
DATABASE = os.environ.get("AZURE_SQL_DATABASE")  # ej: sigecdb
USER = os.environ.get("AZURE_SQL_USER")
PASSWORD = os.environ.get("AZURE_SQL_PASSWORD")

MOTOR = "Azure SQL Database" if SERVER else "SQLite (local)"
SQLITE_PATH = os.environ.get("SQLITE_PATH", "sigec.db")


def _conectar():
    if SERVER:
        import pyodbc
        cadena = (
            "Driver={ODBC Driver 18 for SQL Server};"
            f"Server=tcp:{SERVER},1433;Database={DATABASE};"
            f"Uid={USER};Pwd={PASSWORD};"
            "Encrypt=yes;TrustServerCertificate=no;Connection Timeout=60;"
        )
        return pyodbc.connect(cadena)
    return sqlite3.connect(SQLITE_PATH)


def inicializar():
    conn = _conectar()
    cur = conn.cursor()
    if SERVER:
        cur.execute(
            "IF OBJECT_ID('dbo.casos','U') IS NULL "
            "CREATE TABLE dbo.casos ("
            " id INT IDENTITY(1,1) PRIMARY KEY,"
            " radicado NVARCHAR(30) NOT NULL,"
            " titulo NVARCHAR(200) NOT NULL,"
            " estado NVARCHAR(30) NOT NULL,"
            " fiscal NVARCHAR(100) NULL,"
            " creado DATETIME2 DEFAULT SYSUTCDATETIME())"
        )
    else:
        cur.execute(
            "CREATE TABLE IF NOT EXISTS casos ("
            " id INTEGER PRIMARY KEY AUTOINCREMENT,"
            " radicado TEXT NOT NULL, titulo TEXT NOT NULL,"
            " estado TEXT NOT NULL, fiscal TEXT,"
            " creado TEXT DEFAULT CURRENT_TIMESTAMP)"
        )
    conn.commit()
    conn.close()


def listar_casos():
    conn = _conectar()
    cur = conn.cursor()
    cur.execute("SELECT id, radicado, titulo, estado, fiscal, creado "
                "FROM casos ORDER BY id DESC")
    filas = cur.fetchall()
    conn.close()
    campos = ["id", "radicado", "titulo", "estado", "fiscal", "creado"]
    return [dict(zip(campos, [str(v) if v is not None else "" for v in f]))
            for f in filas]


def crear_caso(radicado, titulo, estado, fiscal):
    conn = _conectar()
    cur = conn.cursor()
    cur.execute("INSERT INTO casos (radicado, titulo, estado, fiscal) "
                "VALUES (?, ?, ?, ?)", (radicado, titulo, estado, fiscal))
    conn.commit()
    conn.close()


def ping():
    try:
        conn = _conectar()
        conn.cursor().execute("SELECT 1")
        conn.close()
        return True
    except Exception:
        return False


# Crea la tabla al importar (tambien cuando corre con gunicorn)
try:
    inicializar()
except Exception as exc:  # la app sigue viva; /health reporta el error
    print(f"[SIGEC] No se pudo inicializar la BD: {exc}")
