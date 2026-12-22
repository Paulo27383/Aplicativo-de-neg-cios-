#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
echo "[WYZEN CYBER LAB] Atualizar pacotes"
pkg update -y
pkg upgrade -y
echo "[WYZEN CYBER LAB] Instalar ferramentas básicas"
pkg install -y python git openssh curl jq dnsutils whois
echo "Concluído. Consulta docs/ANDROID-TERMUX.md."
