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
- **Page Object Model (POM)**: la clase `UrbanRoutesPage` contiene los localizadores (tuplas) y los métodos de interacción; la clase `TestUrbanRoutes` contiene solo las pruebas.
- **Esperas explícitas** con `WebDriverWait` + `expected_conditions` (sin esperas implícitas ni `time.sleep` en las pruebas).
- **Tipos de localizadores**: `By.ID`, `By.CLASS_NAME`, `By.CSS_SELECTOR` y `By.XPATH`.
- `setup_class` / `teardown_class` para crear y cerrar el navegador una sola vez por clase.
- Registro de *performance* de Chrome para interceptar el código de confirmación del teléfono (`retrieve_phone_code()`).

## Estructura

| Archivo | Contenido |
|---|---|
| `data.py` | URL del servidor y datos de prueba |
| `main.py` | Page Object `UrbanRoutesPage` y pruebas `TestUrbanRoutes` |
| `requirements.txt` | Dependencias |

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
pytest -v main.py
```

Cada prueba es independiente: recarga la página y prepara lo que necesita, así que se puede ejecutar sola, por ejemplo `pytest -v main.py::TestUrbanRoutes::test_show_driver_info`. Esa prueba hace el pedido completo y espera hasta 60 s a que termine la cuenta regresiva de búsqueda y aparezca la información del conductor.
