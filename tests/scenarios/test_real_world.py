import pytest
import os
from playwright.sync_api import sync_playwright

def test_save_and_load_auth_state(browser, tmp_path):
    """
    Referencia de cómo guardar la sesión para evitar loguearse en cada test.
    Esto es CRUCIAL para escalar automatizaciones.
    """
    auth_file = tmp_path / "auth.json"
    
    print("\n[INICIO] Escenario: Guardado de sesión...")
    # Escenario de Login
    context = browser.new_context()
    page = context.new_page()
    print("[PASO] Navegando a GitHub Login...")
    page.goto("https://github.com/login")
    
    # Guardar cookies y local storage en un archivo
    print(f"[PASO] Guardando estado de sesión en: {auth_file}")
    context.storage_state(path=str(auth_file))
    context.close()

    print("[INICIO] Escenario: Reutilización de sesión...")
    context = browser.new_context(storage_state=str(auth_file))
    page = context.new_page()
    
    print("[PASO] Accediendo con la sesión cargada...")
    page.goto("https://github.com/")
    print("[FIN] Proceso de persistencia completado.")
    context.close()

def test_iframe_handling(page: Page):
    """
    Ejemplo de manejo de Iframes (muy común en pasarelas de pago o widgets).
    """
    print("\n[INICIO] Manejo de Iframe...")
    page.goto("https://the-internet.herokuapp.com/iframe")
    
    print("[PASO] Localizando Frame del editor...")
    frame = page.frame_locator("#mce_0_ifr")
    
    print("[PASO] Escribiendo dentro del Iframe...")
    content_area = frame.locator("#tinymce")
    content_area.clear()
    content_area.fill("Escribiendo dentro de un Iframe con Playwright")
    
    print("[VERIFICACIÓN] Comprobando contenido del editor...")
    assert "Playwright" in content_area.inner_text()
    print("[FIN] Iframe manipulado correctamente.")
