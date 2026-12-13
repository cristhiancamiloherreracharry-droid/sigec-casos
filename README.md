# SIGEC – Sistema de Gestión de Casos

Aplicación académica (caso hipotético) para la **Situación Problemática 2** de CSE6011 *Advanced Computer Structures* (BIU).
Una entidad pública de investigación judicial migra su sistema de gestión de casos desde su datacenter hacia **Microsoft Azure**.

| Capa | Tecnología |
|---|---|
| Desarrollo | GitHub Codespaces (IDE en la nube, devcontainer reproducible) |
| Aplicación | Python 3 + Flask, servida con gunicorn + nginx |
| Cómputo | Azure Virtual Machine (B1s, Ubuntu) |
| Base de datos | Azure SQL Database (serverless) – SQLite como respaldo local |
| Despliegue | `deploy/desplegar_azure.sh` desde Codespaces (Azure CLI + Run Command, sin SSH) |

## Ejecutar en Codespaces
1. *Code → Codespaces → Create codespace on main* (el devcontainer instala Python, el driver ODBC 18 y Azure CLI).
2. Sin variables de entorno la app usa SQLite: `python app.py`.
3. Para usar Azure SQL, crear `.env` con `AZURE_SQL_SERVER`, `AZURE_SQL_DATABASE`, `AZURE_SQL_USER`, `AZURE_SQL_PASSWORD`.
4. Depurar: pestaña *Run and Debug* → **SIGEC: depurar Flask**.

## Endpoints
- `/` listado de casos · `/casos/nuevo` registro · `/api/casos` JSON · `/health` estado de la app y la BD

## Desplegar en Azure desde Codespaces
```bash
az login --use-device-code
bash deploy/desplegar_azure.sh
```
