import pytest
from playwright.sync_api import Page, expect

def test_api_mocking(page: Page):
    """
    Simula una respuesta de API para probar la UI sin depender del backend.
    """
    print("\n[INICIO] Configurando Mocking de API...")
    # Interceptamos una llamada a una API (ejemplo hipotético)
    def handle_route(route):
        print(f"[NETWORK] Interceptada llamada a: {route.request.url}")
        route.fulfill(
            json=[
                {"id": 1, "title": "Mocked Todo for AI"},
                {"id": 2, "title": "Playwright is awesome"}
            ]
        )

    # Registramos la ruta antes de navegar
    page.route("**/api/todos", handle_route)
    
    print("[PASO] Navegando a la web (la API será interceptada)...")
    page.goto("https://demo.playwright.dev/todomvc/")
    print("[FIN] Configuración de Red completada.")
    
    # Ejemplo de bloqueo de recursos para optimizar scraping/tests
    # page.route("**/*.{png,jpg,jpeg}", lambda route: route.abort())

def test_monitoring_network(page: Page):
    """
    Monitorea el tráfico de red para validar analíticas o respuestas.
    """
    responses = []
    page.on("response", lambda response: responses.append(response.url))
    
    page.goto("https://www.google.com")
    
    # Validamos que se cargó algún recurso específico
    assert any("google" in url for url in responses)

def test_download_upload(page: Page, tmp_path):
    """
    Prueba de subida y bajada de archivos.
    """
    print(f"\n[INICIO] Probando carga de archivos...")
    page.goto("https://the-internet.herokuapp.com/upload")
    
    file_path = tmp_path / "test.txt"
    file_path.write_text("Hello Playwright AI")
    print(f"[PASO] Archivo temporal creado: {file_path}")
    
    print("[PASO] Subiendo archivo...")
    page.locator("#file-upload").set_input_files(str(file_path))
    page.get_by_role("button", name="Upload").click()
    
    print("[VERIFICACIÓN] Validando mensaje de éxito...")
    expect(page.locator("h3")).to_have_text("File Uploaded!")
    print("[FIN] Archivo subido con éxito.")
