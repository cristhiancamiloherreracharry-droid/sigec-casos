#!/usr/bin/env bash
# Prepara una VM Ubuntu (Azure B1s) para correr SIGEC con gunicorn + nginx
set -e
sudo apt-get update
sudo apt-get install -y python3-venv python3-pip nginx git curl gnupg
curl -sSL https://packages.microsoft.com/keys/microsoft.asc | sudo gpg --dearmor --yes -o /usr/share/keyrings/microsoft-prod.gpg
. /etc/os-release
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/microsoft-prod.gpg] https://packages.microsoft.com/ubuntu/${VERSION_ID}/prod ${VERSION_CODENAME} main" | sudo tee /etc/apt/sources.list.d/mssql-release.list
sudo apt-get update
sudo ACCEPT_EULA=Y apt-get install -y msodbcsql18 unixodbc-dev
sudo mkdir -p /opt/sigec && sudo chown "$USER" /opt/sigec
python3 -m venv /opt/sigec/venv
sudo cp deploy/sigec.service /etc/systemd/system/sigec.service
sudo sed -i "s/__USER__/$USER/" /etc/systemd/system/sigec.service
sudo cp deploy/nginx.conf /etc/nginx/sites-available/default
sudo systemctl daemon-reload
sudo systemctl enable sigec
sudo systemctl restart nginx
echo "VM lista. Cree /opt/sigec/.env con las variables AZURE_SQL_*"
