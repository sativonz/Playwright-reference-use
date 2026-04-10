import pytest
from playwright.sync_api import Page
import json
from bs4 import BeautifulSoup

def test_extract_clean_markdown_for_llm(page: Page):
    """
    Simula la limpieza de una página para enviar el contenido a un LLM.
    Extrae solo lo relevante para evitar ruido (scripts, estilos, navs).
    """
    page.goto("https://news.ycombinator.com/")
    
    # Obtenemos el HTML después del renderizado JS
    html_content = page.content()
    
    # Usamos BeautifulSoup para limpiar (común en flujos de IA)
    soup = BeautifulSoup(html_content, "lxml")
    
    # Quitamos elementos ruidosos
    for element in soup(["script", "style", "nav", "footer", "head"]):
        element.decompose()
        
    # Extraemos historias en formato estructurado
    stories = []
    rows = page.locator(".athing").all()
    
    for i, row in enumerate(rows[:5]): # Tomamos las 5 primeras
        title = row.locator(".titleline > a").inner_text()
        link = row.locator(".titleline > a").get_attribute("href")
        stories.append({
            "rank": i+1,
            "title": title,
            "url": link
        })
        
    print(f"\nDatos estructurados para LLM: {json.dumps(stories, indent=2)}")
    assert len(stories) == 5

def test_dynamic_wait_for_ai_content(page: Page):
    """
    Manejo de estados dinámicos típicos de aplicaciones de chat/IA.
    Espera a que un "generador" de texto termine.
    """
    # Usaremos una página de ejemplo con estados de carga
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
    
    page.get_by_role("button", name="Start").click()
    
    # En aplicaciones de IA, a veces no hay un spinner claro, 
    # pero podemos esperar a que un texto deje de cambiar o aparezca.
    hello_msg = page.locator("#finish")
    
    # Wait_for permite condiciones más complejas
    hello_msg.wait_for(state="visible", timeout=10000)
    
    assert "Hello World!" in hello_msg.inner_text()
