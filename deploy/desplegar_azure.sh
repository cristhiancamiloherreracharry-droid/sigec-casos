#!/usr/bin/env bash
# Despliega la ultima version de SIGEC (rama main) en la VM de Azure, desde Codespaces.
# Requiere: az login (o az login --use-device-code) en la terminal del Codespace.
# No necesita SSH: usa el agente de la VM (Run Command), por eso el NSG no abre el puerto 22.
set -e
RG=${RG:-rg-sigec-migracion}
VM=${VM:-vm-sigec-app}
echo "Desplegando SIGEC en $VM ($RG)..."
az vm run-command invoke -g "$RG" -n "$VM" --command-id RunShellScript \
  --scripts "cd /opt/sigec/app && sudo -u azureuser git pull --ff-only && sudo -u azureuser /opt/sigec/venv/bin/pip install -q -r requirements.txt && sed \"s/__USER__/azureuser/\" deploy/sigec.service > /etc/systemd/system/sigec.service && systemctl daemon-reload && systemctl restart sigec && sleep 4 && curl -s http://localhost/health" \
  --query "value[0].message" -o tsv
IP=$(az vm show -d -g "$RG" -n "$VM" --query publicIps -o tsv)
echo "Aplicacion publicada en: http://$IP"
