# Urban Routes — Pruebas automatizadas (qa-project-Urban-Routes-es)

Proyecto final del Sprint 9 del bootcamp de QA de TripleTen.

## Descripción

Pruebas automatizadas de interfaz de usuario para la aplicación web **Urban Routes**, que cubren el flujo completo de pedir un taxi:

1. Configurar la dirección (origen y destino).
2. Seleccionar la tarifa **Comfort**.
3. Rellenar el número de teléfono y confirmarlo con el código SMS.
4. Agregar una tarjeta de crédito.
5. Escribir un mensaje para el conductor.
6. Pedir manta y pañuelos.
7. Pedir 2 helados.
8. Comprobar que aparece el modal de búsqueda de taxi.
9. Esperar a que el modal muestre la información del conductor (opcional).

## Tecnologías y técnicas utilizadas

- **Python 3**
- **Selenium WebDriver 4** (Google Chrome)
- **pytest** como framework de pruebas
- **Page Object Model (POM)** separado en módulos: la clase `UrbanRoutesPage` (`pages.py`) contiene los localizadores (tuplas), las esperas y los métodos de interacción; la clase `TestUrbanRoutes` (`main.py`) contiene solo las pruebas y los `assert`.
- **Esperas explícitas** con `WebDriverWait` + `expected_conditions` (sin esperas implícitas ni `time.sleep` en las pruebas).
- **Tipos de localizadores**: `By.ID`, `By.CLASS_NAME`, `By.CSS_SELECTOR` y `By.XPATH`.
- `setup_method` / `teardown_method`: cada prueba abre su propio navegador Chrome y lo cierra al terminar, así las pruebas no comparten estado.
- Registro de *performance* de Chrome para interceptar el código de confirmación del teléfono (`retrieve_phone_code()` en `helpers.py`).

## Estructura

| Archivo | Contenido |
|---|---|
| `data.py` | URL del servidor y datos de prueba (direcciones, teléfono, tarjeta, mensaje, cantidad de helados) |
| `helpers.py` | Función `retrieve_phone_code()` que intercepta el código de confirmación del teléfono |
| `pages.py` | Page Object `UrbanRoutesPage`: localizadores, esperas explícitas y métodos de interacción |
| `main.py` | Clase de pruebas `TestUrbanRoutes`: configuración del navegador por prueba, métodos auxiliares, pruebas y `assert` |
| `requirements.txt` | Dependencias (selenium, pytest) |
| `.gitignore` | Archivos que no se suben al repositorio (`.venv/`, `__pycache__/`, `.pytest_cache/`, `.idea/`) |

## Instalación

Requisitos: Python 3 y Google Chrome instalados (Selenium Manager descarga el ChromeDriver automáticamente).

```bash
git clone git@github.com:bverasteguih-a11y/qa-project-Urban-Routes-es.git
cd qa-project-Urban-Routes-es
python -m venv .venv
# Windows (Git Bash): source .venv/Scripts/activate
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecutar las pruebas

1. Inicia el servidor de Urban Routes desde la plataforma de TripleTen y copia la URL completa (incluyendo `?lng=es`) en `urban_routes_url` dentro de `data.py`. La URL es temporal: si deja de responder, genera otra y actualízala.
2. Ejecuta:

```bash
python -m pytest main.py -v
```

Cada prueba es independiente: abre su propio navegador, carga la página y prepara lo que necesita, así que se puede ejecutar sola, por ejemplo `python -m pytest main.py -v -k test_show_driver_info`. Esa prueba hace el pedido completo y espera hasta 60 s a que termine la cuenta regresiva de búsqueda y aparezca la información del conductor.
