import pytest
import os
from playwright.sync_api import sync_playwright

def test_save_and_load_auth_state(browser, tmp_path):
    """
    Referencia de cómo guardar la sesión para evitar loguearse en cada test.
    Esto es CRUCIAL para escalar automatizaciones.
    """
    auth_file = tmp_path / "auth.json"
    
    # Escenario de Login
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://github.com/login")
    
    # Guardar cookies y local storage en un archivo
    context.storage_state(path=str(auth_file))
    context.close()

    # Reutilizar el estado en un nuevo contexto
    context = browser.new_context(storage_state=str(auth_file))
    page = context.new_page()
    
    # Ahora al ir a GitHub no pediría login (si el auth_file tuviera sesión válida)
    page.goto("https://github.com/")
    context.close()

def test_iframe_handling(page: Page):
    """
    Ejemplo de manejo de Iframes (muy común en pasarelas de pago o widgets).
    """
    page.goto("https://the-internet.herokuapp.com/iframe")
    
    # Accediendo al frame por ID o nombre
    frame = page.frame_locator("#mce_0_ifr")
    
    # Interactuando dentro del frame
    content_area = frame.locator("#tinymce")
    content_area.clear()
    content_area.fill("Escribiendo dentro de un Iframe con Playwright")
    
    assert "Playwright" in content_area.inner_text()
