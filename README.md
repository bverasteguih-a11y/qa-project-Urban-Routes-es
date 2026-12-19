# Urban Routes — UI Test Automation (Selenium + pytest)

Automated end-to-end UI tests for **Urban Routes**, a taxi-ordering web app, written in Python with **Selenium WebDriver 4** and **pytest**.
Project from the TripleTen QA Engineer bootcamp.

## What is covered

The full flow of ordering a taxi:

1. Set the pickup and destination addresses.
2. Select the **Comfort** tariff.
3. Enter a phone number and confirm it with the SMS code.
4. Add a credit card.
5. Write a message for the driver.
6. Order a blanket and tissues.
7. Order 2 ice creams.
8. Check that the taxi-search modal appears.
9. Wait for the modal to show the driver's information.

## How it is built

- **Page Object Model:** `UrbanRoutesPage` (`pages.py`) holds the locators, waits and interaction methods; `TestUrbanRoutes` (`main.py`) holds only the tests and asserts.
- **Explicit waits** with `WebDriverWait` + `expected_conditions` — no implicit waits and no `time.sleep` in the tests.
- **Locator strategies:** `By.ID`, `By.CLASS_NAME`, `By.CSS_SELECTOR` and `By.XPATH`.
- **Independent tests:** `setup_method` / `teardown_method` open and close a fresh Chrome for every test, so tests never share state and each one can run alone.
- **SMS code without manual steps:** `retrieve_phone_code()` (`helpers.py`) reads the confirmation code from Chrome's performance logs.

## How to run

```bash
git clone https://github.com/bverasteguih-a11y/qa-project-Urban-Routes-es.git
cd qa-project-Urban-Routes-es
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# start the Urban Routes server and set its URL in data.py (urban_routes_url)
python -m pytest main.py -v
```

**Stack:** Python 3 · Selenium WebDriver 4 · pytest · Page Object Model · Google Chrome

---

## Versión en español

### Urban Routes — Pruebas automatizadas (qa-project-Urban-Routes-es)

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
