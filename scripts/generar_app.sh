#!/bin/bash
# ============================================================
#  CISC Monetizador - Generador de App
#  Versión consolidada y limpia
# ============================================================

set -e

APP_DIR="$HOME/CISC_Monetizador_App"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_MAIN="$SCRIPT_DIR/../app/main.py"

echo -e "\033[1;36m[*] Generando aplicación CISC Monetizador...\033[0m"

mkdir -p "$APP_DIR"
cd "$APP_DIR"

if [[ -f "$SOURCE_MAIN" ]]; then
    cp "$SOURCE_MAIN" "$APP_DIR/main.py"
    echo -e "\033[1;32m[✔] main.py copiado correctamente\033[0m"
else
    echo -e "\033[1;31m[✘] No se encontró app/main.py\033[0m"
    exit 1
fi

# Crear buildozer.spec básico si no existe
if [[ ! -f "buildozer.spec" ]]; then
cat > buildozer.spec << 'EOF'
[app]
title = CISC Monetizador
package.name = ciscmonetizador
package.domain = org.cisc
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
EOF
    echo -e "\033[1;32m[✔] buildozer.spec creado\033[0m"
fi

echo -e "\033[1;32m[✔] App lista en: $APP_DIR\033[0m"
echo -e "\033[1;33m[*] Siguiente paso: ./scripts/deploy.sh\033[0m"
