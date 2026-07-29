# CISC Tools

Pack de herramientas CISC listas para usar y vender.

## Contenido

### 1. CISC Monetizador Tool
App Android (Kivy) con panel de acceso + scripts de generación y deploy.

```
CISC_Monetizador_Tool/
├── app/
│   └── main.py              # App principal (Kivy)
├── scripts/
│   ├── generar_app.sh       # Genera la app lista para compilar
│   ├── deploy.sh            # Sube la app a Google Drive (rclone)
│   └── legion_motor.py      # Motor de fondo simple
└── README.md
```

## Requisitos

- Python 3.9+
- Kivy (`pip install kivy`)
- rclone (para el script de deploy)
- Termux o entorno Linux/Android (recomendado)

## Uso rápido

```bash
# 1. Generar la app
chmod +x scripts/*.sh
./scripts/generar_app.sh

# 2. Probar localmente
cd ~/CISC_Monetizador_App
python main.py

# 3. Subir a Google Drive
./scripts/deploy.sh
```

## Clave por defecto

```
0kkalpastel
```

Puedes cambiarla fácilmente en `app/main.py` (variable `CLAVE_MAESTRA`).

## Precio sugerido de venta

- **CISC Monetizador Tool**: $399 MXN
- **Pack Completo**: $549 MXN

---

## Conectores disponibles

Estos son los servicios ya conectados y listos para usar:

| Conector | Uso principal | Utilidad para vender |
|---------|---------------|----------------------|
| **Stripe** | Cobros, clientes, facturas, suscripciones | Cobrar automáticamente tus productos |
| **Canva** | Diseños, plantillas, brand kits | Crear portadas y creativos de venta |
| **GitHub** | Repos, código, releases | Distribuir y versionar tus herramientas |
| **Google Drive** | Archivos y carpetas | Entregar productos a clientes |
| **Google Calendar** | Eventos y citas | Agendar soporte o entregas |
| **Gmail** | Correos | Enviar accesos, facturas y seguimiento |
| **Tasks** | Tareas programadas | Automatizar recordatorios |

### Flujo recomendado de venta automatizada

1. **Canva** → Crear portada / creativo del producto
2. **Stripe** → Generar link de pago o cobro
3. **Gmail** → Enviar acceso al cliente después del pago
4. **Google Drive** → Entregar archivos del producto
5. **GitHub** → Versionar y mantener el código
6. **Google Calendar** → Agendar soporte si es necesario

---

## Notas

- Versión consolidada (julio 2026)
- Se eliminaron scripts duplicados y obsoletos
- Código limpio y documentado
- Listo para empaquetar o vender como plantilla/base
