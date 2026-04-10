# Playwright Python Reference Project

Este proyecto es una referencia completa para el uso de **Playwright** con **Python**, cubriendo desde lo básico hasta casos avanzados e integración con IA.

## Estructura del Proyecto

- `tests/basics/`: Fundamentos de navegación, selectores y acciones simples.
- `tests/advanced/`: Intercepción de red, manejo de múltiples contextos, subida de archivos y visual testing.
- `tests/ai/`: Casos enfocados a IA, como scraping estructurado para LLMs y automatización inteligente.
- `tests/scenarios/`: Flujos comunes del mundo real (Login, manejo de tablas, popups).
- `src/utils/`: Helpers reutilizables.

## Requisitos

1. Python 3.8+
2. Crear y activar entorno virtual (Recomendado):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Instalar dependencias dentro del entorno:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

## Cómo ejecutar los tests

Ejecutar todos los tests:
```bash
pytest
```

Ejecutar con cabecera (UI visible):
```bash
pytest --headed
```

### Tips de Ejecución (Muy útiles para aprender)

1. **Ver ejecución lenta**: Para que el navegador no se cierre rápido y ver cada paso:
   ```bash
   pytest --headed --slowmo 2000
   ```

2. **Ejecutar un test específico**: Si quieres ver solo uno, usa su nombre:
   ```bash
   pytest -k "test_navigation_and_selectors" --headed
   ```

3. **Modo Debug Interactivo**: Abre el Inspector de Playwright (puedes ir paso a paso):
   ```bash
   pytest --pwdebug
   ```

4. **Ver mensajes de consola (Print)**: Para ver los datos que la IA extrae en la terminal:
   ```bash
   pytest -s
   ```

5. **Generar reporte de trazas**:
   ```bash
   pytest --tracing on
   ```

## Catálogo de Tests: Guía de Referencia

A continuación tienes los comandos para ejecutar cada caso de uso individualmente con interfaz visual (`--headed`) y pausa para que puedas seguirlos (`--slowmo`).

### 1. Fundamentos (Interacción Humana)
*   **Añadir tareas y completar una lista:**
    *   `pytest tests/basics/test_selectors_and_actions.py -k test_navigation_and_selectors --headed --slowmo 1500`
    *   *Qué aprendes:* Selectores modernos por placeholder y aserciones de estado visual.
*   **Login en una web real:**
    *   `pytest tests/basics/test_selectors_and_actions.py -k test_various_locators --headed --slowmo 1500`
    *   *Qué aprendes:* Localizadores por Label, Role y IDs clásicos.

### 2. Avanzado (Control de Red y Archivos)
*   **Mocking de API (Simular datos):**
    *   `pytest tests/advanced/test_network_and_mocking.py -k test_api_mocking --headed --slowmo 2000`
    *   *Qué aprendes:* Cómo interceptar llamadas de red y devolver respuestas personalizadas.
*   **Subida de archivos:**
    *   `pytest tests/advanced/test_network_and_mocking.py -k test_download_upload --headed --slowmo 2000`
    *   *Qué aprendes:* Cómo interactuar con el sistema de archivos para automatizar "uploads".

### 3. Inteligencia Artificial (Scraping y Dinamismo)
*   **Scraping limpio para LLMs (Hacker News):**
    *   `pytest tests/ai/test_ai_scraping_helpers.py -k test_extract_clean_markdown_for_llm -s`
    *   *Qué aprendes:* Extracción de datos en JSON puro sin ruido HTML.
*   **Esperas dinámicas de contenido:**
    *   `pytest tests/ai/test_ai_scraping_helpers.py -k test_dynamic_wait_for_ai_content --headed --slowmo 1000`
    *   *Qué aprendes:* Cómo esperar a que una "IA" o proceso termine de generar texto antes de continuar.

### 4. Escenarios Reales
*   **Persistencia de Sesión (Login una sola vez):**
    *   `pytest tests/scenarios/test_real_world.py -k test_save_and_load_auth_state`
    *   *Qué aprendes:* Guardar y cargar cookies para saltar el login en ejecuciones futuras.
*   **Manejo de Iframes:**
    *   `pytest tests/scenarios/test_real_world.py -k test_iframe_handling --headed --slowmo 1500`
    *   *Qué aprendes:* Cómo entrar y escribir dentro de componentes embebidos (como editores o pagos).

---

*Nota: Recuerda haber activado el entorno con `source .venv/bin/activate` antes de lanzar cualquier comando.*
