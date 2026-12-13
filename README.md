# SIGEC – Sistema de Gestión de Casos

Repositorio académico (caso hipotético) de la **Situación Problemática 2** del curso CSE6011 *Advanced Computer Structures* (BIU).
Una entidad pública de investigación judicial migra su sistema de gestión de casos desde su centro de datos hacia **Microsoft Azure**.

## Estructura del repositorio

```
sigec-casos/
├── app.py                      # Aplicación web Flask (rutas, /health, /api/casos)
├── db.py                       # Capa de datos: Azure SQL (pyodbc) o SQLite local
├── requirements.txt            # Dependencias de Python
├── templates/                  # Vistas HTML (listado y registro de casos)
├── .devcontainer/              # Entorno reproducible de GitHub Codespaces (C4)
│   ├── devcontainer.json       #   Python 3.12 (Debian 12), Azure CLI, extensiones, puerto 5000
│   └── setup.sh                #   Driver ODBC 18 + dependencias
├── .vscode/launch.json         # Configuración de depuración "SIGEC: depurar Flask" (C4)
├── deploy/                     # Despliegue en Azure (C2 y C4)
│   ├── install_vm.sh           #   Prepara la VM Ubuntu: nginx + gunicorn + ODBC
│   ├── sigec.service           #   Servicio systemd (gunicorn)
│   ├── nginx.conf              #   Proxy inverso en el puerto 80
│   └── desplegar_azure.sh      #   Despliegue desde Codespaces con Azure CLI Run Command (sin SSH)
└── docs/
    └── componente3-packet-tracer/          # Red de origen con VLAN (C3)
        ├── cristhianherrera_SP2_Componente3.pkt   # Archivo de Cisco Packet Tracer 9.0.1
        └── README.md                              # Topología, VLAN/IP, configuraciones y pruebas
```

## Relación con los componentes de la Situación Problemática 2

| Componente | Tema | Qué hay en este repositorio |
|---|---|---|
| C1 | Automatización de red | Ejemplo de IaC: la red de Azure se aprovisionó con Azure CLI (ver `deploy/`) |
| C2 | Proveedor de nube (Azure) | App desplegada en VM Ubuntu + Azure SQL Database (`deploy/`) |
| C3 | VLAN en Packet Tracer | `docs/componente3-packet-tracer/` |
| C4 | IDE en la nube (GitHub Codespaces) | `.devcontainer/`, `.vscode/`, `deploy/desplegar_azure.sh` |

## Arquitectura en Azure

| Capa | Tecnología |
|---|---|
| Desarrollo | GitHub Codespaces (devcontainer reproducible) |
| Aplicación | Python 3 + Flask, servida con gunicorn + nginx |
| Cómputo | Azure VM Standard_B2ats_v2, Ubuntu 24.04, región Chile Central |
| Red | VNet 172.16.0.0/16 (sin solapamiento con on-premise 10.10.0.0/16), NSG solo HTTP |
| Base de datos | Azure SQL Database (Basic), accesible solo desde la subred de la app |
| Despliegue | `deploy/desplegar_azure.sh` (Azure CLI Run Command, sin SSH) |

## Ejecutar en Codespaces
1. *Code → Codespaces → Create codespace on main*.
2. Sin variables de entorno la app usa SQLite: `python app.py`.
3. Para Azure SQL, crear `.env` con `AZURE_SQL_SERVER`, `AZURE_SQL_DATABASE`, `AZURE_SQL_USER`, `AZURE_SQL_PASSWORD`.
4. Depurar: *Run and Debug* → **SIGEC: depurar Flask**.

## Desplegar en Azure desde Codespaces
```bash
az login --use-device-code
bash deploy/desplegar_azure.sh
```

## Endpoints
`/` listado de casos · `/casos/nuevo` registro · `/api/casos` JSON · `/health` estado de la app y la BD

---
Autor: Cristhian Camilo Herrera Charry · Maestría en Ingeniería de Software e IA, Broward International University · 2026
