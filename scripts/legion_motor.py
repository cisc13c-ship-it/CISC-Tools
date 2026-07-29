#!/usr/bin/env python3
"""
CISC Legion Motor - Versión limpia
Motor de fondo simple (puede ejecutarse junto a la app o de forma independiente).
"""

import time
import sys
from datetime import datetime

def cosechar(intervalo: int = 10):
    """Bucle principal de cosecha (simulado)."""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] LEGIÓN iniciada - intervalo {intervalo}s")
    contador = 0
    try:
        while True:
            contador += 1
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Ciclo #{contador} - operando...")
            time.sleep(intervalo)
    except KeyboardInterrupt:
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] LEGIÓN detenida por el usuario")
        sys.exit(0)

if __name__ == "__main__":
    intervalo = 10
    if len(sys.argv) > 1:
        try:
            intervalo = int(sys.argv[1])
        except ValueError:
            print("Uso: python legion_motor.py [intervalo_en_segundos]")
            sys.exit(1)
    cosechar(intervalo)
