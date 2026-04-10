import pytest
from playwright.sync_api import Page, expect

def test_navigation_and_selectors(page: Page):
    """
    Demostración de los selectores recomendados (Locators) y navegación básica.
    """
    page.goto("https://demo.playwright.dev/todomvc/")
    
    # Uso de get_by_placeholder (Accesibilidad primero)
    new_todo = page.get_by_placeholder("What needs to be done?")
    
    # Acciones principales: fill y press
    new_todo.fill("Aprender Playwright")
    new_todo.press("Enter")
    new_todo.fill("Integrar con IA")
    new_todo.press("Enter")

    # Aserciones Web (Auto-waiting incorporado)
    todo_items = page.get_by_test_id("todo-item")
    expect(todo_items).to_have_count(2)
    
    # Filtrado y acciones específicas
    page.get_by_test_id("todo-item").filter(has_text="Aprender Playwright").get_by_role("checkbox").check()
    
    # Verificar estado visual/clase
    expect(page.get_by_test_id("todo-item").first).to_have_class("completed")

def test_various_locators(page: Page):
    """
    Demostración de diferentes formas de encontrar elementos.
    """
    page.goto("https://the-internet.herokuapp.com/login")
    
    # Por Label
    page.get_by_label("Username").fill("tomsmith")
    # Por ID (CSS standard)
    page.locator("#password").fill("SuperSecretPassword!")
    # Por Rol y Texto
    page.get_by_role("button", name="Login").click()
    
    # Aserción de URL y contenido
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    expect(page.get_by_role("alert")).to_contain_text("You logged into a secure area!")
