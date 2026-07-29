#!/bin/bash
# ============================================================
#  CISC Monetizador - Script de Deploy (consolidado)
#  Reemplaza a maestro_cisc.sh y subir_legion.sh
# ============================================================

set -e

REMOTE_NAME="${RCLONE_REMOTE:-1}"          # Cambia si usas otro remote de rclone
DRIVE_DIR="CISC_Monetizador"
APP_DIR="$HOME/CISC_Monetizador_App"

echo -e "\033[1;35m[CISC] Iniciando deploy...\033[0m"

# Verificar carpeta
if [[ ! -d "$APP_DIR" ]]; then
    echo -e "\033[1;31m[✘] No existe $APP_DIR"
    echo -e "    Ejecuta primero: ./scripts/generar_app.sh\033[0m"
    exit 1
fi

cd "$APP_DIR"

# Limpieza de residuos de compilación
echo -e "\033[0;33m[*] Limpiando archivos temporales...\033[0m"
rm -rf .buildozer/ bin/ __pycache__/ *.pyc 2>/dev/null || true

# Verificar rclone
if ! command -v rclone &> /dev/null; then
    echo -e "\033[1;31m[✘] rclone no está instalado\033[0m"
    exit 1
fi

# Subida
echo -e "\033[1;32m[*] Subiendo a Google Drive ($REMOTE_NAME:$DRIVE_DIR)...\033[0m"
rclone copy . "$REMOTE_NAME:$DRIVE_DIR" -P --drive-chunk-size 64M --exclude ".buildozer/**" --exclude "bin/**"

if [[ $? -eq 0 ]]; then
    echo -e "\n\033[1;32m=============================================="
    echo "  [✔] Deploy completado correctamente"
    echo "  Destino: $REMOTE_NAME:$DRIVE_DIR"
    echo "==============================================\033[0m"
else
    echo -e "\n\033[1;31m[✘] Error durante la subida. Revisa rclone.\033[0m"
    exit 1
fi
